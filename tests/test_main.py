import pytest
from unittest.mock import patch

from pyenv_brew.cli import PythonVersion, main


class TestPythonVersion:
    def test_python_versions_exist(self):
        """Test that PythonVersion enum has expected members."""
        assert PythonVersion.PYTHON_3_8.value == "3.8"
        assert PythonVersion.PYTHON_3_9.value == "3.9"
        assert PythonVersion.PYTHON_3_10.value == "3.10"


class TestCLI:
    def test_help(self):
        """Test that --help works."""
        with pytest.raises(SystemExit) as exc_info:
            with patch("sys.argv", ["pyenv-brew", "--help"]):
                main()
        assert exc_info.value.code == 0

    def test_list_help(self):
        """Test that 'list --help' works."""
        with pytest.raises(SystemExit) as exc_info:
            with patch("sys.argv", ["pyenv-brew", "list", "--help"]):
                main()
        assert exc_info.value.code == 0

    def test_install_help(self):
        """Test that 'install --help' works."""
        with pytest.raises(SystemExit) as exc_info:
            with patch("sys.argv", ["pyenv-brew", "install", "--help"]):
                main()
        assert exc_info.value.code == 0
