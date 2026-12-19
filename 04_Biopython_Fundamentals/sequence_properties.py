from Bio.Seq import Seq
from Bio.SeqUtils import gc_fraction

# Create DNA sequence
dna = Seq("ATGCGTACGTTAGCC")

# Calculate sequence properties
length = len(dna)
gc = gc_fraction(dna) * 100

print("DNA Sequence:", dna)
print("Sequence Length:", length)
print("Adenine (A):", dna.count("A"))
print("Thymine (T):", dna.count("T"))
print("Guanine (G):", dna.count("G"))
print("Cytosine (C):", dna.count("C"))
print(f"GC Content: {gc:.2f}%")
