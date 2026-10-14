import os
import sys
from typing import NamedTuple


from util.console import pause_on_exit
from util.shipyard_config import load_config, parse_config


TARGET_FILE: str = "build.properties"
BUILDS_PATH_KEY: str = "builds_path"


class Build(NamedTuple):
    name: str
    path: str
    properties: dict[str, str]


def find_builds(root_path: str) -> list[Build]:
    builds = []
    for dirpath, dirnames, filenames in os.walk(os.path.abspath(root_path)):
        if TARGET_FILE in filenames:
            builds.append(Build(os.path.basename(dirpath), dirpath, parse_config(os.path.join(dirpath, TARGET_FILE))))
            dirnames.clear()
        else:
            dirnames.sort()
    return builds


def resolve_builds_path(argument: str | None = None) -> str:
    if argument:
        return os.path.abspath(argument)
    config = load_config()
    if config is None or not config.has(BUILDS_PATH_KEY):
        raise LookupError(f"No builds path given and no '{BUILDS_PATH_KEY}' found in a .shipyard file")
    return config.get_path(BUILDS_PATH_KEY)


def main() -> None:
    try:
        path = resolve_builds_path(sys.argv[1] if len(sys.argv) > 1 else None)
    except LookupError as error:
        sys.exit(f"{error}\nUsage: list_builds.py [builds_path]")
    if not os.path.isdir(path):
        sys.exit(f"Builds path not found: {path}")
    for build in find_builds(path):
        print(f">   {build.name}  {build.path}  {build.properties}")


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