import pytest
from pathlib import Path
from pdf_compressor.main import cli
from click.testing import CliRunner


def test_cli_help():
    """Test CLI help command."""
    runner = CliRunner()
    result = runner.invoke(cli, ['--help'])
    assert result.exit_code == 0
    assert 'Compress a PDF file' in result.output
