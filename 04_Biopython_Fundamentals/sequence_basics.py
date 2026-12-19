from Bio.Seq import Seq

# Create a DNA sequence with 15 nucleotides
dna = Seq("ATGCGTACGTTAGCC")

print("DNA Sequence:", dna)
print("Complement:", dna.complement())
print("Reverse Complement:", dna.reverse_complement())

rna = dna.transcribe()
print("RNA Sequence:", rna)

protein = dna.translate()
print("Protein Sequence:", protein)
