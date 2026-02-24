# utils.py

import os
import subprocess
from typing import List

def run_command(command: List[str]) -> str:
    """
    Run a shell command and return its output.

    Args:
        command (List[str]): The command to run as a list of strings.

    Returns:
        str: The standard output of the command.

    Raises:
        subprocess.CalledProcessError: If the command returns a non-zero exit status.
    """
    try:
        result = subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {' '.join(command)}")
        print(f"Output: {e.stderr}")
        raise

def get_installed_python_versions() -> List[str]:
    """
    Get a list of installed Python versions.

    Returns:
        List[str]: A list of Python version strings.
    """
    try:
        output = run_command(['brew', 'list'])
        return [line for line in output.split('\n') if line.startswith('python@')]
    except subprocess.CalledProcessError:
        print("Failed to get installed Python versions.")
        return []

def install_python_version(version: str) -> None:
    """
    Install a specified Python version using Homebrew.

    Args:
        version (str): The Python version to install, e.g., '3.9'.

    Raises:
        subprocess.CalledProcessError: If the installation fails.
    """
    try:
        run_command(['brew', 'install', f'python@{version}'])
    except subprocess.CalledProcessError:
        print(f"Failed to install Python {version}.")

def switch_python_version(version: str) -> None:
    """
    Switch the current Python version using Homebrew.

    Args:
        version (str): The Python version to switch to, e.g., '3.9'.

    Raises:
        subprocess.CalledProcessError: If switching fails.
    """
    try:
        run_command(['brew', '--prefix', f'python@{version}'])
    except subprocess.CalledProcessError:
        print(f"Failed to switch to Python {version}.")