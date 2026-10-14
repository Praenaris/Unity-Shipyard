import subprocess

def get(key):
    process = subprocess.run([r"contexter", r"GET", key], capture_output=True)
    output = process.stdout.decode().strip()
    # print(f"Contexter - GET {key}: {output}")
    return output
