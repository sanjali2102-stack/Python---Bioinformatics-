from Bio.Seq import Seq
from Bio.Restriction import EcoRI, BamHI, HindIII

# Create a DNA sequence containing restriction sites
dna = Seq("ATGGAATTCCCGGGATCCAAAGCTT")

# Analyse restriction sites
enzymes = [EcoRI, BamHI, HindIII]

print("DNA Sequence:", dna)
print()

for enzyme in enzymes:
    sites = enzyme.search(dna)

    print(f"{enzyme}:")
    print("Restriction sites:", sites)
    print()
