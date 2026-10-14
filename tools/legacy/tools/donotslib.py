import re
import os
import shutil


REGEX_PATTERN: str = r".*([Dd]o[Nn]ot|[Dd]ont).*"


class DoNots:
    working_dir: str = None
    matches: list[str] = []

    def __init__(self, working_dir):
        self.working_dir = working_dir
        self.analyze()

    def analyze(self):
        self.matches.clear()
        pattern: re.Pattern = re.compile(REGEX_PATTERN)
        for root, directories, files in os.walk(self.working_dir):
            for directory in directories:
                full_path: str = os.path.join(root, directory)
                if pattern.match(directory):
                    self.matches.append(full_path)
            for file in files:
                full_path: str = os.path.join(root, file)
                if pattern.match(file):
                    self.matches.append(full_path)
        return len(self.matches) > 0

    def list(self):
        for path in self.matches:
            print(f"- {path}")
        return self.matches

    def delete(self):
        for path in self.matches:
            if os.path.isfile(path):
                print(f"Deleting file \"{path}\" ...")
                os.remove(path)
            elif os.path.isdir(path):
                print(f"Deleting directory \"{path}\" ...")
                shutil.rmtree(path)
            else:
                print(f"Error deleting \"{path}\"")
