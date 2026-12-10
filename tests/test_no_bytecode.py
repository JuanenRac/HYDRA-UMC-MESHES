# =============================================================================
# HYDRA-UMC-MESHES - tests/test_no_bytecode.py
# Copyright (C) 2026 JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
# GPL-3.0-or-later - see LICENSE
# =============================================================================
"""No compiled Python file is versioned: it can be stale and it carries the paths of the machine that compiled it."""
from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class NoBytecodeTests(unittest.TestCase):
    def test_no_compiled_file_is_tracked(self) -> None:
        if shutil.which("git") is None or not (ROOT / ".git").exists():
            self.skipTest("not a git checkout")
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines()
        self.assertEqual([name for name in tracked if "__pycache__" in name or name.endswith((".pyc", ".pyo"))], [])


if __name__ == "__main__":
    unittest.main()
