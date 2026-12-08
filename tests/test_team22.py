"""Check lossless merging and boundaries that matter for independent annotation."""
import copy
import json
from pathlib import Path
import xml.etree.ElementTree as ET

import pytest

from scripts.team22 import ROOT, collect_xml, image_node, load_context, merge, names_for, xml_bytes


@pytest.fixture
def context(tmp_path):
    (tmp_path / "config").mkdir()
    (tmp_path / "qc").mkdir()
    (tmp_path / "config/team22_plan.json").write_bytes((ROOT / "config/team22_plan.json").read_bytes())
    pose = {1, 3, 4, 5, 8, 9, 13, 20}
    rows = [{"file_name": f"d22_wa{i:02}.jpg", "width": 960, "height": 640, "pose_required": i in pose} for i in range(1, 21)]
    (tmp_path / "qc/pack_manifest.jsonl").write_text("\n".join(json.dumps(r) for r in rows), encoding="utf-8")
    return tmp_path, *load_context(tmp_path)


def make_inbox(root, plan, manifest):
    inbox = root / "inbox"
    originals = {}
    for owner, person in plan.items():
        for kind in ("oms", "pose"):
            nodes = []
            for name in names_for(person, manifest, kind):
                node = image_node(manifest[name])
                shape = ET.SubElement(node, "box" if kind == "oms" else "skeleton", {"label": "person", "custom": "preserve", "occluded": "1"})
                if kind == "oms":
                    shape.attrib.update(xtl="10.123456", ytl="20.9", xbr="100.77", ybr="500.555")
                else:
                    ET.SubElement(shape, "points", {"label": "1", "points": "33.123456,44.987654", "outside": "0", "occluded": "1"})
                ET.SubElement(shape, "attribute", {"name": "seat"}).text = "S3"
                originals[kind, name] = copy.deepcopy(shape)
                nodes.append(node)
            path = inbox / owner / "before" / f"{kind}.xml"
            path.parent.mkdir(parents=True, exist_ok=True)
            payload = ET.fromstring(xml_bytes(nodes))
            ET.SubElement(payload, "meta").text = "private task metadata"
            path.write_bytes(ET.tostring(payload))
    return inbox, originals


def semantic(node):
    return node.tag, dict(node.attrib), (node.text or "").strip(), [semantic(n) for n in node]


def test_merge_preserves_shapes_and_excludes_independent(context):
    root, plan, manifest = context
    inbox, originals = make_inbox(root, plan, manifest)
    independent = inbox / "Minh/independent/oms.xml"
    independent.parent.mkdir()
    independent.write_text("DO NOT READ", encoding="utf-8")
    merge(inbox, "before", root)
    for kind, count in (("oms", 20), ("pose", 8)):
        payload = ET.parse(root / f"exports/before/{kind}.xml").getroot()
        nodes = payload.findall("image")
        assert len(nodes) == count
        assert [n.get("id") for n in nodes] == list(map(str, range(count)))
        assert payload.find("meta") is None
        for n in nodes:
            assert semantic(n[0]) == semantic(originals[kind, n.get("name")])
    with pytest.raises(ValueError, match="overwrite"):
        merge(inbox, "before", root)


@pytest.mark.parametrize("problem", ["missing", "duplicate", "size", "wrong_modality"])
def test_merge_rejects_bad_slice_before_any_output(context, problem):
    root, plan, manifest = context
    inbox, _ = make_inbox(root, plan, manifest)
    path = inbox / "Vu/before/pose.xml"
    payload = ET.parse(path).getroot()
    node = payload.find("image")
    if problem == "missing":
        payload.remove(node)
    elif problem == "duplicate":
        payload.append(copy.deepcopy(node))
    elif problem == "size":
        node.set("width", "1")
    else:
        ET.SubElement(node, "box")
    path.write_bytes(ET.tostring(payload))
    with pytest.raises(ValueError):
        merge(inbox, "before", root)
    assert not (root / "exports").exists()
