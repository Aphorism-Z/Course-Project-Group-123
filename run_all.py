import os
from pathlib import Path
import subprocess
import sys

import certifi


ROOT = Path(__file__).resolve().parent
STAGES = (
    "scripts/acquire_data.py",
    "scripts/raw_data_quality_assessment.py",
    "scripts/clean_data.py",
    "scripts/integrate_data.py",
    "scripts/data_quality_assessment.py",
    "analyze_data.py",
)


def main():
    env = os.environ.copy()
    env.setdefault("SSL_CERT_FILE", certifi.where())
    for stage in STAGES:
        print(f"Running {stage}", flush=True)
        result = subprocess.run(
            [sys.executable, str(ROOT / stage)],
            cwd=ROOT,
            env=env,
        )
        if result.returncode:
            print(f"{stage} failed (exit status {result.returncode}).", file=sys.stderr)
            return result.returncode
    print("Workflow complete.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
