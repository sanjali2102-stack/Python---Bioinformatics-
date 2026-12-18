genes = ["TP53", "BRCA1", "EGFR", "PTEN"]

print("Original gene list:", genes)

genes.append("MYC")
print("After adding a gene:", genes)

genes.remove("EGFR")
print("After removing EGFR:", genes)

print("Total genes:", len(genes))
print("First gene:", genes[0])
