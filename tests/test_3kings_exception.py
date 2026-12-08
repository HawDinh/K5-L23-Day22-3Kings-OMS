import json
from pathlib import Path

import pytest

from scripts.verify_3kings_submission import MEMBERS, ROOT, check_approved_reports


@pytest.fixture
def approved_group(tmp_path):
    for name in ('qc/mentor_roster_exception.json', 'docs/MENTOR_ROSTER_EXCEPTION.md', 'TEAM.md'):
        dest = tmp_path / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((ROOT / name).read_bytes())
    reports = tmp_path / 'report/team'
    reports.mkdir(parents=True)
    for mssv, name in [('2A202603129', 'Minh'), ('2A202603058', 'Van'), ('2A202603173', 'Vu')]:
        (reports / f'{mssv}_{name}.md').write_text(f'Contribution report {name}', encoding='utf-8')
    return tmp_path


def test_documented_three_person_group_is_accepted(approved_group):
    assert set(check_approved_reports(approved_group)['members']) == MEMBERS


def test_missing_mentor_approval_is_rejected(approved_group):
    path = approved_group / 'qc/mentor_roster_exception.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    data['status'] = 'PENDING'
    path.write_text(json.dumps(data), encoding='utf-8')
    with pytest.raises(ValueError, match='mentor exception'):
        check_approved_reports(approved_group)


def test_missing_member_report_is_rejected(approved_group):
    (approved_group / 'report/team/2A202603058_Van.md').unlink()
    with pytest.raises(ValueError, match='Exactly one'):
        check_approved_reports(approved_group)


def test_duplicate_real_member_is_rejected(approved_group):
    path = approved_group / 'TEAM.md'
    path.write_text(path.read_text(encoding='utf-8').replace('2A202603058', '2A202603129'), encoding='utf-8')
    with pytest.raises(ValueError, match='three approved real members'):
        check_approved_reports(approved_group)
