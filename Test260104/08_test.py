# 完整的简单序列分析程序
from Bio import SeqIO


def simple_sequence_analyzer(fasta_file):
    """
    最简单的序列分析器
    功能：
    1. 读取FASTA文件
    2. 显示每条序列的基本信息
    3. 计算GC含量
    4. 保存结果到文件
    """

    results = []

    # 读取文件
    with open("../bioSource/dna_sequence.fasta", "r", encoding="utf-8") as handle:
        for record in SeqIO.parse(handle, "fasta"):
            seq = str(record.seq)

            # 计算统计信息
            length = len(seq)
            gc = (seq.count("G") + seq.count("C")) / length * 100

            # 显示信息
            print("=" * 50)
            print(f"序列ID: {record.id}")
            print(f"描述: {record.description}")
            print(f"长度: {length} bp")
            print(f"GC含量: {gc:.2f}%")

            # 保存结果
            results.append({
                "ID": record.id,
                "长度": length,
                "GC含量": f"{gc:.2f}%",
                "AT含量": f"{100 - gc:.2f}%"
            })

    # 把结果保存到文件
    with open("分析结果.txt", "w") as f:
        f.write("序列分析结果\n")
        f.write("=" * 30 + "\n")
        for r in results:
            f.write(f"{r['ID']}: 长度={r['长度']}, GC={r['GC含量']}, AT={r['AT含量']}\n")

    print("\n✅ 分析完成！结果已保存到'分析结果.txt'")


# 使用示例
simple_sequence_analyzer("../bioSource/dna_sequence.fasta")
