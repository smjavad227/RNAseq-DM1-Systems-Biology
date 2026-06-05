"""
STEP 31 — FEATURECOUNTS PIPELINE

Project: DM1 Bulk RNA-seq Reanalysis
Author: Javad Hashemi

Purpose:
Gene-level quantification from aligned BAM files.

Tool:
featureCounts (Subread package)

Output:
Raw gene count matrix for downstream DESeq2 analysis.

Note:
- Designed for future execution environments
- Compatible with large-scale RNA-seq studies
- Safe for documentation on low-resource systems
"""

from pathlib import Path
import subprocess

# =========================================================
# CONFIGURATION
# =========================================================

PROJECT_ROOT = Path(r"E:\RNAseq_DM1_Project")

ALIGNMENT_DIR = PROJECT_ROOT / "results" / "alignment"
COUNTS_DIR = PROJECT_ROOT / "results" / "counts"
ANNOTATION_FILE = PROJECT_ROOT / "reference" / "annotation.gtf"

COUNTS_DIR.mkdir(parents=True, exist_ok=True)

THREADS = 2


# =========================================================
# SAMPLE DISCOVERY
# =========================================================

def get_bam_files():
    """
    Detect BAM files from alignment step.
    """
    if not ALIGNMENT_DIR.exists():
        print(f"[WARNING] Missing directory: {ALIGNMENT_DIR}")
        return []

    files = list(ALIGNMENT_DIR.glob("*.bam"))
    return sorted(files)


# =========================================================
# FEATURECOUNTS COMMAND BUILDER
# =========================================================

def build_featurecounts_command(bam_files):
    """
    Build featureCounts command for all BAM files.
    """

    output_file = COUNTS_DIR / "gene_counts.txt"

    cmd = [
        "featureCounts",
        "-T", str(THREADS),
        "-a", str(ANNOTATION_FILE),
        "-o", str(output_file),
    ]

    # Add BAM inputs
    for bam in bam_files:
        cmd.append(str(bam))

    return cmd, output_file


# =========================================================
# PIPELINE EXECUTION
# =========================================================

def run_featurecounts():
    bam_files = get_bam_files()

    print("=== STEP 31 FEATURECOUNTS PIPELINE STARTED ===")
    print(f"[INFO] BAM files detected: {len(bam_files)}")

    if len(bam_files) == 0:
        print("[INFO] No BAM files found. Pipeline defined only.")
        return

    cmd, out = build_featurecounts_command(bam_files)

    print(f"\n[OUTPUT] {out}")
    print("[COMMAND]")
    print(" ".join(cmd))

    try:
        subprocess.run(cmd, check=True)
        print("[OK] Gene counting completed successfully")

    except FileNotFoundError:
        print("[ERROR] featureCounts not installed (Subread package missing)")

    except subprocess.CalledProcessError as e:
        print("[FAILED] featureCounts execution error")
        print(str(e))

    print("\n=== STEP 31 COMPLETED ===")


# =========================================================
# ENTRY POINT
# =========================================================

if __name__ == "__main__":
    run_featurecounts()