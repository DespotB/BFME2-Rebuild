"""Scratch diagnostics (never part of a pull request): run judge.py with --diff on listed rows."""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, "tools/local_check")
import precheck, verify_toolchain

config = verify_toolchain.load_config(verify_toolchain.config_path())
runner = precheck.JudgeRunner("host", config, Path(".").resolve())
env = runner._host_env()
judge = [sys.executable, "tools/judge/bin/judge.py"]
for line in Path(".github/diag/targets.txt").read_text().splitlines():
    if not line.strip():
        continue
    tu, *rvas = line.split()
    print(f"\n===== {tu}", flush=True)
    subprocess.run(judge + ["HEAD", tu], env=env)
    for rva in rvas:
        print(f"\n----- {tu} --diff {rva}", flush=True)
        subprocess.run(judge + ["HEAD", tu, "--diff", rva], env=env)
