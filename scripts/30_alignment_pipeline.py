"""
STEP 30 — ALIGNMENT PIPELINE (RNA-seq)

Project: DM1 Bulk RNA-seq Reanalysis
Author: Javad Hashemi

Purpose:
Alignment of trimmed FASTQ reads to reference genome.

Supports future execution using:
- HISAT2 (lightweight, recommended for laptop-scale)
- STAR (high-performance, cluster-ready)

Note:
- Designed for reproducibility
- Safe for documentation on low-resource systems
- Execution depends on external tools + reference genome
"""

from pathlib import Path
import subprocess

# =========================================================
# CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(r"E:\RNAseq_DM1_Project")

TRIMMED_DIR = PROJECT_ROOT / "data" / "trimmed_fastq"
ALIGNMENT_DIR = PROJECT_ROOT / "results" / "alignment"
REF_DIR = PROJECT_ROOT / "reference"

ALIGNMENT_DIR.mkdir(parents=True, exist_ok=True)

# Choose aligner: HISAT2 (default lightweight)
ALIGNER = "hisat2"

THREADS = 2

# Reference genome index (to be provided in future environment)
HISAT2_INDEX = REF_DIR / "hisat2_index"


# =========================================================
# SAMPLE DISCOVERY
# =========================================================

def get_samples():
    if not TRIMMED_DIR.exists():
        print(f"[WARNING] Missing directory: {TRIMMED_DIR}")
        return []

    files = list(TRIMMED_DIR.glob("*.fastq")) + list(TRIMMED_DIR.glob("*.fq"))
    return sorted(files)


# =========================================================
# ALIGNMENT COMMAND BUILDER
# =========================================================

def build_alignment_command(sample: Path):
    output_sam = ALIGNMENT_DIR / f"{sample.stem}.sam"

    if ALIGNER == "hisat2":
        cmd = [
            "hisat2",
            "-x", str(HISAT2_INDEX),
            "-U", str(sample),
            "-S", str(output_sam),
            "-p", str(THREADS)
        ]

    elif ALIGNER == "star":
        cmd = [
            "STAR",
            "--runThreadN", str(THREADS),
            "--genomeDir", str(REF_DIR / "star_index"),
            "--readFilesIn", str(sample),
            "--outFileNamePrefix", str(ALIGNMENT_DIR / sample.stem)
        ]

    else:
        raise ValueError("Unsupported aligner selected")

    return cmd, output_sam


# =========================================================
# PIPELINE EXECUTION
# =========================================================

def run_alignment():
    samples = get_samples()

    print("=== STEP 30 ALIGNMENT PIPELINE STARTED ===")
    print(f"[INFO] Samples detected: {len(samples)}")
    print(f"[INFO] Aligner selected: {ALIGNER}")

    if len(samples) == 0:
        print("[INFO] No trimmed FASTQ files found. Pipeline defined only.")
        return

    for s in samples:
        cmd, out = build_alignment_command(s)

        print(f"\n[SAMPLE] {s.name}")
        print(f"[OUTPUT] {out}")
        print("[COMMAND]")
        print(" ".join(cmd))

        try:
            subprocess.run(cmd, check=True)
            print(f"[OK] Aligned: {s.name}")

        except FileNotFoundError:
            print("[ERROR] Alignment tool not installed (hisat2/star).")
            break

        except subprocess.CalledProcessError as e:
            print(f"[FAILED] {s.name}")
            print(str(e))

    print("\n=== STEP 30 COMPLETED ===")


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":
    run_alignment()