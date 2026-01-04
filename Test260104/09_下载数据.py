from Bio import Entrez
from Bio import SeqIO


def download_sequence(accession_id):
    """根据序列号下载序列"""
    Entrez.email = "1259854353@qq.com"

    try:
        # 从NCBI下载
        handle = Entrez.efetch(db="nucleotide",
                               id=accession_id,
                               rettype="fasta",
                               retmode="text")

        # 读取序列
        record = SeqIO.read(handle, "fasta")
        handle.close()

        # 保存到文件
        output_file = f"{accession_id}.fasta"
        SeqIO.write(record, output_file, "fasta")

        print(f"✅ 下载成功: {record.id}")
        print(f"   长度: {len(record.seq)} bp")
        print(f"   已保存到: {output_file}")

        return record

    except Exception as e:
        print(f"❌ 下载失败: {e}")
        return None


# 常用测试序列号
test_accessions = [
    "NM_001301717",  # 人类胰岛素
    "NM_000558",  # 血红蛋白
    "NC_001416",  # 噬菌体lambda
]

for acc in test_accessions:
    download_sequence(acc)