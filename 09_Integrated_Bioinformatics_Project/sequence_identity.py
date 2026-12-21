from Bio import SeqIO
from Bio.Align import PairwiseAligner

# Read sequences
records = list(SeqIO.parse("sequences.fasta", "fasta"))

sequence_1 = records[0].seq
sequence_2 = records[1].seq

# Perform global alignment
aligner = PairwiseAligner()
aligner.mode = "global"

alignment = aligner.align(sequence_1, sequence_2)[0]

# Calculate percentage identity
aligned_target = alignment[0]
aligned_query = alignment[1]

matches = sum(
    a == b
    for a, b in zip(aligned_target, aligned_query)
)

total_positions = len(aligned_target)

identity = (matches / total_positions) * 100

print("Sequence Identity Analysis")
print("--------------------------")
print("Identical positions:", matches)
print("Total aligned positions:", total_positions)
print("Percentage identity:", round(identity, 2), "%")
