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


def remove_donots(root_path: str) -> None:
    for child_path in find_donots(root_path):
        shutil.rmtree(child_path)


if __name__ == "__main__":
    path = sys.argv[1]
    results = find_donots(path)
    for donot in results:
        print(f">   {donot}")
        shutil.rmtree(donot)
