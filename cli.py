import argparse
from enum import Enum
import subprocess
import sys

class PythonVersion(Enum):
    PYTHON_3_8 = "3.8"
    PYTHON_3_9 = "3.9"
    PYTHON_3_10 = "3.10"

def list_installed_versions() -> None:
    """List all installed Python versions using Homebrew."""
    try:
        output = subprocess.check_output(["brew", "list", "--formula"])
        installed_versions = [line.decode().strip() for line in output.splitlines() if "python@" in line]
        print("Installed Python versions:")
        for version in installed_versions:
            print(version)
    except subprocess.CalledProcessError as e:
        print(f"Error listing installed versions: {e}")
        sys.exit(1)

def install_python_version(version: PythonVersion) -> None:
    """Install a specific Python version using Homebrew."""
    try:
        subprocess.check_call(["brew", "install", f"python@{version.value}"])
        print(f"{version.value} has been installed.")
    except subprocess.CalledProcessError as e:
        print(f"Error installing {version.value}: {e}")
        sys.exit(1)

def switch_python_version(version: PythonVersion) -> None:
    """Switch to a specific Python version using Homebrew."""
    try:
        subprocess.check_call(["brew", "linkapps", f"python@{version.value}"])
        print(f"Switched to {version.value}.")
    except subprocess.CalledProcessError as e:
        print(f"Error switching to {version.value}: {e}")
        sys.exit(1)

def main() -> None:
    parser = argparse.ArgumentParser(description="Manage multiple Python versions using Homebrew.")
    subparsers = parser.add_subparsers(dest="command")

    list_parser = subparsers.add_parser("list", help="List all installed Python versions.")
    install_parser = subparsers.add_parser("install", help="Install a specific Python version.")
    switch_parser = subparsers.add_parser("switch", help="Switch to a specific Python version.")

    install_parser.add_argument("version", choices=[item.value for item in PythonVersion])

    args = parser.parse_args()

    if args.command == "list":
        list_installed_versions()
    elif args.command == "install":
        install_python_version(PythonVersion(args.version))
    elif args.command == "switch":
        switch_python_version(PythonVersion(args.version))

if __name__ == "__main__":
    main()