from Bio import SeqIO

# 使用UTF-8编码打开文件
with open("../bioSource/dna_sequence.fasta", "r", encoding="utf-8") as handle:
    for record in SeqIO.parse(handle, "fasta"):
        print(f"序列ID: {record.id}")
        print(f"描述: {record.description}")
        print(f"序列: {str(record.seq)}")
        print(f"长度: {len(record.seq)}")