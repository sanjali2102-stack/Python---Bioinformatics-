def calculate_gc(dna):
    g_count = dna.count("G")
    c_count = dna.count("C")
    length = len(dna)

    gc_content = ((g_count + c_count) / length) * 100

    return gc_content


# Call the function
sequence = "ATGCGATG"

result = calculate_gc(sequence)

print(f"GC Content: {result:.2f}%")

