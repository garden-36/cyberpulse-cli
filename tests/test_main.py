from typer.testing import CliRunner
from src.main import app

runner = CliRunner()

def test_scan_default():
    result = runner.invoke(app, ["scan"])
    assert result.exit_code == 0
    assert "CYBERPULSE" in result.stdout
    assert "All systems operational" in result.stdout

def test_scan_custom_target():
    result = runner.invoke(app, ["scan", "--target", "network"])
    assert result.exit_code == 0
    assert "network" in result.stdout

def test_pulse():
    result = runner.invoke(app, ["pulse"])
    assert result.exit_code == 0
    assert "PULSE ACTIVE" in result.stdout
