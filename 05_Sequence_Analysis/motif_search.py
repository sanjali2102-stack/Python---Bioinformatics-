from Bio.Seq import Seq

dna = Seq("ATGCGTACGTTAGCGTACGTTAG")
motif = "CGT"

positions = []

for i in range(len(dna) - len(motif) + 1):
    if dna[i:i + len(motif)] == motif:
        positions.append(i + 1)

print("DNA Sequence:", dna)
print("Motif:", motif)
print("Total occurrences:", len(positions))
print("Positions (1-based):", positions)

