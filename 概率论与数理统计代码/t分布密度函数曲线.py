import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import t, norm

# ── 全局字体设置（数学公式用 Computer Modern，接近教材排版）──
plt.rcParams['mathtext.fontset'] = 'cm'
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['DejaVu Serif']

# ── 待绘制的自由度 ──
ns = [1, 2, 6, 30]
z = np.linspace(-5.2, 5.2, 2000)

# 画布取较矮的横向比例，适合插入 PPT 右侧半版
fig, ax = plt.subplots(figsize=(5.8, 4.6))

# 标准正态 N(0,1) 参照曲线（加粗黑色，放在最前，紧贴 t 分布极限）
ax.plot(z, norm.pdf(z), color='black', lw=2.8, label=r'$N(0,1)$')

# 逐条绘制 t 分布密度曲线
for n in ns:
    ax.plot(z, t.pdf(z, n), lw=2.4, label=rf'$n={n}$')

# ── 坐标轴范围 ──
ax.set_xlim(-5.2, 5.2)
ax.set_ylim(0, 0.42)

# ── 坐标轴样式：隐藏上/右边框；y 轴（左）移到过原点 x=0；x 轴（下）置于 y=0 ──
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')      # 竖直轴线过 x=0
ax.spines['bottom'].set_position('zero')    # 水平轴线在 y=0
ax.spines['left'].set_linewidth(1.2)
ax.spines['bottom'].set_linewidth(1.2)

# 箭头：置于坐标轴末端（> 表示 z 轴，^ 表示竖直轴）
ax.plot(1, 0, '>k', transform=ax.get_yaxis_transform(), clip_on=False, ms=8)
ax.plot(0, 1, '^k', transform=ax.get_xaxis_transform(), clip_on=False, ms=8)

# ── 刻度：与原图一致，不标数字，仅保留原点 O ──
ax.set_xticks([0])
ax.set_xticklabels([r'$O$'])
ax.set_yticks([])
ax.tick_params(labelsize=17, direction='out', length=0)

# ── 轴标签 ──
ax.text(0.0, 0.44, r'$f_t(z)$', fontsize=21, ha='center')   # 竖直轴顶部
ax.text(5.35, -0.02, r'$z$', fontsize=21)                   # z 轴右端

# ── 图例 ──
ax.legend(fontsize=17, loc='upper right', frameon=True,
          borderpad=0.8, labelspacing=0.5)

plt.tight_layout()
plt.savefig('t分布密度函数曲线.png', dpi=200, bbox_inches='tight')
print('已保存: t分布密度函数曲线.png')
