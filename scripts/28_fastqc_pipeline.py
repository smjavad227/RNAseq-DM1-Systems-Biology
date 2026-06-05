"""
STEP 28 — FASTQC QUALITY CONTROL PIPELINE

Project: DM1 Bulk RNA-seq Reanalysis
Author: Javad Hashemi

Purpose:
Quality control of raw FASTQ files using FASTQC.
This script is designed for future full-scale RNA-seq analysis.

Notes:
- No data is required to run structure validation
- Execution depends on FASTQC installation
- Compatible with future high-performance systems
"""

from pathlib import Path
import subprocess

# =========================================================
# CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(r"E:\RNAseq_DM1_Project")

FASTQ_DIR = PROJECT_ROOT / "data" / "raw_fastq"
OUTPUT_DIR = PROJECT_ROOT / "results" / "fastqc"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

FASTQC_CMD = "fastqc"


# =========================================================
# FILE DISCOVERY
# =========================================================

def get_fastq_files():
    if not FASTQ_DIR.exists():
        print(f"[WARNING] FASTQ directory not found: {FASTQ_DIR}")
        return []

    files = list(FASTQ_DIR.glob("*.fastq")) + list(FASTQ_DIR.glob("*.fastq.gz"))
    return sorted(files)


# =========================================================
# FASTQC EXECUTION
# =========================================================

def run_fastqc(files):
    if len(files) == 0:
        print("[INFO] No FASTQ files found.")
        return

    for f in files:
        cmd = [
            FASTQC_CMD,
            str(f),
            "--outdir",
            str(OUTPUT_DIR)
        ]

        try:
            subprocess.run(cmd, check=True)
            print(f"[OK] Processed: {f.name}")

        except FileNotFoundError:
            print("[ERROR] FASTQC not installed in system.")
            break

        except subprocess.CalledProcessError as e:
            print(f"[FAILED] {f.name}")
            print(str(e))


# =========================================================
# MAIN
# =========================================================

def main():
    print("=== STEP 28 FASTQC PIPELINE STARTED ===")

    files = get_fastq_files()
    print(f"[INFO] FASTQ files detected: {len(files)}")

    run_fastqc(files)

    print("=== STEP 28 COMPLETED ===")


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":
    main()