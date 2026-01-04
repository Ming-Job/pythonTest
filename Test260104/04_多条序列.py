# 假设文件中有多条序列
from Bio import SeqIO

print("=== 序列统计 ===")

with open("../bioSource/dna_sequence.fasta", "r", encoding="utf-8") as handle:
    for record in SeqIO.parse(handle, "fasta"):
        seq = str(record.seq)
        gc = (seq.count("G") + seq.count("C")) / len(seq) * 100
        print(f"{record.id:20} 长度:{len(seq):5} GC:{gc:.1f}%")