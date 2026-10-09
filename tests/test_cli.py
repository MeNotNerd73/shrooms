"""Example black-box check for the required automated interface."""

import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_empty_move_string_writes_initial_state(tmp_path):
    output = tmp_path / "state.txt"
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "shroomscroller",
            "-f",
            str(PROJECT_ROOT / "examples" / "forest.txt"),
            "-m",
            "",
            "-o",
            str(output),
        ],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert result.stdout == result.stderr == ""
    expected = (
        "NO CLEAR\n"
        "4 4\n"
        "1 2 3 4\n"
        "2 2 3 4\n"
        "2 4 3 4\n"
        "1 2 3 4\n"
        "+ . . .\n"
        ". # . .\n"
        ". . ^ .\n"
        "L # . G"
    )
    assert output.read_text(encoding="utf-8") in (expected, expected + "\n")
