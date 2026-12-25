"""Check setup failures and confirm that the checker does not change files."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_setup import check_setup


def test_setup():
    with TemporaryDirectory() as directory:
        root = Path(directory)
        skill, records = root / 'skill', root / 'records'
        for folder in (skill / 'references', records):
            folder.mkdir(parents=True)
        for name in ('SKILL.md', 'references/records.md', 'references/onboarding.md'):
            (skill / name).write_text('# Instructions\n')
        config = skill / 'local-paths.json'
        assert check_setup(skill), 'Missing configuration must fail.'
        for value in (None, '', 'relative', '/bad\0path'):
            config.write_text(json.dumps({'coaching_records_folder': value}))
            assert check_setup(skill), 'Invalid paths must fail.'
        config.write_text(json.dumps({'coaching_records_folder': str(records)}))
        assert not check_setup(skill), 'An empty records folder must be valid.'
        metadata = skill / 'agents/openai.yaml'
        assert not metadata.parent.exists(), 'No OpenAI folder should be required or created.'
        metadata.parent.mkdir()
        valid = ('interface:\n  default_prompt: Use $management-coach\n'
                 'policy:\n  allow_implicit_invocation: false\n')
        metadata.write_text('')
        assert check_setup(skill), 'Present but empty metadata must fail.'
        metadata.write_text(valid.replace('false', 'true'))
        assert check_setup(skill) == ['Explicit-only invocation policy is missing.']
        metadata.write_text(valid.replace('$management-coach', 'another command'))
        assert check_setup(skill) == ['UI starter prompt needs the stable skill invocation.']
        metadata.write_text(valid)
        assert not check_setup(skill), 'Valid metadata must pass without a coach name.'
        records.rmdir()
        assert check_setup(skill), 'A missing records folder must fail.'
        assert not records.exists(), 'The checker must not create the folder.'
        records.mkdir()
        with patch.object(Path, 'iterdir', side_effect=PermissionError):
            assert check_setup(skill), 'An inaccessible folder must fail.'
        profile = records / 'profile.md'
        profile.write_bytes(b'\xff')
        assert check_setup(skill), 'An unreadable record must fail.'
        profile.write_text('[Source](missing.md)\n')
        assert check_setup(skill), 'A broken link must fail.'
        for value in ('', 'Taylor'):
            profile.write_text(f'coach_name: {value}\n')
            assert not check_setup(skill), 'A blank or custom name must be valid.'
            assert profile.read_text() == f'coach_name: {value}\n'
            assert metadata.read_text() == valid
        profile.write_text('# Background\n')
        before = {p: p.read_bytes() for p in root.rglob('*') if p.is_file()}
        assert not check_setup(skill), 'A partial profile must be valid.'
        after = {p: p.read_bytes() for p in root.rglob('*') if p.is_file()}
        assert before == after, 'The checker must not change files.'
        (skill / 'references/records.md').unlink()
        assert check_setup(skill), 'Missing skill instructions must fail.'


if __name__ == '__main__':
    test_setup()
    print('PASS: Configuration, folder access, optional records, links, and no file changes.')
