import os


CONFIG_FILE: str = ".shipyard"
QUOTES: tuple[str, ...] = ("\"", "'")


def find_config_file(start_path: str) -> str | None:
    current = os.path.abspath(start_path)
    while True:
        candidate = os.path.join(current, CONFIG_FILE)
        if os.path.isfile(candidate):
            return candidate
        parent = os.path.dirname(current)
        if parent == current:
            return None
        current = parent


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in QUOTES:
        return value[1:-1]
    return value


def parse_config(filepath: str) -> dict[str, str]:
    values = {}
    with open(filepath, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                values[key.strip()] = unquote(value.strip())
    return values


class ShipyardConfig:

    def __init__(self, filepath: str):
        self.filepath: str = os.path.abspath(filepath)
        self.directory: str = os.path.dirname(self.filepath)
        self.values: dict[str, str] = parse_config(self.filepath)

    def has(self, key: str) -> bool:
        return key in self.values

    def get(self, key: str, default: str | None = None) -> str | None:
        return self.values.get(key, default)

    def require(self, key: str) -> str:
        if key not in self.values:
            raise KeyError(f"Missing key '{key}' in {self.filepath}")
        return self.values[key]

    def get_path(self, key: str) -> str:
        return os.path.normpath(os.path.join(self.directory, self.require(key)))

    def keys(self) -> list[str]:
        return list(self.values)


def load_config(start_path: str | None = None) -> ShipyardConfig | None:
    start_paths = [start_path] if start_path else [os.getcwd(), os.path.dirname(__file__)]
    filepath = next((found for path in start_paths if (found := find_config_file(path))), None)
    return ShipyardConfig(filepath) if filepath else None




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