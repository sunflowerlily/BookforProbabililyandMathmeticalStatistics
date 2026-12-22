import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2

# ── 全局字体设置（数学公式用 Computer Modern，接近教材排版）──
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['DejaVu Serif']

# ── 待绘制的自由度 ──
ns = [1, 4, 10, 20]
x = np.linspace(0.02, 48, 2000)          # 从略大于 0 起，避免 n=1 在 0 处发散

# 画布取较矮的横向比例，适合插入 16:9 PPT 右侧半版，下方可再放两行文字
fig, ax = plt.subplots(figsize=(5.8, 4.6))

# 逐条绘制卡方分布密度曲线
for n in ns:
    ax.plot(x, chi2.pdf(x, n), lw=2.4, label=rf'$n={n}$')

# ── 坐标轴范围 ──
ax.set_xlim(0, 48)
ax.set_ylim(0, 0.38)

# ── 坐标轴样式：隐藏上/右边框，左/下边框移到过原点的位置 ──
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['left'].set_linewidth(1.2)
ax.spines['bottom'].set_linewidth(1.2)

# 箭头：置于坐标轴末端（> 表示 x 轴，^ 表示 y 轴）
ax.plot(1, 0, '>k', transform=ax.get_yaxis_transform(), clip_on=False, ms=8)
ax.plot(0, 1, '^k', transform=ax.get_xaxis_transform(), clip_on=False, ms=8)

# ── 刻度 ──
ax.set_xticks([0, 10, 20, 30, 40])
ax.set_yticks([0.0, 0.1, 0.2, 0.3])
ax.tick_params(labelsize=17, direction='out', length=6)

# ── 轴标签 ──
ax.text(0.0, 0.40, r'$f_{\chi^2}(x)$', fontsize=21)    # y 轴顶部
ax.text(48.8, -0.035, r'$x$', fontsize=21)             # x 轴右端

# ── 图例 ──
ax.legend(fontsize=18, loc='upper right', frameon=True,
          borderpad=0.8, labelspacing=0.6)

plt.tight_layout()
plt.savefig('卡方分布密度函数曲线.png', dpi=200, bbox_inches='tight')
print('已保存: 卡方分布密度函数曲线.png')
