with open("sequences.fasta", "r") as file:

    for line in file:
        line = line.strip()

        if line.startswith(">"):
            print(f"\nSequence ID: {line[1:]}")

        else:
            print(f"Sequence: {line}")
