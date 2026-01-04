# 提取序列的前100个碱基
from Bio import SeqIO

with open("../bioSource/dna_sequence.fasta", "r", encoding="utf-8") as handle:
    for record in SeqIO.parse(handle, "fasta"):
        first_100 = record.seq[:100]  # 前100个碱基
        last_100 = record.seq[-100:]  # 后100个碱基
        print(f"{record.id} 前100bp: {first_100}")