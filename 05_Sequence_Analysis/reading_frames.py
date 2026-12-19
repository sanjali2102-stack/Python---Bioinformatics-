from Bio.Seq import Seq

dna = Seq("ATGAAATAG")

print("Original DNA:", dna)
print()

for frame in range(3):
    sequence = dna[frame:]
    protein = sequence.translate()

    print(f"Reading Frame +{frame + 1}:")
    print("DNA:", sequence)
    print("Protein:", protein)
    print()
