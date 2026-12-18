dna = "ATGCGATG"

print("Sequence:", dna)
print("Length:", len(dna))
print("Number of A:", dna.count("A"))
print("Number of T:", dna.count("T"))
print("Position of CG:", dna.find("CG"))
print("DNA to RNA-like sequence:", dna.replace("T", "U"))
print("Starts with ATG:", dna.startswith("ATG"))
print("Ends with ATG:", dna.endswith("ATG"))
