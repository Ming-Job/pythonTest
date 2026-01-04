from Bio.Seq import Seq

dna = Seq("ATGCGTACGTA")
print(f"原始链:  {dna}")
print(f"互补链:  {dna.complement()}")
print(f"反向互补: {dna.reverse_complement()}")