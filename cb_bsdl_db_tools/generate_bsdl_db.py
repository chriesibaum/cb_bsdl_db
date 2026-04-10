#!/usr/bin/env python3

import argparse
import json
import os
import re
from pathlib import Path


VALID_BSDL_SUFFIXES = {'.bsd', '.bsdl', '.bsm'}


def _normalize_id_code(id_code: str) -> str:
    return ''.join(id_code.split()).upper()


def _masked_id_code_to_int(id_code: str) -> int:
    normalized_id_code = _normalize_id_code(id_code)
    if len(normalized_id_code) != 32:
        raise ValueError(f'Unexpected IDCODE length: {len(normalized_id_code)}')

    masked_id_code = f'0000{normalized_id_code[4:]}'
    if any(bit not in {'0', '1'} for bit in masked_id_code):
        raise ValueError(f'Unexpected IDCODE format: {normalized_id_code}')

    return int(masked_id_code, 2)


def build_entity_family_name(entity_names):
    """Return common entity-name pattern.

    If all names are equal, return that name.
    Otherwise return common prefix + '*' (or '*' if no common prefix exists).
    """
    if not entity_names:
        return ''

    unique_names = sorted(set(entity_names))
    if len(unique_names) == 1:
        return unique_names[0]

    common_prefix = os.path.commonprefix(unique_names)
    common_prefix = re.sub(r'[^A-Za-z0-9]+$', '', common_prefix)
    if not common_prefix:
        return '*'

    return f'{common_prefix}*'


def find_bsdl_files(root_dir):
    """Return all supported BSDL-like files under root_dir."""
    root_path = Path(root_dir)
    files = []

    for path in root_path.rglob('*'):
        if path.is_file() and path.suffix.lower() in VALID_BSDL_SUFFIXES:
            files.append(path)

    return sorted(files)


def build_id_code_index(root_dir='bsdl_file_db'):
    """Build an IDCODE index from BSDL files.

    Returns a tuple:
      (id_code_index, no_id_code_files, parse_errors)

    id_code_index format:
      {
                <IDCODE_INT>: {
                    'entity_name_common': '<family_name>',
                    'entries': [
                        {'entity_name': '<entity>', 'bsdl_file': '<path>'},
                        ...
                    ]
                }
      }
    """
    try:
        from cb_bsdl_parser.cb_bsdl import CBBsdl
    except ModuleNotFoundError as exc:
        raise ModuleNotFoundError(
            'Could not import cb_bsdl_parser parser modules. '
            'Make sure ANTLR-generated files (CBBsdlLexer.py, CBBsdlParser.py) '
            'are available in cb_bsdl_parser/.') from exc

    id_code_index = {}
    no_id_code_files = []
    parse_errors = []

    for bsdl_file in find_bsdl_files(root_dir):
        bsdl_file_str = str(bsdl_file)

        try:
            bsdl = CBBsdl(bsdl_file_str, run_checks=False)
            entity_name = bsdl.get_entity_name()

            try:
                id_code = _masked_id_code_to_int(bsdl.get_id_code())
            except ValueError:
                no_id_code_files.append(bsdl_file_str)
                continue

            if id_code not in id_code_index:
                id_code_index[id_code] = {
                    'entity_family_name': '',
                    'entries': [],
                }

            id_code_index[id_code]['entries'].append({
                'entity_name': entity_name,
                'bsdl_file': bsdl_file_str,
            })

        except Exception as exc:
            parse_errors.append({
                'bsdl_file': bsdl_file_str,
                'error': str(exc),
            })

    for id_code_data in id_code_index.values():
        entries = id_code_data['entries']
        family_name = build_entity_family_name(
            [entry['entity_name'] for entry in entries])
        id_code_data['entity_family_name'] = family_name

    return id_code_index, no_id_code_files, parse_errors


def main():
    parser = argparse.ArgumentParser(
        description='Build an IDCODE -> BSDL metadata index from a BSDL file database.')
    parser.add_argument(
        '-r', '--root-dir', default='bsdl_file_db',
        help='Root directory containing BSDL files (default: bsdl_file_db)')
    parser.add_argument(
        '-o', '--output', default='bsdl_db.json',
        help='Optional output file path for JSON result')

    args = parser.parse_args()

    id_code_index, no_id_code_files, parse_errors = build_id_code_index(args.root_dir)

    id_code_index_json = {
        f'0x{id_code:08X}': id_code_data
        for id_code, id_code_data in sorted(id_code_index.items())
    }

    result = {
        'id_code_index': id_code_index_json,
        'no_id_code_files': no_id_code_files,
        'parse_errors': parse_errors,
        'summary': {
            'id_codes': len(id_code_index),
            'entries': sum(
                len(id_code_data['entries'])
                for id_code_data in id_code_index.values()),
            'no_id_code_files': len(no_id_code_files),
            'parse_errors': len(parse_errors),
        }
    }

    json_blob = json.dumps(result, indent=2, sort_keys=True)

    if args.output:
        Path(args.output).write_text(json_blob + '\n', encoding='utf-8')
        print(f'Wrote IDCODE index to {args.output}')
    else:
        print(json_blob)


if __name__ == '__main__':
    main()
