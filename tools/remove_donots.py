import os
import re
import shutil
import sys


from list_builds import find_builds, resolve_builds_path
from util.console import pause_on_exit


DONOT_PATTERN: re.Pattern = re.compile(r"[Dd]o[Nn]ot|[Dd]ont")


def find_donots(root_path: str) -> list[str]:
    return [
        entry.path
        for build in find_builds(root_path)
        for entry in sorted(os.scandir(build.path), key=lambda entry: entry.name)
        if entry.is_dir(follow_symlinks=False) and DONOT_PATTERN.search(entry.name)
    ]


def remove_donot(donot_path: str) -> None:
    shutil.rmtree(donot_path)


def main() -> None:
    try:
        path = resolve_builds_path(sys.argv[1] if len(sys.argv) > 1 else None)
    except LookupError as error:
        sys.exit(f"{error}\nUsage: remove_donots.py [builds_path]")
    if not os.path.isdir(path):
        sys.exit(f"Builds path not found: {path}")
    donots = find_donots(path)
    if not donots:
        print("No DoNot folders to remove")
    failures = 0
    for donot in donots:
        print(f">   {donot}", flush=True)
        try:
            remove_donot(donot)
        except OSError as error:
            failures += 1
            print(f"    Failed: {error}", file=sys.stderr)
    if failures:
        sys.exit(f"{failures} DoNot folder(s) could not be removed")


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