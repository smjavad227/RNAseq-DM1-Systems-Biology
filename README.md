# DM1 RNA-seq Reanalysis Project

## Overview

This repository presents a comprehensive secondary reanalysis of publicly available human bulk RNA-seq data from patients with Myotonic Dystrophy Type 1 (DM1). The project aims to identify disease-associated transcriptional alterations, dysregulated biological pathways, hub genes, transcription factor regulators, and potential therapeutic targets using a reproducible and memory-efficient computational workflow.

The analysis was designed and executed on a standard laptop environment (8 GB RAM) while maintaining reproducibility and publication-oriented analytical standards.

---

## Scientific Objectives

The primary objectives of this study are:

* Identification of differentially expressed genes (DEGs) in DM1 skeletal muscle tissue.
* Characterization of dysregulated biological pathways.
* Construction of protein–protein interaction (PPI) networks.
* Discovery of biologically relevant hub genes.
* Inference of transcription factor (TF) regulatory networks.
* Prioritization of potential therapeutic targets for future investigation.

---

## Dataset

### Disease

Myotonic Dystrophy Type 1 (DM1)

### Source

Gene Expression Omnibus (GEO)

Dataset:

GSE86356

### Sample Type

Human tibialis anterior skeletal muscle biopsies

### Input Data

Processed gene count matrix

### Reference Genome

GRCh38.p13

### Study Design

Disease vs Control comparison

---

## Analysis Workflow

Dataset Acquisition

↓

Data Inspection & Metadata Validation

↓

Gene Filtering

↓

DESeq2 Normalization

↓

Quality Control (PCA, Clustering, Correlation)

↓

Differential Expression Analysis

↓

Functional Enrichment (GO, KEGG, Reactome)

↓

STRING Protein–Protein Interaction Network

↓

Hub Gene Identification

↓

Transcription Factor Regulatory Analysis

↓

Therapeutic Target Prioritization

---

## Repository Structure

```text
RNAseq_DM1_Project/

├── data/
│   ├── raw/
│   ├── processed/
│   ├── regulatory/
│   └── raw_fastq/
│
├── metadata/
│
├── scripts/
│
├── results/
│   ├── qc/
│   ├── dge/
│   ├── enrichment/
│   └── networks/
│
├── figures/
│   ├── qc/
│   ├── dge/
│   ├── enrichment/
│   └── networks/
│
├── docs/
│
├── notebooks/
│
├── environment/
│
├── DM1_workflow.png
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Methods

### Quality Control

* Sample metadata validation
* Principal Component Analysis (PCA)
* Hierarchical clustering
* Sample correlation analysis
* Expression distribution assessment

### Differential Expression Analysis

* PyDESeq2
* Median-of-ratios normalization
* Log2 Fold Change estimation
* Benjamini–Hochberg FDR correction

### Functional Enrichment

* Gene Ontology (GO)
* KEGG Pathway Analysis
* Reactome Pathway Analysis

### Network Analysis

* STRING database
* Cytoscape
* CytoHubba

Hub gene prioritization was performed using multiple network centrality metrics:

* Degree
* MCC
* EPC
* Bottleneck

Consensus and weighted ranking approaches were used to identify robust candidate hub genes.

### Regulatory Analysis

* TRRUST v2 database
* TF–target interaction analysis
* Regulatory network construction
* Identification of candidate upstream regulators

### Therapeutic Prioritization

Candidate genes were ranked based on:

* Network centrality
* Functional relevance
* Literature support
* Disease association

---

## Memory-Safe Design

This project was specifically designed for execution on systems with limited computational resources.

Key principles include:

* Avoidance of large genome-wide correlation matrices
* Minimal dataframe duplication
* Incremental saving of intermediate results
* Sample-level QC instead of genome-wide heatmaps
* External network visualization using Cytoscape
* Efficient memory management throughout the workflow

Target hardware:

* RAM: 8 GB
* CPU: Standard laptop processor
* GPU: Not required

---

## Reproducibility

Create a Python environment and install dependencies:

```bash
pip install -r requirements.txt
```

Run scripts sequentially:

```bash
cd scripts

python 01_data_inspection.py
python 02_metadata_inspection.py
python 03_build_metadata.py
...
python 27_weighted_hub_ranking.py
```

Optional FASTQ preprocessing scripts are provided for users who wish to perform primary RNA-seq processing on higher-performance systems.

---

## Key Outputs

The repository contains:

* Differential expression results
* Volcano and MA plots
* PCA and clustering analyses
* Functional enrichment results
* STRING interaction networks
* Hub gene rankings
* TF–gene regulatory networks
* Therapeutic candidate prioritization tables

---

## Limitations

* Secondary analysis based on publicly available count matrices.
* No raw-read alignment or transcript quantification was performed in the primary study workflow.
* Results depend on the quality and design of the source dataset.
* Regulatory inference is based on existing curated databases and should be experimentally validated.

---

## Future Directions

Potential future extensions include:

* Multi-dataset meta-analysis
* Alternative splicing analysis
* Isoform-level investigation
* Integration with proteomics data
* Drug repurposing analysis
* Experimental validation of prioritized targets

---

## Author

Seyed Mohammad Javad (Javad) Hashemi

Master of Molecular and Cellular Biology

## Citation

If you use this repository in academic work, please cite the original dataset publication and reference this repository appropriately.

---

## License

MIT License
