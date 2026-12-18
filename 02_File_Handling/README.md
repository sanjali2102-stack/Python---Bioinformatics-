# 02 – Python File Handling

This section explores Python file handling and its application to biological sequence data.

## Topics Covered

- Reading text files using `open()`
- Context managers (`with open()`)
- Writing and appending files
- File modes: read (`r`), write (`w`) and append (`a`)
- Reading FASTA files
- Parsing sequence identifiers and DNA sequences
- Processing multi-line FASTA sequences
- Generating sequence analysis reports

## Practical Exercises

| File | Description |
|---|---|
| `gene_data.txt` | Sample gene information |
| `read_file.py` | Reading text files |
| `write_file.py` | Writing text files |
| `append_file.py` | Appending information |
| `gene_report.txt` | Generated gene report |
| `sequences.fasta` | Sample FASTA dataset |
| `read_fasta.py` | Reading FASTA headers and sequences |
| `parse_fasta.py` | Parsing and storing sequences in a dictionary |
| `fasta_analyser.py` | Analysing FASTA sequences |
| `fasta_analysis_report.txt` | Generated sequence analysis report |

## Final Project: FASTA Sequence Analyser

The script reads a FASTA file, extracts individual sequences, calculates nucleotide counts and GC content, and generates a text report.

## Environment

- Python 3.14
- Ubuntu on WSL2
- Python virtual environment
