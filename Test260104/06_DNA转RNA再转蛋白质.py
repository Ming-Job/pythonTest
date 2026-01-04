from Bio.Seq import Seq

# 创建一个DNA序列
dna = Seq("ATGCGTACGTAC")

# DNA 转 RNA
rna = dna.transcribe()
print(f"DNA: {dna}")
print(f"RNA: {rna}")

# 翻译成蛋白质
protein = dna.translate()
print(f"蛋白质: {protein}")