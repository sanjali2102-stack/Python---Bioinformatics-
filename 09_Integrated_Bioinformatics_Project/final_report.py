from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
from Bio.Align import PairwiseAligner
import pandas as pd

# Read FASTA sequences
records = list(SeqIO.parse("sequences.fasta", "fasta"))

# Store sequence properties
results = []

for record in records:
    results.append({
        "Gene": record.id,
        "Length": len(record.seq),
        "GC_Content": round(gc_fraction(record.seq) * 100, 2)
    })

# Create DataFrame
df = pd.DataFrame(results)

print("Sequence Summary")
print("----------------")
print(df)

# Perform pairwise alignment
aligner = PairwiseAligner()
aligner.mode = "global"
aligner.match_score = 2
aligner.mismatch_score = -1
aligner.open_gap_score = -2
aligner.extend_gap_score = -0.5

alignment = aligner.align(records[0].seq, records[1].seq)[0]

# Calculate identity
target, query = alignment[0], alignment[1]

matches = sum(a == b for a, b in zip(target, query))
identity = matches / len(target) * 100

print("\nPairwise Alignment")
print("------------------")
print("Compared:", records[0].id, "and", records[1].id)
print("Alignment score:", alignment.score)
print("Sequence identity:", round(identity, 2), "%")

# Save report
with open("bioinformatics_report.txt", "w") as file:
    file.write("INTEGRATED BIOINFORMATICS REPORT\n")
    file.write("================================\n\n")
    file.write(df.to_string(index=False))
    file.write("\n\nPAIRWISE ALIGNMENT\n")
    file.write(f"Sequences: {records[0].id} and {records[1].id}\n")
    file.write(f"Alignment score: {alignment.score}\n")
    file.write(f"Sequence identity: {identity:.2f}%\n")

print("\nReport saved successfully!")
