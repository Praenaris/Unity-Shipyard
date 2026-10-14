import os.path
import time

from tools import contexter
from tools.donotslib import DoNots
from tools.itchiolib import Itchio
import sys


MIN_ARGUMENTS: int = 2
AUTO_PROCEEDING_TIME: float = 3.0
CONTEXTER_VERSION_KEY: str = r"application_version"


def sanitize(arguments: list[str]):
    command: str = arguments[0]

    match command:

        case "--remove-donots":
            path: str = os.path.abspath(arguments[1])

            print(f"Removing DoNots from {path} ...")
            donots: DoNots = DoNots(path)

            if len(donots.list()) > 0:
                wait_for_auto_proceeding()
                donots.delete()
            else:
                print("No DoNots to remove")

        case "--push-itchio":
            path: str = os.path.abspath(arguments[4])
            username: str = arguments[1]
            product: str = arguments[2]
            channel: str = arguments[3]
            version: str = contexter.get(CONTEXTER_VERSION_KEY)
            extra_arguments: list[str] = arguments[5:]

            print(f"Pushing build {version} to {username}/{product}:{channel} from {path} ...")
            if len(extra_arguments) > 0:
                print(f"... with extra arguments {extra_arguments} ...")
            itchio: Itchio = Itchio(path, username, product, channel, version, extra_arguments)

            if itchio.valid_directory:
                wait_for_auto_proceeding()
                itchio.push()
            else:
                print("Path not valid")

        case _:
            print(f"Unknown {command} command")
            exit(1)


def wait_for_auto_proceeding():
    print(f"Proceeding automatically in {AUTO_PROCEEDING_TIME} seconds ...")
    time.sleep(AUTO_PROCEEDING_TIME)


if __name__ == '__main__':
    if len(sys.argv) < MIN_ARGUMENTS:
        print(f"The tool requires at least {MIN_ARGUMENTS} arguments: domo.py COMMAND PATH")
        exit(1)
    sanitize(sys.argv[1:])
