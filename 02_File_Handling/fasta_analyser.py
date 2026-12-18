# Function to calculate GC content

def calculate_gc(dna):
    if len(dna) == 0:
        return None

    g_count = dna.count("G")
    c_count = dna.count("C")

    return ((g_count + c_count) / len(dna)) * 100


# Parse FASTA file

sequences = {}
sequence_id = None

with open("sequences.fasta", "r") as file:

    for line in file:
        line = line.strip()

        if line.startswith(">"):
            sequence_id = line[1:]
            sequences[sequence_id] = ""

        elif sequence_id is not None:
            sequences[sequence_id] += line.upper()


# Analyse sequences and generate report

with open("fasta_analysis_report.txt", "w") as report:

    for name, dna in sequences.items():

        gc_content = calculate_gc(dna)

        a_count = dna.count("A")
        t_count = dna.count("T")
        g_count = dna.count("G")
        c_count = dna.count("C")

        report.write(f"\nSequence ID: {name}\n")
        report.write(f"Sequence Length: {len(dna)}\n")
        report.write(f"A: {a_count}, T: {t_count}, G: {g_count}, C: {c_count}\n")

        if gc_content is not None:
            report.write(f"GC Content: {gc_content:.2f}%\n")
        else:
            report.write("GC Content: Cannot calculate\n")

print("FASTA analysis completed. Report generated.")
