# Session 4: Biopython Fundamentals

## Overview

This session introduces Biopython, a Python library for computational biology and bioinformatics. We explored biological sequence manipulation, sequence properties and FASTA file parsing.

## 1. Installing Biopython

Installed Biopython using pip:

```bash
python -m pip install biopython
```

Checked the installed version:

```python
import Bio
print(Bio.__version__)
```

Version used: 1.89

## 2. Biological Sequence Manipulation

Used the `Bio.Seq` module to create and manipulate DNA sequences.

Methods explored:

- `Seq()` – creates a biological sequence object.
- `.complement()` – generates the complementary DNA sequence.
- `.reverse_complement()` – generates the reverse complement.
- `.transcribe()` – converts DNA into RNA.
- `.translate()` – translates nucleotide codons into amino acids.

Practical file: `sequence_basics.py`

## 3. Sequence Properties

Used Biopython to calculate basic DNA sequence properties.

Functions explored:

- `len()` – calculates sequence length.
- `.count()` – counts individual nucleotides.
- `gc_fraction()` – calculates the GC fraction.

GC percentage was calculated as:

GC Content (%) = GC fraction × 100

Practical file: `sequence_properties.py`

## 4. FASTA File Parsing

Introduced the `Bio.SeqIO` module for reading biological sequence files.

Used:

```python
SeqIO.parse("sequences.fasta", "fasta")
```

Record attributes explored:

- `record.id` – sequence identifier.
- `record.description` – complete FASTA header.
- `record.seq` – biological sequence.
- `len(record.seq)` – sequence length.

Practical file: `read_fasta_biopython.py`

## 5. FASTA-Based GC Analysis

Combined FASTA parsing with GC content calculation to analyse multiple DNA sequences.

For each sequence, the script extracts:
- Sequence ID
- Sequence length
- GC content percentage

Practical file: `fasta_gc_analysis.py`

## Files in This Session

| File | Description |
|---|---|
| `sequence_basics.py` | DNA sequence manipulation |
| `sequence_properties.py` | Nucleotide counts and GC content |
| `sequences.fasta` | Sample FASTA dataset |
| `read_fasta_biopython.py` | FASTA parsing using SeqIO |
| `fasta_gc_analysis.py` | GC analysis of multiple FASTA records |

## Key Takeaways

- Biopython provides specialised tools for biological sequence analysis.
- The `Seq` object supports common DNA and RNA operations.
- Sequence translation reads nucleotides in codons of three.
- `SeqIO.parse()` simplifies reading biological sequence files.
- Biopython can combine sequence parsing and analysis into reproducible workflows
