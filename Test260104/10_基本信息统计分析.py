from Bio import SeqIO
import os


def basic_sequence_analysis(fasta_files):
    """基础序列分析"""
    print("=== 基础序列分析 ===")

    for file in fasta_files:
        if os.path.exists(file):
            print(f"\n🔬 分析文件：{file} ")

            for record in SeqIO.parse(file, "fasta"):
                seq = str(record.seq)
                length = len(seq)

                print(f"序列ID：{record.id}")
                print(f"描述：{record.description[:100]}...")  # 只显示前100个字

                print(f"长度：{length:,} bp")  # 千分位分隔符

                # # 碱基组成
                a = seq.count("A")
                t = seq.count("T")
                c = seq.count("C")
                g = seq.count("G")
                # other = length - (a + t + c + g)
                #
                # print(f"碱基组成：")
                # print(f"  A: {a:,} ({a / length * 100:.1f}%)")
                # print(f"  T: {t:,} ({t / length * 100:.1f}%)")
                # print(f"  G: {g:,} ({g / length * 100:.1f}%)")
                # print(f"  C: {c:,} ({c / length * 100:.1f}%)")
                # if other > 0:
                #     print(f"  其他: {other:,} ({other / length * 100:.1f}%)")

                # GC含量
                gc_content = (g + c) / length * 100
                print(f"GC含量: {gc_content:.2f}%")

                # AT/GC比例
                at_ratio = (a + t) / (g + c) if (g + c) > 0 else "无限"
                print(f"AT/GC比例: {at_ratio:.2f}")

                # 序列预览
                if length > 100:
                    print(f"前100bp: {seq[:100]}")
                    print(f"后100bp: {seq[-100:]}")
                else:
                    print(f"完整序列: {seq}")

                print("-" * 60)


fasta_files = ["NC_001416.fasta", "NM_000558.fasta", "NM_001301717.fasta"]
basic_sequence_analysis(fasta_files)
