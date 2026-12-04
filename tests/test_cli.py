"""Smoke tests for the research pilot."""

import pytest

from se_pilot_identity_preservation_cryptographic_migration.cli import main


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    """Verify that the command-line interface runs successfully."""
    assert main() == 0
    assert "Identity Preservation in Cryptographic Migration" in capsys.readouterr().out
