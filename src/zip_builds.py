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
        zip_name = f"{build[2]['application_name']}-{build[2]['build_target']}-v{build[2]['application_version']}.zip"
        print(f">   {zip_name}")
        zip_build(build[1], zip_name)
