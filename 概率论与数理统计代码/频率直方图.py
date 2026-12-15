import numpy as np
import matplotlib.pyplot as plt

# 1. 表格中的 100 个原始数据（按行录入）
data = np.array([
    34.6, 34.9, 35.0, 36.0, 34.6, 35.8, 35.0, 34.6, 34.9, 35.4,
    35.1, 34.4, 34.7, 36.3, 35.5, 34.2, 36.5, 35.0, 35.2, 34.7,
    35.9, 34.9, 35.5, 35.4, 34.4, 35.2, 34.7, 35.2, 35.4, 35.2,
    35.4, 34.4, 34.9, 34.0, 34.5, 35.9, 34.9, 35.6, 34.6, 35.7,
    34.6, 34.3, 34.7, 35.5, 35.7, 34.9, 35.3, 34.5, 35.0, 35.8,
    35.3, 34.6, 35.2, 35.0, 35.2, 34.4, 34.7, 35.4, 35.1, 34.7,
    33.7, 35.6, 35.2, 35.6, 35.0, 35.1, 34.8, 35.8, 34.7, 35.2,
    35.2, 34.7, 34.2, 34.6, 34.9, 35.0, 35.1, 34.8, 35.3, 36.4,
    35.0, 35.2, 34.5, 34.9, 35.5, 34.1, 35.1, 35.5, 35.2, 34.8,
    35.1, 35.2, 34.0, 35.3, 34.8, 35.3, 34.9, 35.1, 35.5, 34.4
])

# 2. 中文字体设置（兼容 macOS / Windows / Linux，避免回退到 DejaVu Sans 导致中文乱码）
plt.rcParams['font.sans-serif'] = [
    'Hiragino Sans GB', 'PingFang HK', 'Arial Unicode MS', 'STHeiti',
    'SimHei', 'Microsoft YaHei', 'Noto Sans CJK SC', 'DejaVu Sans'
]
plt.rcParams['axes.unicode_minus'] = False

# 3. 按教材表格方法分箱：左端点取 min - 0.05 = 33.65，组距 0.30，共 10 组至 36.65
#    边界精度比原始数据（0.1）多一位小数，避免观测值恰好落在区间端点上
a, h, k = 33.65, 0.30, 10
bins = np.round(a + h * np.arange(k + 1), 2)

# 计算并打印频率分布表
counts, _ = np.histogram(data, bins=bins)
freqs = counts / len(data)
print(f"{'零件直径子区间':<16}{'频数 m_i':>8}{'频率 f_i':>10}{'频率/组距':>10}")
print('-' * 46)
for i in range(k):
    print(f"{bins[i]:.2f} ~ {bins[i + 1]:.2f}    {counts[i]:>8d}{freqs[i]:>10.2f}{freqs[i] / h:>10.4f}")
print('-' * 46)
print(f"{'总计':<16}{counts.sum():>8d}{freqs.sum():>10.2f}")

fig, ax = plt.subplots(figsize=(9, 5), dpi=100)

# 绘制频率直方图（教材标准：纵轴为 频率/组距，矩形面积之和 = 1）
densities, edges, patches = ax.hist(
    data, bins=bins, density=True,
    color='#4C72B0', edgecolor='white', linewidth=1.2, alpha=0.85
)

# 【可选】若想让纵轴直接为“频率”，请注释掉上面的 ax.hist，改用下面这行并修改 ylabel：
# weights = np.ones_like(data) / len(data)
# densities, edges, patches = ax.hist(data, bins=bins, weights=weights, color='#4C72B0', edgecolor='white', linewidth=1.2, alpha=0.85)

# 在每个矩形上方标注该组频率
for rect, f in zip(patches, freqs):
    height = rect.get_height()
    ax.text(
        rect.get_x() + rect.get_width() / 2, height + 0.02,
        f'{f:.2f}', ha='center', va='bottom', fontsize=9
    )

# 美化坐标轴
ax.set_xticks(bins)
ax.set_xticklabels([f'{b:.2f}' for b in bins], rotation=30, fontsize=9)
ax.set_xlabel('零件直径', fontsize=12)
ax.set_ylabel('频率 / 组距', fontsize=12)
ax.set_title('零件直径频率直方图 (n = 100, 组数 = 10, 组距 = 0.30)', fontsize=14, pad=12)
ax.set_ylim(0, densities.max() * 1.15)
ax.grid(axis='y', linestyle='--', alpha=0.4)

plt.tight_layout()
plt.savefig('frequency_histogram.png', dpi=300)
plt.show()