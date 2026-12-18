# List
genes = ["TP53", "BRCA1", "EGFR"]
genes.append("PTEN")
print("Genes:", genes)

# Tuple
coordinates = ("TP53", 17, "p13.1")
print("Gene coordinates:", coordinates)

# Dictionary
gene_info = {
    "gene": "TP53",
    "chromosome": 17,
    "function": "Tumour suppressor"
}
print("Gene information:", gene_info)
print("Gene function:", gene_info["function"])

# Set
nucleotides = {"A", "T", "G", "C", "A"}
print("Unique nucleotides:", nucleotides)
print("Number of unique nucleotides:", len(nucleotides))
