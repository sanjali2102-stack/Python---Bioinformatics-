from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

# Read FASTA file and analyse each sequence
for record in SeqIO.parse("sequences.fasta", "fasta"):

    length = len(record.seq)
    gc = gc_fraction(record.seq) * 100

    print("Sequence ID:", record.id)
    print("Sequence Length:", length)
    print(f"GC Content: {gc:.2f}%")
    print("-" * 40)
