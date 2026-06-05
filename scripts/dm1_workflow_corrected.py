#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
dm1_workflow_corrected.py
Draws the exact DM1 RNA-seq reanalysis workflow based on the project README.
Includes all main steps from processed count matrix to therapeutic prioritization.
Saves as PNG in the script's directory.
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

def create_dm1_workflow(output_filename="DM1_workflow.png"):
    # Define workflow steps as per the README (14 steps)
    steps = [
        "Processed Count Matrix\n(GSE86356, GRCh38.p13)",
        "Quality Control & Assessment\n(PCA, Clustering, Correlation)",
        "Gene Filtering\n(Low-expression removal)",
        "Gene Annotation\n(GRCh38.p13 annotation)",
        "DESeq2 Normalization\n(Median-of-ratios)",
        "Differential Expression Analysis\n(DESeq2, log2FC, FDR)",
        "Visualization\n(Volcano, MA, Heatmap of top DEGs)",
        "Functional Enrichment\n(GO, KEGG, Reactome)",
        "PPI Network Construction\n(STRING database)",
        "Hub Gene Detection\n(Degree, MCC, Bottleneck, EPC)",
        "Consensus Hub Gene Integration\n(Multi-method ranking)",
        "Transcription Factor Network\n(TRRUST, ChEA, JASPAR)",
        "Therapeutic Target Prioritization\n(Centrality + biology)",
        "Biological Insights & Reporting"
    ]

    # Figure setup (taller to fit 14 steps)
    fig_width = 11
    fig_height = 15
    fig, ax = plt.subplots(figsize=(fig_width, fig_height))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')

    # Box dimensions
    box_width = 0.7
    box_height = 0.042   # relative height per box
    start_y = 0.96
    step_y = 0.066       # vertical spacing between centers

    # Colors: gradient from light blue to dark blue (representing progression)
    colors = plt.cm.Blues(np.linspace(0.3, 0.9, len(steps)))

    # Draw boxes and arrows
    for i, step in enumerate(steps):
        y_center = start_y - i * step_y
        y_bottom = y_center - box_height/2

        # Rounded rectangle
        rect = FancyBboxPatch((0.5 - box_width/2, y_bottom),
                              box_width, box_height,
                              boxstyle="round,pad=0.02",
                              facecolor=colors[i],
                              edgecolor='black',
                              linewidth=1.5,
                              alpha=0.9)
        ax.add_patch(rect)

        # Text inside
        ax.text(0.5, y_center, step,
                ha='center', va='center',
                fontsize=9, fontweight='bold',
                wrap=True)

        # Arrow except after last
        if i < len(steps)-1:
            arrow_start = (0.5, y_center - box_height/2 - 0.005)
            arrow_end = (0.5, y_center - box_height/2 - 0.023)
            arrow = FancyArrowPatch(arrow_start, arrow_end,
                                    arrowstyle='->,head_width=0.02,head_length=0.02',
                                    color='gray',
                                    linewidth=2,
                                    mutation_scale=20)
            ax.add_patch(arrow)

    # Title and subtitle
    ax.text(0.5, 0.99, "DM1 RNA-seq Reanalysis Workflow",
            ha='center', va='top',
            fontsize=18, fontweight='bold', color='darkblue')
    ax.text(0.5, 0.02, "Starting from processed count matrix (alignment & quantification not performed)",
            ha='center', va='bottom',
            fontsize=9, style='italic', color='gray')
    ax.text(0.5, 0.01, "Memory-optimized pipeline for 8 GB RAM environment",
            ha='center', va='bottom',
            fontsize=8, color='gray')

    # Save figure
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, output_filename)
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    print(f"✅ Workflow diagram saved successfully to:\n{output_path}")

if __name__ == "__main__":
    import numpy as np  # for colormap
    create_dm1_workflow()