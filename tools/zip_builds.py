import os
import sys
import zipfile


from list_builds import Build, find_builds, resolve_builds_path
from util.console import pause_on_exit


NAME_KEY: str = "application_name"
VERSION_KEY: str = "application_version"
TEMP_SUFFIX: str = ".tmp"


def zip_name(build: Build) -> str:
    return f"{build.properties[NAME_KEY]}-v{build.properties[VERSION_KEY]}-{build.name}.zip"


def zip_build(dir_path: str, file_name: str) -> str:
    zip_path = os.path.join(os.path.dirname(dir_path), file_name)
    temp_path = zip_path + TEMP_SUFFIX
    try:
        with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED, strict_timestamps=False) as zf:
            for file_root, dirs, files in os.walk(dir_path):
                dirs.sort()
                if not dirs and not files and file_root != dir_path:
                    zf.write(file_root, os.path.relpath(file_root, dir_path))
                for file in sorted(files):
                    abs_file = os.path.join(file_root, file)
                    zf.write(abs_file, os.path.relpath(abs_file, dir_path))
        os.replace(temp_path, zip_path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)
    return zip_path


def main() -> None:
    try:
        path = resolve_builds_path(sys.argv[1] if len(sys.argv) > 1 else None)
    except LookupError as error:
        sys.exit(f"{error}\nUsage: zip_builds.py [builds_path]")
    if not os.path.isdir(path):
        sys.exit(f"Builds path not found: {path}")
    builds = find_builds(path)
    if not builds:
        print("No builds to zip")
    failures = 0
    for build in builds:
        try:
            name = zip_name(build)
        except KeyError as error:
            failures += 1
            print(f"    Skipped {build.path}: missing {error} in build.properties", file=sys.stderr)
            continue
        print(f">   {name}", flush=True)
        try:
            zip_build(build.path, name)
        except OSError as error:
            failures += 1
            print(f"    Failed: {error}", file=sys.stderr)
    if failures:
        sys.exit(f"{failures} build(s) could not be zipped")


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