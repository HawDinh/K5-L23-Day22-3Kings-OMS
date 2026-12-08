"""Prepare private image slices and merge disjoint CVAT exports without changing shapes.

Run from the repository root: .venv/Scripts/python.exe scripts/team22.py --help
This helper does not annotate, adjudicate or change the official submission checker.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
import shutil
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from oms_lab.xmlio import _read_cvat_root


def load_context(root=ROOT):
    plan = json.loads((root / "config/team22_plan.json").read_text(encoding="utf-8"))
    rows = [json.loads(line) for line in (root / "qc/pack_manifest.jsonl").read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    manifest = {r["file_name"]: r for r in rows}
    expected = {f"d22_wa{i:02}.jpg" for i in range(1, 21)}
    if len(rows) != 20 or set(manifest) != expected:
        raise ValueError("Install the class-a pack first; this team plan is for class-a only")
    primary = [i for p in plan.values() for i in p["primary"]]
    if sorted(primary) != list(range(1, 21)):
        raise ValueError("Primary assignments must cover 1..20 exactly once")
    for field, required in (("independent_oms", [8, 11, 13, 15, 17]), ("independent_pose", [8, 13, 20])):
        if sorted(i for p in plan.values() for i in p[field]) != required:
            raise ValueError(f"Incorrect coverage for {field}")
        for p in plan.values():
            if set(p[field]) & set(p["primary"]):
                raise ValueError("Independent annotator must differ from primary annotator")
    return plan, manifest


def names_for(person, manifest, kind, independent=False):
    indices = person[f"independent_{kind}"] if independent else person["primary"]
    names = [f"d22_wa{i:02}.jpg" for i in indices]
    return [n for n in names if kind != "pose" or manifest[n]["pose_required"] is True]


def image_node(row):
    return ET.Element("image", {"name": row["file_name"], "width": str(row["width"]), "height": str(row["height"])})


def xml_bytes(nodes):
    root = ET.Element("annotations")
    ET.SubElement(root, "version").text = "1.1"
    for index, node in enumerate(nodes):
        node = copy.deepcopy(node)
        node.set("id", str(index))
        root.append(node)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def prepare(out, root=ROOT):
    plan, manifest = load_context(root)
    if out.exists():
        raise ValueError(f"Destination already exists; choose a new directory: {out}")
    # Verify originals before creating any deliverable.
    for name, row in manifest.items():
        if hashlib.sha256((root / "data/images" / name).read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"SHA-256 mismatch: {name}")
    noisy = {n.get("name"): n for n in _read_cvat_root(root / "data/prelabels/work_noisy.xml").findall("image")}
    for owner, person in plan.items():
        dest = out / f"{owner}_{person['mssv']}"
        for independent, phase in ((False, "primary"), (True, "independent")):
            for kind in ("oms", "pose"):
                names = names_for(person, manifest, kind, independent)
                images = dest / phase / kind / "images"
                images.mkdir(parents=True)
                for name in names:
                    shutil.copy2(root / "data/images" / name, images / name)
                # Only the first OMS pass receives the intentionally noisy initialization.
                if kind == "oms" and not independent:
                    nodes = [noisy[n] if n in noisy else image_node(manifest[n]) for n in names]
                    (images.parent / "prelabels_oms.xml").write_bytes(xml_bytes(nodes))
        (dest / "labels").mkdir()
        for kind in ("oms", "pose"):
            shutil.copy2(root / f"config/cvat_{kind}_labels.json", dest / "labels")
        for rel in ("docs/GUIDELINE.md", "docs/HUONG_DAN_LAB22_3KINGS.md", "docs/DATA_USAGE.md", "data/licenses/SVIRO.md", "config/seat_maps/zoe_rear.json", "RUBRIC.md", "RULES.md", "SUBMISSION.md", "STUDENT_LAB.md", "README.md", "TEAM.md", "CHECKPOINTS.md", "report/team/MSSV_HoTen.md", "report/team/group_report.md", f"report/team/{person['mssv']}_{owner}.md"):
            target = dest / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / rel, target)
        for kind in ("oms", "pose"):
            target = dest / f"config/cvat_{kind}_labels.json"
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(root / f"config/cvat_{kind}_labels.json", target)
        target = dest / "data/templates"
        target.mkdir(parents=True)
        for name in ("qc_form.csv", "review_log.csv"):
            shutil.copy2(root / "data/templates" / name, target)
        calibration = dest / "calibration"
        calibration.mkdir()
        for path in sorted((root / "data/images").glob("d22_c*.jpg")):
            shutil.copy2(path, calibration / path.name)
        for phase in ("before", "after", "independent"):
            (dest / "handoff" / phase).mkdir(parents=True)
        shutil.copy2(root / "data/templates/qc_form.csv", dest / "handoff/qc_local.csv")
        shutil.copy2(root / "data/templates/review_log.csv", dest / "handoff/review_log.csv")
        lines = [f"# {person['name']} — {person['mssv']}", "", "Đọc docs/HUONG_DAN_LAB22_3KINGS.md trước khi tạo task.", ""]
        for independent, phase in ((False, "primary"), (True, "independent")):
            for kind in ("oms", "pose"):
                lines.append(f"- {phase}/{kind}: {', '.join(names_for(person, manifest, kind, independent))}")
        lines += ["", "primary/oms/prelabels_oms.xml là khởi tạo có lỗi, phải sửa theo ảnh.", "independent: gán từ ảnh trống, không xem nhãn primary trước khi cả hai đã export.", "Export CVAT for images 1.1; giải nén annotations.xml, đổi tên oms.xml / pose.xml.", "Lưu vào handoff/before, handoff/after và handoff/independent tương ứng.", "Chưa điền sẵn kết quả QC, nhãn hay bằng chứng; thành viên tự thực hiện và ghi nhận."]
        (dest / "BAT_DAU.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out / "README.txt").write_text("Gói nội bộ cho CVAT do lớp cấp. Không đưa ảnh, ZIP và prelabel vào fork public.\nMỗi thư mục tên người là một gói bàn giao riêng.\n", encoding="utf-8")
    print(f"Prepared 3 private member folders: {out}")


def collect_xml(path, expected, manifest, kind):
    root = _read_cvat_root(path)
    if root.findtext("version") != "1.1" or any(n.tag not in {"version", "meta", "image"} for n in root):
        raise ValueError(f"Expected CVAT for images 1.1: {path}")
    nodes = root.findall("image")
    names = [n.get("name") for n in nodes]
    if len(names) != len(set(names)) or set(names) != set(expected):
        raise ValueError(f"Wrong image coverage in {path}; expected {expected}, found {names}")
    for node in nodes:
        name = node.get("name")
        row = manifest[name]
        if (int(node.get("width", "0")), int(node.get("height", "0"))) != (row["width"], row["height"]):
            raise ValueError(f"Wrong dimensions: {name} in {path}")
        allowed = {"box"} if kind == "oms" else {"skeleton"}
        if any(child.tag not in allowed for child in node):
            raise ValueError(f"Unexpected annotation type in {kind}: {path}, {name}")
    return nodes


def merge(inbox, stage, root=ROOT):
    plan, manifest = load_context(root)
    outputs = {}
    for kind in ("oms", "pose"):
        nodes = []
        for owner, person in plan.items():
            path = inbox / owner / stage / f"{kind}.xml"
            nodes.extend(collect_xml(path, names_for(person, manifest, kind), manifest, kind))
        nodes.sort(key=lambda n: n.get("name"))
        dest = root / "exports" / stage / f"{kind}.xml"
        if dest.exists():
            raise ValueError(f"Refusing to overwrite existing snapshot: {dest}")
        outputs[dest] = xml_bytes(nodes)
    # Both modalities are checked before writing either file.
    for dest, content in outputs.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
    print(f"Merged {stage}: 20 OMS images + 8 pose images; shapes preserved, metadata omitted")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    prep = subs.add_parser("prepare")
    prep.add_argument("--out", type=Path, required=True)
    comb = subs.add_parser("merge")
    comb.add_argument("--inbox", type=Path, default=Path("work/handoff"))
    comb.add_argument("--stage", choices=("before", "after"), required=True)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            prepare(args.out.resolve())
        else:
            merge(args.inbox.resolve(), args.stage)
    except (ValueError, OSError, ET.ParseError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
