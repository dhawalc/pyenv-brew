# main.py
import argparse
from cli import CLIManager
from utils import check_homebrew_installed, list_available_python_versions

def main():
    parser = argparse.ArgumentParser(description="pyenv-brew: Manage multiple Python versions using Homebrew")
    
    subparsers = parser.add_subparsers(dest='command')
    
    # Install command
    install_parser = subparsers.add_parser('install', help='Install a specific Python version')
    install_parser.add_argument('version', type=str, help='Python version to install (e.g., 3.9.7)')
    install_parser.set_defaults(func=CLIManager.install_python_version)
    
    # Switch command
    switch_parser = subparsers.add_parser('switch', help='Switch between Python versions')
    switch_parser.add_argument('version', type=str, help='Python version to switch to (e.g., 3.9.7)')
    switch_parser.set_defaults(func=CLIManager.switch_python_version)
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all installed Python versions')
    list_parser.set_defaults(func=lambda _: print(list_available_python_versions()))
    
    args = parser.parse_args()
    
    if not check_homebrew_installed():
        print("Homebrew is not installed. Please install Homebrew first.")
        return
    
    try:
        args.func(args)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()