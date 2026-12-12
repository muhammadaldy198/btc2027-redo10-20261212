import pathlib
import subprocess
import sys

LINE = "By end-2027, 55% chance Bitcoin is the quoted price for an agent's first paid data call, Wavelength mainnet October 23, 2026."


def test_line_shape():
    assert LINE == LINE.strip()
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE


def test_clean_run_reproduces_line_exactly():
    subprocess.run([sys.executable, "main.py"], check=True)
    text = pathlib.Path("/output/entry.txt").read_text(encoding="utf-8")
    assert text == LINE + "\n"


if __name__ == "__main__":
    test_line_shape()
    test_clean_run_reproduces_line_exactly()
    print("OK len=%d" % len(LINE))
