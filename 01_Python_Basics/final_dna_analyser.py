# DNA sequences to analyse

sequences = {
    "Sequence_1": "ATGCGATG",
    "Sequence_2": "GGGGCCCC",
    "Sequence_3": "ATATATAT",
    "Sequence_4": "ATGCCGTA"
}
# Function to calculate GC content

def calculate_gc(dna):
    if len(dna) == 0:
        return None

    g_count = dna.count("G")
    c_count = dna.count("C")

    gc_content = ((g_count + c_count) / len(dna)) * 100

    return gc_content
# Analyse each DNA sequence

for name, dna in sequences.items():

    dna = dna.upper()

    length = len(dna)
    a_count = dna.count("A")
    t_count = dna.count("T")
    g_count = dna.count("G")
    c_count = dna.count("C")

    gc_content = calculate_gc(dna)

    print(f"\n{name}")
    print(f"Sequence: {dna}")
    print(f"Length: {length} nucleotides")
    print(f"A: {a_count}, T: {t_count}, G: {g_count}, C: {c_count}")

    if gc_content is None:
        print("GC Content: Cannot calculate (empty sequence)")

    else:
        print(f"GC Content: {gc_content:.2f}%")
