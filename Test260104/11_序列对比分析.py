from Bio import SeqIO
import os


def compare_sequence(fasta_files):
    """ 比较多个序列 """

    print(" === 序列对比分析 ===")

    sequences_data = []

    for file in fasta_files:
        if os.path.exists(file):
            for record in SeqIO.parse(file, "fasta"):
                seq = str(record.seq)
                length = len(seq)

                gc = (seq.count("G") + seq.count("C")) / length * 100

                sequences_data.append({
                    'file': file,
                    'id': record.id,
                    "description": record.description,
                    'length': length,
                    'gc_content': gc
                })

    # 打印对比表格
    print(f"{'基因':<20} {'长度(bp)':<15} {'GC含量(%)':<15} {'描述'}")
    print("-" * 80)

    for data in sequences_data:
        # 提取基因名称
        gene_name = "未知"
        desc_lower = data['description'].lower()

        if 'chemokine' in desc_lower:
            gene_name = "胰岛素"
        elif 'hemoglobin' in desc_lower or 'globin' in desc_lower:
            gene_name = "血红蛋白"
        elif "lambda" in desc_lower or 'phage' in desc_lower:
            gene_name = "λ噬菌体"

        print(f"{gene_name:<20} {data['length']:<15,} {data['gc_content']:<15.2f} {data['description'][:50]}...")

        # 找到最长和最短的序列
    longest = max(sequences_data, key=lambda x: x['length'])
    shortest = min(sequences_data, key=lambda x: x['length'])
    highest_gc = max(sequences_data, key=lambda x: x['gc_content'])
    lowest_gc = min(sequences_data, key=lambda x: x['gc_content'])

    print("\n📊 统计摘要:")
    print(f"最长序列: {longest['id']} ({longest['length']:,} bp)")
    print(f"最短序列: {shortest['id']} ({shortest['length']:,} bp)")
    print(f"最高GC含量: {highest_gc['id']} ({highest_gc['gc_content']:.2f}%)")
    print(f"最低GC含量: {lowest_gc['id']} ({lowest_gc['gc_content']:.2f}%)")


fasta_files = ["NC_001416.fasta", "NM_000558.fasta", "NM_001301717.fasta"]
compare_sequence(fasta_files)
