import json
from pathlib import Path

from anonymize_data import get_data_folder
from constants import BALLOT_YEAR
from igdb_databases import get_igdb_file_name_suffix
from my_types import HardCodedIDs


def get_file_name_for_whitelisted_igdb_ids(
    release_year: str | None = None,
) -> str:
    suffix = get_igdb_file_name_suffix(release_year)

    return get_data_folder() + "whitelisted_igdb_ids" + suffix + ".json"


def load_whitelisted_igdb_ids(
    release_year: str | None = None,
) -> HardCodedIDs:
    file_name = get_file_name_for_whitelisted_igdb_ids(release_year=release_year)

    try:
        with Path(file_name).open(encoding="utf-8") as f:
            whitelisted_igdb_ids = json.load(f)
    except FileNotFoundError:
        print(f"File {file_name} not found.")
        whitelisted_igdb_ids = {}

    return whitelisted_igdb_ids


def main(release_year: str = BALLOT_YEAR) -> bool:
    load_whitelisted_igdb_ids(release_year=release_year)

    return True


if __name__ == "__main__":
    main()
