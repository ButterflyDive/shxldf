# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from quantvault import __version__


def test_version() -> None:
    assert __version__ == "0.1.1"
