import numpy as np
import matplotlib.pyplot as plt

# 1. 全局字体与样式设置（适配中文与数学公式）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'stix'  # 让 μ, σ 显示为优雅的学术斜体

# 2. 生成标准正态曲线数据
x = np.linspace(-4, 4, 1000)
y = (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x**2)

fig, ax = plt.subplots(figsize=(8, 4.8), dpi=300)

# 3. 分层填充阴影（由浅到深，蓝灰极简配色）
# ±3σ (浅蓝)
x3 = x[(x >= -3) & (x <= 3)]
ax.fill_between(x3, 0, (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x3**2),
                color='#D6E6F4', alpha=0.95)
# ±2σ (中蓝)
x2 = x[(x >= -2) & (x <= 2)]
ax.fill_between(x2, 0, (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x2**2),
                color='#8BBCE6', alpha=0.95)
# ±1σ (深蓝)
x1 = x[(x >= -1) & (x <= 1)]
ax.fill_between(x1, 0, (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * x1**2),
                color='#2B6CB0', alpha=0.90)

# 4. 绘制主曲线与关键刻度垂线
ax.plot(x, y, color='#1A365D', linewidth=2.2)
for k in [-3, -2, -1, 0, 1, 2, 3]:
    yk = (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * k**2)
    ls = '-' if k == 0 else '--'
    lw = 1.2 if k == 0 else 0.9
    ax.plot([k, k], [0, yk], color='white' if abs(k) <= 1 else '#4A5568',
            linestyle=ls, linewidth=lw, alpha=0.85)

# 5. 设置坐标轴：只保留 x 轴并置于 y=0 处
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_visible(False)
ax.spines['bottom'].set_position(('data', 0))
ax.spines['bottom'].set_color('#2D3748')
ax.spines['bottom'].set_linewidth(1.2)
ax.yaxis.set_visible(False)

ticks = [-3, -2, -1, 0, 1, 2, 3]
labels = [r'$\mu-3\sigma$', r'$\mu-2\sigma$', r'$\mu-\sigma$', r'$\mu$',
          r'$\mu+\sigma$', r'$\mu+2\sigma$', r'$\mu+3\sigma$']
ax.set_xticks(ticks)
ax.set_xticklabels(labels, fontsize=13, color='#1A202C')
ax.tick_params(axis='x', length=5, pad=6)

# 6. 在下方绘制三层双向箭头及百分比标注（统一保留一位小数）
levels = [
    (1, -0.095, '68.3%', '#2B6CB0'),
    (2, -0.155, '95.4%', '#3182CE'),
    (3, -0.215, '99.7%', '#4A5568'),
]

for k, y_pos, text, color in levels:
    # 双向箭头
    ax.annotate('', xy=(k, y_pos), xytext=(-k, y_pos),
                arrowprops=dict(arrowstyle='<->', color=color, lw=1.6))
    # 两侧短竖线（界定区间）
    ax.plot([-k, -k], [y_pos - 0.012, y_pos + 0.012], color=color, lw=1.4)
    ax.plot([k, k], [y_pos - 0.012, y_pos + 0.012], color=color, lw=1.4)
    # 居中百分比文字（带白色底框打断箭头线）
    ax.text(0, y_pos, text, ha='center', va='center',
            fontsize=13, fontweight='bold', color=color,
            bbox=dict(facecolor='white', edgecolor='none', pad=3.5))

# 7. 调整视野范围并保存高清图
ax.set_xlim(-3.8, 3.8)
ax.set_ylim(-0.26, 0.44)

plt.tight_layout()
plt.savefig('3sigma_rule.png', dpi=300, transparent=True, bbox_inches='tight')
plt.show()