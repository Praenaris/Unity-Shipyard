import os
import sys


TARGET_FILE = "build.properties"


def parse_properties(filepath: str) -> dict[str, str]:
    props = {}
    with open(filepath) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, value = line.partition("=")
                props[key.strip()] = value.strip()
    return props


def find_builds(root_path: str) -> list[tuple[str, str, dict[str, str]]]:
    return [
        (os.path.basename(dirpath), dirpath, parse_properties(os.path.join(dirpath, TARGET_FILE)))
        for dirpath, _, filenames in os.walk(root_path)
        if TARGET_FILE in filenames
    ]


if __name__ == "__main__":
    path = sys.argv[1]
    results = find_builds(path)
    for build in results:
        print(f">   {build}")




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