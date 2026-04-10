from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class IdCodeNotFoundError(KeyError):
    """Raised when an IDCODE is not present in the database."""


class BsdlDbFormatError(ValueError):
    """Raised when the IDCODE database JSON shape is invalid."""


def _default_db_path() -> Path:
    return Path(__file__).with_name('bsdl_db.json')


def _id_code_to_db_key(id_code: int) -> str:
    """Normalize IDCODE to database key format (masking out the upper 4 bits)."""
    masked_id_code = (id_code & 0xFFFFFFFF) & 0x0FFFFFFF
    return f'0x{masked_id_code:08X}'


class BsdlDb:
    """Convenience wrapper around the IDCODE JSON database."""

    def __init__(self, db_path: str | Path | None = None):
        self.path = Path(db_path) if db_path is not None else _default_db_path()
        self._db: dict[str, Any] | None = None

    def reload(self) -> None:
        """Force reload of database content from disk."""
        loaded_db = json.loads(self.path.read_text(encoding='utf-8'))

        if not isinstance(loaded_db, dict):
            raise BsdlDbFormatError(
                'Invalid IDCODE DB format: top-level JSON must be an object')

        id_code_index = loaded_db.get('id_code_index')
        if not isinstance(id_code_index, dict):
            raise BsdlDbFormatError(
                "Invalid IDCODE DB format: 'id_code_index' must be an object")

        for key, value in id_code_index.items():
            if not isinstance(key, str) or not isinstance(value, dict):
                raise BsdlDbFormatError(
                    "Invalid IDCODE DB format: '"
                    "'id_code_index' entries must map string keys to objects")

        self._db = loaded_db

    @property
    def db(self) -> dict[str, Any]:
        """Return loaded database, loading it on first access."""
        if self._db is None:
            self.reload()
        return self._db

    def has_id_code(self, id_code: int) -> bool:
        """Return True when the given IDCODE exists in the database."""
        normalized_id_code = _id_code_to_db_key(id_code)
        return normalized_id_code in self.db.get('id_code_index', {})

    def get_id_code_data(self, id_code: int) -> dict[str, Any]:
        """Return full stored data for one IDCODE."""
        normalized_id_code = _id_code_to_db_key(id_code)
        try:
            return self.db['id_code_index'][normalized_id_code]
        except KeyError as exc:
            raise IdCodeNotFoundError(
                f"IDCODE not found in database: {normalized_id_code}") from exc

    def get_family_name(self, id_code: int) -> str:
        """Return the entity familiy name  for the given IDCODE."""
        normalized_id_code = _id_code_to_db_key(id_code)
        id_code_data = self.get_id_code_data(id_code)

        try:
            return id_code_data['entity_family_name']
        except KeyError as exc:
            raise KeyError(
                f"Missing 'entity_family_name' for IDCODE: {normalized_id_code}") from exc

    def get_bsdl_files(self, id_code: int) -> list[str]:
        """Return list of BSDL files associated with the given IDCODE."""
        normalized_id_code = _id_code_to_db_key(id_code)
        id_code_data = self.get_id_code_data(id_code)

        try:
            entries = id_code_data['entries']
            return [entry['bsdl_file'] for entry in entries]
        except KeyError as exc:
            raise KeyError(
                f"Missing 'entries' for IDCODE: {normalized_id_code}") from exc


# Example usage
def main():  # pragma: no cover
    bsdlDb = BsdlDb()
    print(bsdlDb.get_family_name(0x0BA04477))
    bsdl_files = bsdlDb.get_bsdl_files(0x0BA04477)

    for bsdl_file in bsdl_files:
        print(f"  - {bsdl_file}")

    print(bsdlDb.get_family_name(0x06482041))
    bsdl_files = bsdlDb.get_bsdl_files(0x06482041)

    for bsdl_file in bsdl_files:
        print(f"  - {bsdl_file}")


if __name__ == "__main__":  # pragma: no cover
    main()
