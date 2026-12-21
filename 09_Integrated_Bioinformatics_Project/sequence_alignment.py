from Bio import SeqIO
from Bio.Align import PairwiseAligner

# Read FASTA sequences
records = list(SeqIO.parse("sequences.fasta", "fasta"))

# Select two sequences
sequence_1 = records[0].seq
sequence_2 = records[1].seq

# Create pairwise aligner
aligner = PairwiseAligner()

# Set global alignment
aligner.mode = "global"

# Set alignment scoring
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -0.5

# Perform alignment
alignments = aligner.align(sequence_1, sequence_2)

# Display best alignment
best_alignment = alignments[0]

print("Global Pairwise Alignment")
print("-------------------------")
print(best_alignment)
print("Alignment Score:", best_alignment.score)
