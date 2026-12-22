import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import f

# ── 全局字体设置（数学公式用 Computer Modern，接近教材排版）──
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['DejaVu Serif']

# ── 待绘制的自由度组合 (n1, n2) ──
params = [(1, 10), (5, 10), (10, 1), (100, 100)]
z = np.linspace(0.001, 3.6, 3000)      # 从略大于 0 起，避免 n1 小时的发散

# 画布取较矮的横向比例，适合插入 PPT 右侧半版
fig, ax = plt.subplots(figsize=(5.8, 4.6))

# 逐条绘制 F 分布密度曲线
for n1, n2 in params:
    ax.plot(z, f.pdf(z, n1, n2), lw=2.4, label=rf'$(n_1,n_2)=({n1},{n2})$')

# ── 坐标轴范围 ──
ax.set_xlim(0, 3.6)
ax.set_ylim(0, 2.05)

# ── 坐标轴样式：隐藏上/右边框，左/下边框移到过原点位置 ──
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['left'].set_linewidth(1.2)
ax.spines['bottom'].set_linewidth(1.2)

# 箭头：置于坐标轴末端（> 表示 z 轴，^ 表示竖直轴）
ax.plot(1, 0, '>k', transform=ax.get_yaxis_transform(), clip_on=False, ms=8)
ax.plot(0, 1, '^k', transform=ax.get_xaxis_transform(), clip_on=False, ms=8)

# ── 刻度 ──
ax.set_xticks([0, 1, 2, 3])
ax.set_yticks([0.0, 0.5, 1.0, 1.5, 2.0])
ax.tick_params(labelsize=17, direction='out', length=6)

# ── 轴标签 ──
ax.text(0.0, 2.12, r'$f_F(z)$', fontsize=21, ha='left')   # 竖直轴顶部
ax.text(3.68, -0.02, r'$z$', fontsize=21)                 # z 轴右端

# ── 图例 ──
ax.legend(fontsize=16, loc='upper right', frameon=True,
          borderpad=0.8, labelspacing=0.5)

plt.tight_layout()
plt.savefig('F分布密度函数曲线.png', dpi=200, bbox_inches='tight')
print('已保存: F分布密度函数曲线.png')
