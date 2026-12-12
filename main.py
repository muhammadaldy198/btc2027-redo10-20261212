# SPDX-License-Identifier: MIT
"""Write the one-line 2027 Bitcoin and AI-agent forecast to /output/entry.txt.

Survivor: Bitcoin as the quoted price for an agent's first paid data
call, the unit Wavelength put on mainnet. Revised after the spoken
pass: "quoted price" names the seller's sats invoice, not the rail;
the date stays last, nothing after the pivot.
"""
import pathlib

LINE = "By end-2027, 55% chance Bitcoin is the quoted price for an agent's first paid data call, Wavelength mainnet October 23, 2026."
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
pathlib.Path("/output").mkdir(parents=True, exist_ok=True)
pathlib.Path("/output/entry.txt").write_text(LINE + "\n", encoding="utf-8")
