import os
import subprocess


class Itchio:
    working_dir: str = None
    username: str = None
    product: str = None
    channel: str = None
    version: str = None
    valid_directory: bool
    extra_arguments: list[str] = []

    def __init__(self, working_dir, username, product, channel, version, extra_arguments=None):
        if extra_arguments is None:
            extra_arguments = []
        self.working_dir = working_dir
        self.username = username
        self.product = product
        self.channel = channel
        self.version = version
        self.extra_arguments = extra_arguments
        self.analyze()

    def analyze(self):
        if os.path.exists(self.working_dir) and os.path.isdir(self.working_dir) and bool(os.listdir(self.working_dir)):
            self.valid_directory = True
        else:
            self.valid_directory = False
        return self.valid_directory

    def push(self):
        command: list[str] = [r"butler", r"push"]
        command.extend([self.working_dir, f"{self.username}/{self.product}:{self.channel}"])
        command.extend([r"--userversion", self.version])
        command.extend(self.extra_arguments)
        # print(f"Running {command} ...")
        print(f"Running {' '.join(command)} ...")
        process = subprocess.run(command, capture_output=True)
        output = process.stdout.decode().strip()
        print(output)
