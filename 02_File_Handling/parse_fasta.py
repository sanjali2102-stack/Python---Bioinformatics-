sequences = {}

with open("sequences.fasta", "r") as file:

    for line in file:
        line = line.strip()

        if line.startswith(">"):
            sequence_id = line[1:]
            sequences[sequence_id] = ""

        else:
            sequences[sequence_id] += line

# Display parsed sequences
for sequence_id, dna in sequences.items():
    print(f"\nSequence ID: {sequence_id}")
    print(f"Sequence: {dna}")
    print(f"Length: {len(dna)} nucleotides")
