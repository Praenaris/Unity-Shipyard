import os
import sys
import zipfile


from list_builds import find_builds


def zip_build(dir_path: str, file_name: str) -> None:
    zip_path = os.path.join(os.path.dirname(dir_path), file_name)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for file_root, _, files in os.walk(dir_path):
            for file in files:
                abs_file = os.path.join(file_root, file)
                zf.write(abs_file, os.path.relpath(abs_file, dir_path))


if __name__ == "__main__":
    path = sys.argv[1]
    results = find_builds(path)
    for build in results:
        zip_name = f"{build[2]['application_name']}-v{build[2]['application_version']}-{build[0]}.zip"
        print(f">   {zip_name}")
        zip_build(build[1], zip_name)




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