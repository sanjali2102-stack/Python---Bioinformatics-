from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

# Read FASTA sequences
sequences = SeqIO.parse("sequences.fasta", "fasta")

print("Sequence Analysis")
print("-----------------")

for record in sequences:
    sequence = record.seq

    print("\nSequence ID:", record.id)
    print("Length:", len(sequence), "bp")
    print("GC Content:", round(gc_fraction(sequence) * 100, 2), "%")
