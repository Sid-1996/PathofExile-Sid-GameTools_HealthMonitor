"""把 src/ 各模組既有的 __main__ self-check 收編進 pytest。

每個 self-check 在獨立子行程執行：它們會改動 os.environ / os.replace / sys.argv /
root logging handler，跑在 pytest 主行程會互相污染；子行程同時保證與
`python src/<module>.py` 的手動驗證路徑完全一致。

不包含 src/app.py：那是正式 GUI 啟動入口，不是 self-check（--smoke 另由打包/實機驗證）。
"""

import subprocess
import sys
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parent.parent
_SRC = _ROOT / "src"

SELF_CHECK_MODULES = [
    "auto_update",
    "capture_utils",
    "config_manager",
    "inventory_utils",
    "language_system",
    "monitor_analyzer",
    "startup_diagnostics",
]


@pytest.mark.parametrize("module", SELF_CHECK_MODULES)
def test_module_self_check(module):
    proc = subprocess.run(
        [sys.executable, str(_SRC / f"{module}.py")],
        cwd=_ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
        check=False,
    )
    assert proc.returncode == 0, f"{module} self-check 失敗:\n{proc.stdout}\n{proc.stderr}"
    assert f"{module} self-check OK" in proc.stdout, f"{module} 未輸出通過標記:\n{proc.stdout}"
