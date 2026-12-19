from Bio.Seq import Seq

dna = Seq("ATGCGTACGTTAGCGTACGTTAG")
motif = Seq("CGT")

reverse_dna = dna.reverse_complement()

print("Original DNA:", dna)
print("Reverse Complement:", reverse_dna)

print("\nMotif:", motif)

print("Forward strand occurrences:",
      dna.count(motif))

print("Reverse complement occurrences:",
      reverse_dna.count(motif))
