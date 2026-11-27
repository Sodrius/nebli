"""Amplia o executor vivo sem interromper nem repetir os lotes ativos."""
import json
import os
import sys
from pathlib import Path

_target_pool = None
for _frame in sys._current_frames().values():
    while _frame is not None:
        if (_frame.f_code.co_name == "generate"
                and _frame.f_globals.get("__name__") == "__main__"
                and "executor" in _frame.f_locals):
            _target_pool = _frame.f_locals["executor"]
            break
        _frame = _frame.f_back
    if _target_pool is not None:
        break
if _target_pool is None:
    raise RuntimeError("Executor de Tabs não localizado; nada alterado")
_previous = _target_pool._max_workers
_target_pool._max_workers = max(_previous, 8)
for _ in range(max(0, 8 - len(_target_pool._threads))):
    _target_pool._adjust_thread_count()
_result = {"pid": os.getpid(), "antes": _previous,
           "limite": _target_pool._max_workers,
           "threads": len(_target_pool._threads)}
Path("/Users/davisousa/NEBLI/arquivos-trabalho/tabs-2026-11-17/workers-ampliados.json").write_text(
    json.dumps(_result, ensure_ascii=False), encoding="utf-8")
print("  Paralelismo ampliado sem interromper lotes:", _result, flush=True)
