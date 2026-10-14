import os
import re
import shutil
import sys


from list_builds import find_builds

REGEX_PATTERN: str = r".*([Dd]o[Nn]ot|[Dd]ont).*"


def find_donots(root_path: str) -> list[str]:
    return [
        os.path.join(entry[1], child)
        for entry in find_builds(root_path)
        for child in os.listdir(entry[1])
        if os.path.isdir(os.path.join(entry[1], child)) and re.match(REGEX_PATTERN, child)
    ]


def remove_donot(donot_path: str) -> None:
    shutil.rmtree(donot_path)


if __name__ == "__main__":
    path = sys.argv[1]
    results = find_donots(path)
    for donot in results:
        print(f">   {donot}")
        remove_donot(donot)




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