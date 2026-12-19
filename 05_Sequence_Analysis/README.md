# Session 5: Sequence Analysis and Manipulation

## Overview

This session explores DNA sequence analysis using Python and Biopython, including reading frames, translation, restriction enzyme analysis and motif identification.

## 1. Reading Frames and Translation

Used `Bio.Seq` to translate DNA sequences in three forward reading frames.

Concepts:
- Codons and reading frames.
- Translation into amino acids.
- Stop codons.
- Partial codon warnings.

Practical file: `reading_frames.py`

## 2. Restriction Enzyme Analysis

Used Biopython's `Bio.Restriction` module to identify restriction enzyme recognition sites.

Enzymes explored:
- EcoRI: GAATTC
- BamHI: GGATCC
- HindIII: AAGCTT

Used `enzyme.search()` to identify cut positions.

Practical file: `restriction_analysis.py`

## 3. Motif Identification

Performed exact nucleotide motif searches using Python string operations.

Concepts:
- Searching for a motif using `find()`.
- Finding all occurrences using loops.
- Converting zero-based indices into one-based biological positions.

Practical file: `motif_search.py`

## 4. Reverse Complement Analysis

Generated reverse-complement DNA sequences using Biopython and compared motif occurrence counts between orientations.

Practical file: `reverse_strand_search.py`

## Key Takeaways

- DNA sequences can be translated in multiple reading frames.
- Stop codons indicate termination of translation.
- Restriction enzymes recognise specific nucleotide sequences.
- Motif searching can identify recurring sequence patterns.
- Reverse-complement analysis is important when examining both DNA strand orientations.
