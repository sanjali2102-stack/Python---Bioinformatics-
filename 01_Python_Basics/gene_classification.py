genes = {
    "TP53": 53.38,
    "BRCA1": 41.77,
    "EGFR": 47.78,
    "MYC": 62.50,
    "PTEN": 39.20
}

for gene, gc_content in genes.items():

    print(f"\nGene: {gene}")
    print(f"GC Content: {gc_content:.2f}%")

    if gc_content > 60:
        print("Classification: High GC")

    elif gc_content >= 40:
        print("Classification: Moderate GC")

    else:
        print("Classification: Low GC")
