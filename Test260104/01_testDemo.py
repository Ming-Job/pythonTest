# 读取序列文件
with open("../bioSource/dna_sequence.fasta", "r", encoding='utf-8') as f:
    data = f.readlines()

print("文件内容：")
for line in data:
    print(line.strip())