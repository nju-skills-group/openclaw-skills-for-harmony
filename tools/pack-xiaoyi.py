#!/usr/bin/env python3
"""Pack a declared, two-file prompt-only Xiaoyi Skill; never install or execute it."""
import argparse
import hashlib
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNTIME = ("SKILL.md", "module.json")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*", re.ASCII)
VERSION = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", re.ASCII)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def path_inside(root, *parts, directory=False):
    path = root
    for part in parts:
        path = path / part
        require(not path.is_symlink(), f"Symlink rejected: {path}")
    require(path.is_dir() if directory else path.is_file(), f"Missing regular {'directory' if directory else 'file'}: {path}")
    return path


def read_json(path):
    return json.loads(path.read_bytes().decode("utf-8"))


def load_package(root, slug, candidate=False):
    require(isinstance(slug, str) and len(slug) <= 64 and SLUG.fullmatch(slug), "Invalid Skill name")
    path = path_inside(root, *(('candidates', 'xiaoyi-platform', slug) if candidate else ('skills', slug)), directory=True)
    manifest = read_json(path_inside(path, 'manifest.json'))
    require(isinstance(manifest, dict), "Invalid manifest object")
    require(manifest.get('schema_version') == 1 and manifest.get('type') == 'xiaoyi-platform', 'Not a supported Xiaoyi manifest')
    require(manifest.get('status') == ('candidate' if candidate else 'published'), 'Manifest status does not match selected scope')
    require(manifest.get('slug') == slug, 'Manifest slug mismatch')
    version = manifest.get('version')
    require(isinstance(version, str) and VERSION.fullmatch(version), 'Only stable x.y.z versions are supported in this prototype')
    for name in ('README.md', 'SOURCE.md', 'LICENSE'):
        path_inside(path, name)
    path_inside(path, 'evidence', 'verification.md')
    payload = path_inside(path, 'package', directory=True)
    require(set(p.name for p in payload.iterdir()) == set(RUNTIME), 'Only SKILL.md and module.json are supported; unexpected or missing runtime files')
    records = manifest.get('files')
    require(isinstance(records, dict) and set(records) == set(RUNTIME), 'Invalid runtime manifest file list')
    data = {}
    for name in RUNTIME:
        b = path_inside(payload, name).read_bytes()
        entry = records[name]
        require(isinstance(entry, dict) and entry.get('bytes') == len(b) and entry.get('sha256') == hashlib.sha256(b).hexdigest(), f'Payload hash/size mismatch: {name}')
        data[name] = b
    skill = data['SKILL.md'].decode('utf-8')
    require(skill.startswith('---\n') and '\n---\n' in skill[4:], 'Expected LF UTF-8 simple frontmatter')
    header = skill[4:].split('\n---\n', 1)[0]
    # Not a general YAML parser: supported only for simple scalar fields in this prototype.
    lines = header.splitlines()
    fields = {}
    for line in lines:
        key, sep, value = line.partition(':')
        require(sep and key in ('name', 'description', 'license') and key not in fields and value.strip(), 'Unsupported or duplicate frontmatter field')
        fields[key] = value.strip()
    require(set(fields) == {'name', 'description', 'license'}, 'Required simple fields missing')
    require(fields['name'] == slug, 'SKILL.md name mismatch')
    require(fields['license'] == manifest.get('license'), 'License declaration mismatch')
    require(len(fields['description']) <= 512, 'Description exceeds conservative prototype limit')
    module = json.loads(data['module.json'].decode('utf-8'))
    require(module == {'version': version}, 'Only module.json with matching version is supported; tools, scripts and extra fields require a new reviewed format')
    return version, data


def archive_bytes(slug, data):
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w', compression=zipfile.ZIP_STORED) as archive:
        for name in RUNTIME:
            info = zipfile.ZipInfo(f'{slug}/{name}', date_time=(1980, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_STORED
            archive.writestr(info, data[name])
    result = out.getvalue()
    with zipfile.ZipFile(io.BytesIO(result)) as archive:
        require(archive.namelist() == [f'{slug}/{name}' for name in RUNTIME], 'Archive layout mismatch')
        require(archive.testzip() is None, 'Archive CRC failure')
        require(all(archive.read(f'{slug}/{name}') == data[name] for name in RUNTIME), 'Archive payload mismatch')
    return result


def write_archive(output, data):
    output = Path(output)
    require(output.suffix.lower() == '.zip', 'Output must end in .zip')
    require(output.parent.is_dir(), 'Output directory must already exist')
    # Exclusive create: never overwrite a file, directory, or symlink.
    with output.open('xb') as stream:
        stream.write(data)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--skill', required=True)
    parser.add_argument('--candidate', action='store_true', help='Explicitly select an unaccepted candidate, not skills/')
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--check', action='store_true', help='Validate and assemble archive in memory only')
    modes.add_argument('--output', type=Path, help='Create new ZIP at this path; no overwrite')
    args = parser.parse_args(argv)
    try:
        version, payload = load_package(ROOT, args.skill, args.candidate)
        data = archive_bytes(args.skill, payload)
        if args.output is not None:
            write_archive(args.output, data)
            print(f'ZIP: {args.output}')
        print(f"PASS: {'candidate' if args.candidate else 'published-directory'} {args.skill}@{version}; ZIP SHA-256 {hashlib.sha256(data).hexdigest()}")
        print('Static packaging only; no Xiaoyi installation, model execution or release acceptance performed.')
        return 0
    except (OSError, UnicodeError, ValueError, TypeError, KeyError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
