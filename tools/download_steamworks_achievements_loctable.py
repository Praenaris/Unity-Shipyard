import csv
import os
import sys
import urllib.request


from util.console import pause_on_exit
from util.shipyard_config import load_config
from util.system_paths import desktop_path


APPID_KEY: str = "steamworks_appid"
LINK_KEY: str = "steamworks_achievements_loctable_link"
OUTPUT_FILE: str = "{appid}-achievements-localization.csv"
DOWNLOAD_TIMEOUT: float = 30.0

INCLUDE_ROW: str = "__INCLUDE"
INCLUDE_VALUE: str = "TRUE"
LANGKEY_ROW: str = "__STEAMWORKS_LANGKEY"
TOKEN_PREFIX: str = "ACH_"
FIELD_SUFFIXES: dict[str, str] = {"_NAME": "name", "_DESC": "description"}

CSV_API_NAME_HEADER: str = "api_name"
CSV_FIELD_HEADER: str = "field"


def download_table(url: str) -> list[list[str]]:
    with urllib.request.urlopen(url, timeout=DOWNLOAD_TIMEOUT) as response:
        text = response.read().decode("utf-8-sig")
    return [line.split("\t") for line in text.splitlines() if line.strip()]


def find_row(rows: list[list[str]], key: str) -> list[str]:
    row = next((row for row in rows if row[0].strip() == key), None)
    if row is None:
        raise LookupError(f"Row '{key}' not found in the table")
    return row


def cell(row: list[str], column: int) -> str:
    return row[column].strip() if column < len(row) else ""


def find_languages(rows: list[list[str]]) -> dict[str, int]:
    include_row = find_row(rows, INCLUDE_ROW)
    langkey_row = find_row(rows, LANGKEY_ROW)
    included = [column for column in range(1, len(include_row))
                if cell(include_row, column).upper() == INCLUDE_VALUE]
    for column in included:
        if not cell(langkey_row, column):
            print(f"Skipping column {column + 1} ({cell(rows[0], column)}): included but has no {LANGKEY_ROW}",
                  file=sys.stderr)
    languages = {cell(langkey_row, column): column for column in included if cell(langkey_row, column)}
    return dict(sorted(languages.items()))


def split_key(key: str) -> tuple[str, str] | None:
    suffix = next((suffix for suffix in FIELD_SUFFIXES if key.endswith(suffix)), None)
    return (key[:-len(suffix)], FIELD_SUFFIXES[suffix]) if suffix else None


def build_loctable(rows: list[list[str]], languages: dict[str, int]) -> list[list[str]]:
    cells = {}
    for row in rows:
        key = row[0].strip()
        if not key.startswith(TOKEN_PREFIX):
            continue
        split = split_key(key)
        if split is None:
            print(f"Skipping row '{key}': no {'/'.join(FIELD_SUFFIXES)} suffix", file=sys.stderr)
            continue
        cells[split] = [cell(row, column) for column in languages.values()]
    api_names = sorted({api_name for api_name, _ in cells})
    header = [CSV_API_NAME_HEADER, CSV_FIELD_HEADER, *languages]
    body = [[api_name, field, *cells[api_name, field]]
            for api_name in api_names for field in FIELD_SUFFIXES.values() if (api_name, field) in cells]
    return [header, *body]


def output_folder() -> str:
    try:
        return desktop_path()
    except LookupError as error:
        script_folder = os.path.dirname(os.path.abspath(__file__))
        print(f"{error}, writing next to the script instead", file=sys.stderr)
        return script_folder


def main() -> None:
    config = load_config()
    if config is None:
        sys.exit("No .shipyard file found")
    try:
        appid = config.require(APPID_KEY)
        url = config.require(LINK_KEY)
    except KeyError as error:
        sys.exit(error.args[0])
    try:
        rows = download_table(url)
    except OSError as error:
        sys.exit(f"Could not download the table: {error}")
    try:
        languages = find_languages(rows)
    except LookupError as error:
        sys.exit(str(error))
    output_path = os.path.join(output_folder(), OUTPUT_FILE.format(appid=appid))
    loctable = build_loctable(rows, languages)
    for langkey in languages:
        print(f">   {langkey}")
    with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f).writerows(loctable)
    print(f"Written {output_path} ({len(loctable) - 1} rows)")


if __name__ == "__main__":
    pause_on_exit()
    main()




'''                                                                                                                '''
'''       `7MM"""Mq.`7MM"""Mq.       db     `7MM"""YMM  `7MN.   `7MF'     db     `7MM"""Mq. `7MMF' .M"""bgd        '''
'''         MM   `MM. MM   `MM.     ;MM:      MM    `7    MMN.    M      ;MM:      MM   `MM.  MM  ,MI    "Y        '''
'''         MM   ,M9  MM   ,M9     ,V^MM.     MM   d      M YMb   M     ,V^MM.     MM   ,M9   MM  `MMb.            '''
'''         MMmmdM9   MMmmdM9     ,M  `MM     MMmmMM      M  `MN. M    ,M  `MM     MMmmdM9    MM    `YMMNq.        '''
'''         MM        MM  YM.     AbmmmqMA    MM   Y  ,   M   `MM.M    AbmmmqMA    MM  YM.    MM  .     `MM        '''
'''         MM        MM   `Mb.  A'     VML   MM     ,M   M     YMM   A'     VML   MM   `Mb.  MM  Mb     dM        '''
'''       .JMML.    .JMML. .JMM.AMA.   .AMMA.JMMmmmmMMM .JML.    YM .AMA.   .AMMA.JMML. .JMM.JMML.P"Ybmmd"         '''
'''                                                                                                                '''
'''                 Licensed under the Apache License, Version 2.0.  See LICENSE.md for more info.                 '''
'''                                     Copyright © 2026. All rights reserved.                                     '''
'''                                                                                                                '''