"""
STEP 29 — TRIMMING PIPELINE (FASTP)

Project: DM1 Bulk RNA-seq Reanalysis
Author: Javad Hashemi

Purpose:
Preprocessing of raw FASTQ files:
- Adapter trimming
- Quality filtering
- Length filtering

Tool:
FASTP (modern RNA-seq preprocessing tool)

Note:
- No execution required for GitHub documentation
- Fully compatible with future high-performance systems
"""

from pathlib import Path
import subprocess

# =========================================================
# CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(r"E:\RNAseq_DM1_Project")

RAW_FASTQ_DIR = PROJECT_ROOT / "data" / "raw_fastq"
TRIMMED_DIR = PROJECT_ROOT / "data" / "trimmed_fastq"
REPORT_DIR = PROJECT_ROOT / "results" / "trimming"

TRIMMED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

FASTP_CMD = "fastp"
THREADS = 2


# =========================================================
# SAMPLE DISCOVERY
# =========================================================

def get_samples():
    if not RAW_FASTQ_DIR.exists():
        print(f"[WARNING] Missing directory: {RAW_FASTQ_DIR}")
        return []

    files = list(RAW_FASTQ_DIR.glob("*.fastq")) + list(RAW_FASTQ_DIR.glob("*.fastq.gz"))
    return sorted(files)


# =========================================================
# BUILD FASTP COMMAND
# =========================================================

def build_fastp_command(input_file: Path):
    output_file = TRIMMED_DIR / f"trimmed_{input_file.name}"
    html_report = REPORT_DIR / f"{input_file.stem}_fastp.html"
    json_report = REPORT_DIR / f"{input_file.stem}_fastp.json"

    cmd = [
        FASTP_CMD,
        "-i", str(input_file),
        "-o", str(output_file),

        "--thread", str(THREADS),
        "--qualified_quality_phred", "20",
        "--length_required", "30",

        "--html", str(html_report),
        "--json", str(json_report)
    ]

    return cmd, output_file


# =========================================================
# PIPELINE EXECUTION
# =========================================================

def run_pipeline():
    samples = get_samples()

    print("=== STEP 29 TRIMMING PIPELINE STARTED ===")
    print(f"[INFO] Samples detected: {len(samples)}")

    if len(samples) == 0:
        print("[INFO] No FASTQ files found. Pipeline defined but not executed.")
        return

    for s in samples:
        cmd, out = build_fastp_command(s)

        print(f"\n[SAMPLE] {s.name}")
        print(f"[OUTPUT] {out}")
        print("[COMMAND]")
        print(" ".join(cmd))

        try:
            subprocess.run(cmd, check=True)
            print(f"[OK] Completed: {s.name}")

        except FileNotFoundError:
            print("[ERROR] FASTP not installed in system.")
            break

        except subprocess.CalledProcessError as e:
            print(f"[FAILED] {s.name}")
            print(str(e))

    print("\n=== STEP 29 COMPLETED ===")


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":
    run_pipeline()