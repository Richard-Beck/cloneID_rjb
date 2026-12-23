#!/usr/bin/env python3
"""Repackage snapshots with a new password, publish a release, and deploy Pages."""
import argparse
from datetime import datetime, timezone
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', default='Richard-Beck/cloneID_rjb')
    args = parser.parse_args()
    for command in ('git', 'gpg', 'gh'):
        if shutil.which(command) is None:
            parser.error(f'Required command is missing: {command}')
    if not (ROOT / 'tmp/checkpoint/source-plan.json').is_file():
        parser.error('Missing source plan; run python3 scripts/checkpoint_sources.py first')
    target = subprocess.check_output(
        ['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    subprocess.run(['gh', 'auth', 'status'], cwd=ROOT, check=True)
    tag = 'snapshots-' + datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S-%f')
    assets = ROOT / 'tmp/checkpoint' / tag
    subprocess.run(
        [sys.executable, str(ROOT / 'scripts/package_checkpoint.py'),
         '--output', str(assets)], cwd=ROOT, check=True)
    subprocess.run(
        [sys.executable, str(ROOT / 'scripts/publish_checkpoint.py'),
         '--assets', str(assets), '--tag', tag, '--target', target,
         '--repo', args.repo], cwd=ROOT, check=True)
    subprocess.run(
        ['gh', 'workflow', 'run', 'downloads-pages.yml', '--repo', args.repo,
         '-f', 'release_tag=' + tag], cwd=ROOT, check=True)
    print(f'Pages deployment requested for {tag}.')


if __name__ == '__main__':
    main()
