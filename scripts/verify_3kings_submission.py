"""Validate the complete submission with the documented three-member exception.

The upstream checker is called unchanged and its roster rejection is recorded.
All export, QC and annotation checks are then run explicitly using its functions.
This does not claim that the upstream default command passed or that gold was scored.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from oms_lab.__main__ import _load_config
from oms_lab.normalize import load_manifest_by_name
from oms_lab.pack import work_pack_class
from oms_lab.qc import check_boxes, check_poses, pose_scope, write_report
from oms_lab.submission import (
    EXPORTS, REQUIRED_FILES, _check_qc_form, _check_review_log, _load_export,
    is_individual_report,
)
from oms_lab.xmlio import parse_cvat_images

MEMBERS = {'2a202603129', '2a202603058', '2a202603173'}


def git_lf_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest()


def check_approved_reports(root: Path) -> dict:
    approval = json.loads((root / 'qc/mentor_roster_exception.json').read_text(encoding='utf-8'))
    if (approval.get('status') != 'ACCEPTED_EXCEPTION' or approval.get('actual_member_count') != 3
            or {x.casefold() for x in approval.get('actual_roster', [])} != MEMBERS
            or len(approval.get('actual_roster', [])) != 3
            or not re.fullmatch(r'[0-9a-f]{64}', approval.get('evidence_sha256', ''))
            or not approval.get('transcript') or not approval.get('source')):
        raise ValueError('Missing or mismatched documented mentor exception')
    if not (root / 'docs/MENTOR_ROSTER_EXCEPTION.md').read_text(encoding='utf-8').strip():
        raise ValueError('Missing mentor exception explanation')
    text = (root / 'TEAM.md').read_text(encoding='utf-8-sig')
    section = text.partition('## Thành viên')[2].split('\n## ', 1)[0]
    roster = []
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 4 and cells[0].isdigit() and cells[2]:
            if not cells[1] or not cells[3]:
                raise ValueError('Every member needs a name and assigned work')
            roster.append(cells[2].casefold())
    if len(roster) != 3 or set(roster) != MEMBERS:
        raise ValueError('TEAM.md must list exactly the three approved real members')
    reports = [p for p in (root / 'report/team').glob('*.md')
               if is_individual_report(p.relative_to(root).as_posix())]
    if len(reports) != 3 or {p.stem.split('_')[0].casefold() for p in reports} != MEMBERS:
        raise ValueError('Exactly one individual report per approved MSSV is required')
    if any(not p.read_text(encoding='utf-8-sig').strip() for p in reports):
        raise ValueError('Individual reports cannot be empty')
    return {'status': 'ACCEPTED_EXCEPTION', 'members': sorted(MEMBERS),
            'evidence_sha256': approval['evidence_sha256'],
            'evidence': 'docs/MENTOR_ROSTER_EXCEPTION.md'}


def canonical_images(path: Path) -> dict:
    parsed = parse_cvat_images(path, reject_metadata=True)
    if parsed['warnings']:
        raise ValueError(f'Parser warnings in {path}')
    result = {}
    for im in parsed['images']:
        boxes = sorted((b['label'], b['attributes'].get('seat'), b['bbox'],
                        b['occluded'], b['attributes']) for b in im['boxes'])
        poses = sorted((p['label'], p['attributes'].get('seat'),
                        sorted((pt['id'], pt['state'], None if pt['state'] == 'outside'
                                else (pt['x'], pt['y'])) for pt in p['points']))
                       for p in im['poses'])
        result[im['name']] = (im['width'], im['height'], boxes, poses)
    return result


def verify(root: Path, *, reports_out: Path | None = None) -> dict:
    for name in REQUIRED_FILES:
        path = root / name
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f'Missing or empty submission file: {name}')
    roster = check_approved_reports(root)
    manifest = load_manifest_by_name(root / 'qc/pack_manifest.jsonl')
    work_pack_class(set(manifest))
    pose_manifest = {n: row for n, row in manifest.items() if row['pose_required'] is True}
    if len(manifest) != 20 or len(pose_manifest) != 8 or any(row['split'] != 'work' for row in manifest.values()):
        raise ValueError('Expected original 20-image work pack with 8 pose images')
    _check_qc_form(root)
    _check_review_log(root, set(manifest))
    with (root / 'qc/qc_form.csv').open(encoding='utf-8-sig', newline='') as f:
        if any(r['answer'].strip().casefold() not in {'yes', 'n/a'} for r in csv.DictReader(f)):
            raise ValueError('Final QC still has an unresolved no answer')
    with (root / 'qc/review_log.csv').open(encoding='utf-8-sig', newline='') as f:
        log = list(csv.DictReader(f))
    if any(r['status'].casefold() == 'open' for r in log):
        raise ValueError('Final group review log still contains open work')
    cfg = _load_config(str(root / 'config/lab.yaml'))
    payloads = {name: _load_export(root, name, pose_manifest if name.endswith('/pose.xml') else manifest,
                                 pose=name.endswith('/pose.xml')) for name in EXPORTS}
    summaries = {}
    after_issues = []
    for stage in ('before', 'after'):
        oms, pose = (payloads[f'exports/{stage}/{kind}.xml'] for kind in ('oms', 'pose'))
        images = {r['image_uid']: r for r in oms['images']}
        issues = check_boxes(oms['boxes'], images, cfg['_seat_map'], cfg['_thresholds'])
        issues += check_poses(pose['poses'], {r['image_uid']: r for r in pose['images']})
        for issue in issues:
            issue['file_name'] = images[issue['image_uid']]['file_name']
        errors = [i for i in issues if i['severity'] == 'ERROR']
        if errors:
            raise ValueError(f'{stage}: confirmed annotation errors: {errors}')
        summary = {'n_images': len(images), 'n_boxes': len(oms['boxes']), 'n_poses': len(pose['poses']),
                   'n_error': 0, 'n_review': sum(i['severity'] == 'REVIEW' for i in issues)}
        summaries[stage] = summary
        if reports_out:
            write_report({'summary': summary, 'issues': issues}, reports_out / stage)
        if stage == 'after':
            after_issues = issues
            people = {(b['image_uid'], b['seat']) for b in oms['boxes'] if b['label'] == 'person'}
            keys = [(p['image_uid'], p['seat']) for p in pose['poses']]
            if len(keys) != len(set(keys)) or any(k not in people for k in keys):
                raise ValueError('Invalid or duplicate skeleton/person-seat linkage')
            if any(p['label'] != 'person' or pose_scope(p['points']) != 'IN_SCOPE'
                   or cfg['_seat_map']['seats'].get(p['seat']) != 'observable' for p in pose['poses']):
                raise ValueError('Final skeleton must have valid label/seat and IN_SCOPE')
            expected = {(b['image_uid'], b['seat']) for b in oms['boxes']
                        if b['label'] == 'person' and images[b['image_uid']]['file_name'] in pose_manifest}
            absent = {(images[uid]['file_name'], seat) for uid, seat in expected - set(keys)}
            if absent != {('d22_wa03.jpg', 'S3'), ('d22_wa05.jpg', 'S3')}:
                raise ValueError(f'Unexpected missing skeletons: {absent}')
    if summaries['after'] != {'n_images': 20, 'n_boxes': 41, 'n_poses': 8, 'n_error': 0, 'n_review': 8}:
        raise ValueError('Unexpected final counts; inspect rather than silently update expectations')
    if any(i['rule_id'] != 'R_PENDING' for i in after_issues):
        raise ValueError('Unexpected final REVIEW rule')
    for issue in after_issues:
        if not any(r['image'] == issue['file_name'] and r['status'] in {'confirmed', 'fixed'}
                   and 'R_PENDING' in r['issue'] for r in log):
            raise ValueError(f'Unexplained child review: {issue}')
    provenance = json.loads((root / 'qc/submission_sources.json').read_text(encoding='utf-8'))
    for entry in provenance['sources']:
        if git_lf_hash(root / entry['path']) != entry['sha256_git_lf']:
            raise ValueError(f'Source checksum mismatch: {entry["path"]}')
        canonical_images(root / entry['path'])
    for owner in ('Minh', 'Van', 'Vu'):
        data = json.loads((root / f'handoff/{owner}/export_manifest.json').read_text(encoding='utf-8'))
        records = data['exports'] if isinstance(data, dict) else data
        if len(records) != 6:
            raise ValueError(f'{owner}: expected six declared member XML exports')
        for row in records:
            name = row['path']
            name = name if name.startswith('handoff/') else f'handoff/{owner}/{name}'
            if git_lf_hash(root / name) != row.get('sha256_git_lf', row.get('sha256', row.get('xml_sha256'))):
                raise ValueError(f'Member export manifest mismatch: {name}')
        for kind in ('oms', 'pose'):
            if canonical_images(root / f'handoff/{owner}/after/{kind}.xml') != canonical_images(
                    root / f'handoff/GroupReview/review_targets/{owner}/{kind}.xml'):
                raise ValueError(f'{owner}: actual after differs from approved {kind} target')
    for entry in provenance['outputs']:
        if git_lf_hash(root / entry['path']) != entry['sha256_git_lf']:
            raise ValueError(f'Merged checksum mismatch: {entry["path"]}')
        merged = canonical_images(root / entry['path'])
        inputs = {}
        for name in entry['source_paths']:
            for key, value in canonical_images(root / name).items():
                if key in inputs:
                    raise ValueError(f'Overlapping primary image: {key}')
                inputs[key] = value
        if merged != inputs:
            raise ValueError('Merge changed source annotations')
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    original = subprocess.run([sys.executable, '-m', 'oms_lab', 'verify-submission', '--root', str(root)],
                              cwd=root, env=env, capture_output=True, text=True, encoding='utf-8')
    if original.returncode != 2 or 'list 4 or 5 members with distinct MSSVs' not in original.stderr:
        raise ValueError(f'Unexpected upstream checker result: {original.returncode}: {original.stderr}')
    return {'status': 'PASS_WITH_APPROVED_ROSTER_EXCEPTION', 'roster': roster,
            'upstream_default': {'exit_code': original.returncode, 'stdout': original.stdout,
                                 'stderr': original.stderr, 'core_checker_modified': False},
            'summaries': summaries, 'after_review_rules': dict(Counter(i['rule_id'] for i in after_issues)),
            'coverage': {'oms_images': 20, 'pose_image_nodes': 8, 'in_scope_skeletons': 8,
                         'out_of_scope_people': ['d22_wa03.jpg/S3', 'd22_wa05.jpg/S3']},
            'source_and_merged_checksums': 'PASS (Git LF bytes)', 'member_export_manifests': 'PASS (18 XMLs)',
            'actual_after_matches_review_targets': 'PASS (all three members)', 'lossless_merge': 'PASS',
            'qc': {'items': 8, 'open_review_rows': 0}, 'gold_scoring': 'NOT_RUN; no accuracy/PCK claim'}


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=ROOT)
    p.add_argument('--out', type=Path)
    p.add_argument('--reports-out', type=Path)
    args = p.parse_args()
    try:
        result = verify(args.root.resolve(), reports_out=args.reports_out)
    except (ValueError, OSError, KeyError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 2
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
