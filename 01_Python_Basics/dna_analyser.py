# DNA sequence
dna = "ATGCGATG"

# Calculate sequence length
length = len(dna)

# Count individual nucleotides
a_count = dna.count("A")
t_count = dna.count("T")
g_count = dna.count("G")
c_count = dna.count("C")

# Calculate GC and AT content
gc_content = ((g_count + c_count) / length) * 100
at_content = ((a_count + t_count) / length) * 100

# Display results
print("DNA Sequence:", dna)
print("Sequence Length:", length)
print("A:", a_count)
print("T:", t_count)
print("G:", g_count)
print("C:", c_count)
print("GC Content:", gc_content, "%")
print("AT Content:", at_content, "%")
