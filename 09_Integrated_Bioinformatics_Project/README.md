# Session 9: Integrated Bioinformatics Project

## Overview

This project integrates Python programming and bioinformatics libraries to analyse DNA sequences, perform pairwise sequence alignment and generate a biological sequence analysis report.

## Dataset

A FASTA file containing three hypothetical DNA sequences was used.

**File:** `sequences.fasta`

## Topics Covered

- FASTA parsing using Biopython
- DNA sequence length calculation
- GC content analysis
- Global pairwise sequence alignment
- Alignment scoring
- Percentage sequence identity
- Data organisation using Pandas
- Automated report generation

## Practical Exercises

### 1. Sequence Analysis
**File:** `sequence_analysis.py`

Extracted sequence IDs, calculated sequence lengths and determined GC content for all three sequences.

### 2. Pairwise Sequence Alignment
**File:** `sequence_alignment.py`

Performed global pairwise alignment between Gene_1 and Gene_2 using Biopython's PairwiseAligner.

Scoring parameters:
- Match: +2
- Mismatch: -1
- Gap opening: -2
- Gap extension: -0.5

Alignment score: 81.0

### 3. Sequence Identity
**File:** `sequence_identity.py`

Calculated percentage sequence identity between Gene_1 and Gene_2.

Result: 97.62% identity.

### 4. Integrated Analysis and Reporting
**File:** `final_report.py`

Combined sequence properties, alignment scoring and sequence identity calculations into a single analysis workflow.

**Output:** `bioinformatics_report.txt`

## Libraries Used

- Biopython
- Pandas

## Key Learning

This project demonstrates how Python can integrate biological sequence analysis, alignment algorithms and structured data reporting into a reproducible bioinformatics workflow.
