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
    words = line.split()
    if words[0] == "precheck":
        sha = words[1]
        subprocess.run(["git", "fetch", "-q", "origin", sha])
        print(f"\n===== precheck {sha}", flush=True)
        done = subprocess.run([sys.executable, "tools/local_check/precheck.py", "--base", "upstream/main",
                               "--head", sha, "--backend", "host"])
        print(f"PRECHECK_EXIT {done.returncode}", flush=True)
        continue
    rev = "HEAD"
    if len(words[0]) == 40 and all(c in "0123456789abcdef" for c in words[0]):
        rev = words.pop(0)
        subprocess.run(["git", "fetch", "-q", "origin", rev])
    tu, *rvas = words
    print(f"\n===== {rev} {tu}", flush=True)
    subprocess.run(judge + [rev, tu], env=env)
    for rva in rvas:
        print(f"\n----- {tu} --diff {rva}", flush=True)
        subprocess.run(judge + [rev, tu, "--diff", rva], env=env)
