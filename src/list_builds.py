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


def find_dirs_with_target(root_path: str) -> list[tuple[str, str, dict[str, str]]]:
    os.chdir(root_path)
    return [
        (os.path.basename(dirpath), dirpath, parse_properties(os.path.join(dirpath, TARGET_FILE)))
        for dirpath, _, filenames in os.walk(".")
        if TARGET_FILE in filenames
    ]


if __name__ == "__main__":
    path = sys.argv[1]
    results = find_dirs_with_target(path)
    for d in results:
        print(d)