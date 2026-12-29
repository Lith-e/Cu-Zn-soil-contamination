"""Run record: every script writes its settings (config.json), software versions (env.json) and console log (log.txt)
into its output folder, so any result can be traced back to how it was made."""
from __future__ import annotations

import json
import platform
import sys
import time
from importlib import metadata
from pathlib import Path


class _Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, s):
        for st in self.streams:
            st.write(s)
            st.flush()

    def flush(self):
        for st in self.streams:
            st.flush()


def start(out: Path, args) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    log = open(out / "log.txt", "a", encoding="utf-8")
    sys.stdout = _Tee(sys.__stdout__, log)
    rec = {"command": " ".join(sys.argv), "started": time.strftime("%Y-%m-%d %H:%M:%S"), "settings": vars(args)}
    (out / "config.json").write_text(json.dumps(rec, indent=2, default=str), encoding="utf-8")
    env = {"python": sys.version, "os": platform.platform(), "machine": platform.machine()}
    for p in ("numpy", "pandas", "scipy", "scikit-learn", "joblib"):
        try:
            env[p] = metadata.version(p)
        except metadata.PackageNotFoundError:
            env[p] = None
    (out / "env.json").write_text(json.dumps(env, indent=2), encoding="utf-8")
    print(f"=== {rec['started']}  {rec['command']}")
    return rec


def finish(out: Path, rec: dict, status="ok"):
    rec["ended"] = time.strftime("%Y-%m-%d %H:%M:%S")
    rec["status"] = status
    (out / "config.json").write_text(json.dumps(rec, indent=2, default=str), encoding="utf-8")
    print(f"=== finished {rec['ended']} ({status}); outputs in {out}")
