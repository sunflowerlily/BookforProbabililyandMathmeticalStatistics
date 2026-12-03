import math
import numpy as np
import matplotlib.pyplot as plt

# 1. 全局字体与学术公式样式设置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'stix'

# 2. 定义标准正态分布的 PDF 和 CDF（不依赖 scipy）
def norm_pdf(z):
    return (1.0 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * z**2)

erf_vec = np.vectorize(math.erf)
def norm_cdf(z):
    return 0.5 * (1.0 + erf_vec(z / np.sqrt(2.0)))

# 3. 准备数据与区间参数
z = np.linspace(-4, 4, 1000)
pdf_y = norm_pdf(z)
cdf_y = norm_cdf(z)

a, b = -1, 2
Fa, Fb = float(norm_cdf(a)), float(norm_cdf(b))

# 配色方案（呼应 PPT 整体风格）
c_curve = '#1A365D'    # 主曲线：深学术蓝
c_accent = '#D84A27'   # 重点高亮：橙红（与标题横线一致）
c_shade = '#F4A28C'    # 阴影填充：浅暖橙
c_guide = '#718096'    # 辅助虚线：中性灰

# 4. 创建上下对齐的双子图
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(4.2, 4.8), dpi=150, sharex=True,
                               gridspec_kw={'hspace': 0.2})

# ================= 上图：概率密度函数 φ(z) =================
ax1.plot(z, pdf_y, color=c_curve, linewidth=2.2, zorder=3)

# 阴影填充 [-1, 2]
z_fill = z[(z >= a) & (z <= b)]
ax1.fill_between(z_fill, 0, norm_pdf(z_fill), color=c_shade, alpha=0.65, zorder=2)

# 两条垂直对齐虚线
for val in [a, b]:
    ax1.axvline(val, color=c_guide, linestyle='--', linewidth=1.2, alpha=0.85, zorder=1)

# 在阴影内部清爽标注面积
ax1.text(0.18, 0.13, '阴影面积\n' + r'$\approx 0.8185$', ha='center', va='center',
         fontsize=12.5, fontweight='bold', color='#8C2D19', zorder=4)

ax1.set_ylabel(r'$\phi(z)$', fontsize=14, color='#1A202C')
ax1.set_ylim(0, 0.45)
ax1.set_yticks([0.0, 0.1, 0.2, 0.3, 0.4])

# ================= 下图：分布函数 Φ(z) =================
ax2.plot(z, cdf_y, color=c_curve, linewidth=2.2, zorder=3)

# 两条垂直对齐虚线（与上图严格上下贯通）
for val in [a, b]:
    ax2.axvline(val, color=c_guide, linestyle='--', linewidth=1.2, alpha=0.85, zorder=1)

# 从 (2, Φ(2)) 向左引出水平参考虚线到 z = -1
ax2.plot([a, b], [Fb, Fb], color=c_guide, linestyle=':', linewidth=1.4, zorder=2)

# 标记两个关键点
ax2.scatter([a, b], [Fa, Fb], color=c_accent, s=55, zorder=5)

# 在 z = -1 处绘制橙红色双向箭头，直观展示“高度差”
ax2.annotate('', xy=(a, Fb), xytext=(a, Fa),
             arrowprops=dict(arrowstyle='<->', color=c_accent, lw=2.0, shrinkA=3, shrinkB=3),
             zorder=4)

# 标注高度差（放在左侧大片空白区，完全不遮挡曲线）
ax2.text(a - 0.18, (Fa + Fb) / 2,
         r'$\Phi(2) - \Phi(-1)$' + '\n' + r'$\approx 0.8185$',
         ha='right', va='center', fontsize=12.5, fontweight='bold', color=c_accent)

# 标注两个端点的函数值
ax2.text(a - 0.18, Fa - 0.02, r'$\Phi(-1) \approx 0.1587$',
         ha='right', va='top', fontsize=11, color='#4A5568')
ax2.text(b + 0.15, Fb - 0.06, r'$\Phi(2) \approx 0.9772$',
         ha='left', va='top', fontsize=11, color='#4A5568')

ax2.set_ylabel(r'$\Phi(z)$', fontsize=14, color='#1A202C')
ax2.set_xlabel(r'$z$', fontsize=14, color='#1A202C')
ax2.set_ylim(0, 1.05)
ax2.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])

# ================= 统一极简坐标轴美化 =================
for ax in (ax1, ax2):
    ax.set_xlim(-4, 4)
    ax.set_xticks(range(-4, 5))
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#4A5568')
    ax.spines['bottom'].set_color('#4A5568')
    ax.tick_params(colors='#2D3748', labelsize=11)
    ax.grid(axis='y', linestyle=':', alpha=0.35, color='#A0AEC0')

plt.savefig('std_normal_interval.png', dpi=300, transparent=True, bbox_inches='tight')
plt.show()