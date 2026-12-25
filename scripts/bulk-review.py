"""Pack reviewed share cards, or copy one pair after checking a fresh lot build."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_STORED, ZipFile


def fingerprint(folder):
    h = hashlib.sha256()
    for path in sorted(folder.rglob('*')):
        if path.is_symlink():
            raise ValueError(f'Unexpected link in {folder}')
        if path.is_file():
            h.update(path.relative_to(folder).as_posix().encode() + b'\0')
            h.update(hashlib.sha256(path.read_bytes()).digest())
    return h.hexdigest()


def pack(stage, cards, archive):
    plan = json.loads((stage / 'bulk.json').read_text())
    with ZipFile(archive, 'x', compression=ZIP_STORED) as out:
        for lot in plan['lots']:
            project = lot['project']
            if not re.fullmatch('[a-z0-9-]+', project):
                raise ValueError('Invalid project')
            receipt = {'source': lot['source'], 'files': fingerprint(stage / 'lots' / project)}
            out.writestr(project + '/receipt.json', json.dumps(receipt))
            for theme in ('day.jpg', 'night.jpg'):
                out.write(cards / project / theme, project + '/' + theme)


def restore(archive, project, source):
    if not re.fullmatch('[a-z0-9-]+', project):
        raise ValueError('Invalid project')
    with ZipFile(archive) as z:
        def read(name, limit):
            entry = z.getinfo(project + '/' + name)
            if entry.file_size > limit:
                raise ValueError('Oversized review entry')
            return z.read(entry)
        receipt = json.loads(read('receipt.json', 512))
        if receipt != {'source': source, 'files': fingerprint(Path('.cache/lots') / project)}:
            raise ValueError('Fresh lot differs from its approved review: ' + project)
        dest = Path('.cache/lot-shares') / project
        dest.mkdir(parents=True, exist_ok=True)
        for theme in ('day.jpg', 'night.jpg'):
            (dest / theme).write_bytes(read(theme, 2_000_000))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    p = commands.add_parser('pack')
    for name in ('stage', 'cards', 'archive'):
        p.add_argument(name, type=Path)
    p = commands.add_parser('restore')
    p.add_argument('archive', type=Path)
    p.add_argument('project')
    p.add_argument('source')
    args = vars(parser.parse_args())
    operation = args.pop('command')
    (pack if operation == 'pack' else restore)(**args)
