import os
import sys
import urllib.request


from util.console import pause_on_exit
from util.shipyard_config import load_config
from util.vdf import VdfNode, dumps


APPID_KEY: str = "steamworks_appid"
LINK_KEY: str = "steamworks_achievements_loctable_link"
OUTPUT_FILE: str = "{appid}_loc_all.vdf"
DOWNLOAD_TIMEOUT: float = 30.0

INCLUDE_ROW: str = "__INCLUDE"
INCLUDE_VALUE: str = "TRUE"
LANGKEY_ROW: str = "__STEAMWORKS_LANGKEY"
TOKEN_PREFIX: str = "ACH_"

VDF_ROOT_KEY: str = "lang"
VDF_TOKENS_KEY: str = "Tokens"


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


def build_loctable(rows: list[list[str]]) -> VdfNode:
    include_row = find_row(rows, INCLUDE_ROW)
    langkey_row = find_row(rows, LANGKEY_ROW)
    token_rows = [row for row in rows if row[0].strip().startswith(TOKEN_PREFIX)]
    languages = {}
    for column in range(1, len(include_row)):
        if cell(include_row, column).upper() != INCLUDE_VALUE:
            continue
        langkey = cell(langkey_row, column)
        if not langkey:
            raise LookupError(f"Column {column + 1} is included but has no {LANGKEY_ROW}")
        tokens = {row[0].strip(): cell(row, column) for row in token_rows if cell(row, column)}
        languages[langkey] = {VDF_TOKENS_KEY: tokens}
    return {VDF_ROOT_KEY: languages}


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
        loctable = build_loctable(rows)
    except LookupError as error:
        sys.exit(str(error))
    for langkey, language in loctable[VDF_ROOT_KEY].items():
        print(f">   {langkey}: {len(language[VDF_TOKENS_KEY])} tokens")
    output_path = os.path.join(os.getcwd(), OUTPUT_FILE.format(appid=appid))
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(dumps(loctable))
    print(f"Written {output_path}")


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