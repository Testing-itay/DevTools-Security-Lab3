"""Print a parcel label on the warehouse printer."""
import subprocess


def print_label(framework: str, path: str) -> int:
    cmd = ["lp", "-d", framework, path]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    return result.returncode
