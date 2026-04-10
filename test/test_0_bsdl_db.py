import json
from pathlib import Path

import pytest

from cb_bsdl_db.bsdl_db import BsdlDb, BsdlDbFormatError, IdCodeNotFoundError


KNOWN_IDCODE = 0x06468041


def test_id_code_db_has_and_family_name_lookup():
    db = BsdlDb()

    assert db.has_id_code(KNOWN_IDCODE)

    family_name = db.get_family_name(KNOWN_IDCODE)
    assert isinstance(family_name, str)
    assert family_name != ''


def test_id_code_db_not_found_raises():
    db = BsdlDb()

    with pytest.raises(IdCodeNotFoundError):
        db.get_family_name(0xFFFFFFFF)


def test_id_code_db_custom_path(tmp_path):
    """
    Test that the BsdlDb can be initialized with a custom path
    and that it correctly loads data from it.
    """
    json_test_data = {
        'id_code_index': {
            '0x00ABC123': {
                'entity_family_name': 'FOO123*',
                'entries': [
                    {'entity_name': 'FOO123_A', 'bsdl_file': 'a.bsd'},
                    {'entity_name': 'FOO123_B', 'bsdl_file': 'b.bsd'},
                ],
            }
        }
    }

    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps(json_test_data), encoding='utf-8')

    db = BsdlDb(Path(db_path))
    assert db.has_id_code(0xF0ABC123)
    assert db.get_family_name(0xF0ABC123) == 'FOO123*'


def test_id_code_entity_family_name_not_found_raises(tmp_path):
    """
    This tests the case where the IDCODE exists but the 'entity_family_name' field is wrong.
    """
    json_test_data = {
        'id_code_index': {
            '0x00ABC123': {
                'entity_family_nameX': 'FOO123*',
                'entries': [
                    {'entity_name': 'FOO123_A', 'bsdl_file': 'a.bsd'},
                    {'entity_name': 'FOO123_B', 'bsdl_file': 'b.bsd'},
                ],
            }
        }
    }

    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps(json_test_data), encoding='utf-8')

    db = BsdlDb(Path(db_path))

    with pytest.raises(KeyError):
        db.get_family_name(0x00ABC123)


def test_id_code_db_invalid_top_level_shape_raises(tmp_path):
    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps(['not', 'an', 'object']), encoding='utf-8')

    db = BsdlDb(Path(db_path))

    with pytest.raises(BsdlDbFormatError):
        db.has_id_code(0x00ABC123)


def test_id_code_db_missing_id_code_index_raises(tmp_path):
    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps({'wrong_key': {}}), encoding='utf-8')

    db = BsdlDb(Path(db_path))

    with pytest.raises(BsdlDbFormatError):
        db.has_id_code(0x00ABC123)


def test_id_code_db_invalid_id_code_index_entry_raises(tmp_path):
    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(
        json.dumps({'id_code_index': {'0x00ABC123': 'not-an-object'}}),
        encoding='utf-8')

    db = BsdlDb(Path(db_path))

    with pytest.raises(BsdlDbFormatError):
        db.has_id_code(0x00ABC123)


def test_get_bsdl_files(tmp_path):
    """
    Test that get_bsdl_files returns the correct list of BSDL files for a given IDCODE.
    """
    json_test_data = {
        'id_code_index': {
            '0x00ABC123': {
                'entity_family_name': 'FOO123*',
                'entries': [
                    {'entity_name': 'FOO123_A', 'bsdl_file': 'a.bsd'},
                    {'entity_name': 'FOO123_B', 'bsdl_file': 'b.bsd'},
                ],
            }
        }
    }

    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps(json_test_data), encoding='utf-8')

    db = BsdlDb(Path(db_path))
    bsdl_files = db.get_bsdl_files(0x00ABC123)
    assert bsdl_files == ['a.bsd', 'b.bsd']


def test_get_bsdl_files_id_code_not_found_raises(tmp_path):
    """
    Test that get_bsdl_files raises IdCodeNotFoundError when the IDCODE is not in the database.
    """
    json_test_data = {
        'id_code_index': {
            '0x00ABC123': {
                'entity_family_name': 'FOO123*',
                'entries': [
                    {'entity_name': 'FOO123_A', 'bsdl_file': 'a.bsd'},
                    {'entity_name': 'FOO123_B', 'bsdl_file': 'b.bsd'},
                ],
            }
        }
    }

    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps(json_test_data), encoding='utf-8')

    db = BsdlDb(Path(db_path))

    with pytest.raises(IdCodeNotFoundError):
        db.get_bsdl_files(0xFFFFFFFF)


def test_get_bsdl_files_missing_entries_raises(tmp_path):
    """
    Test that get_bsdl_files raises KeyError when the 'entries' field is missing for the IDCODE.
    """
    json_test_data = {
        'id_code_index': {
            '0x00ABC123': {
                'entity_family_name': 'FOO123*',
                'entriesX': [
                    {'entity_name': 'FOO123_A', 'bsdl_file': 'a.bsd'},
                    {'entity_name': 'FOO123_B', 'bsdl_file': 'b.bsd'},
                ],
            }
        }
    }

    db_path = tmp_path / 'id_code_db.json'
    db_path.write_text(json.dumps(json_test_data), encoding='utf-8')

    db = BsdlDb(Path(db_path))

    with pytest.raises(KeyError):
        db.get_bsdl_files(0x00ABC123)
