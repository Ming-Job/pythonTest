# 计算序列长度和GC含量 （简化版）
sequence = "ATGCGTACGTAATGCGTACGTA"

# 1. 计算长度
length = len(sequence)
print(f"序列长度：{length}")

# 计算GC含量
g_count = sequence.count("G")
c_count = sequence.count("C")
gc_count = (g_count + c_count) / length * 100
print(f"G长度：{g_count}")
print(f"C长度：{c_count}")
print(f"GC含量：{gc_count: .2f}%")

# 3. 计算AT的含量
at_count = 100 - gc_count
print(f"AT含量：{at_count: .2f}%")