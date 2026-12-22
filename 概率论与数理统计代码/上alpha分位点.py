import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import chi2, t, f

plt.rcParams['mathtext.fontset'] = 'cm'  # 漂亮的数学公式字体
fig, axes = plt.subplots(1, 3, figsize=(13, 2.2), dpi=300)

line_color = '#2B6CB0'   # 与您 PPT 呼应的深蓝色
fill_color = '#E57373'   # 柔和砖红/珊瑚红

configs = [
    # (ax, x_range, y_vals, crit_x, label_text, is_symmetric)
    (axes[0], np.linspace(0, 18, 500), lambda x: chi2.pdf(x, df=5),
     chi2.isf(0.12, df=5), r'$\chi^2_\alpha(n)$', False),
    (axes[1], np.linspace(-4.2, 4.2, 500), lambda x: t.pdf(x, df=5),
     t.isf(0.12, df=5), r'$t_\alpha(n)$', True),
    (axes[2], np.linspace(0, 5.5, 500), lambda x: f.pdf(x, dfn=6, dfd=10),
     f.isf(0.12, dfn=6, dfd=10), r'$F_\alpha(n_1, n_2)$', False),
]

for ax, x, pdf, crit, xlabel, sym in configs:
    y = pdf(x)
    ax.plot(x, y, color=line_color, lw=2.2)
    
    # 填充右尾面积
    x_fill = x[x >= crit]
    ax.fill_between(x_fill, 0, pdf(x_fill), color=fill_color, alpha=0.85)
    ax.vlines(crit, 0, pdf(crit), color='black', lw=1.8)
    
    # 统一坐标轴样式（保证三张图地平线 100% 齐平）
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['bottom'].set_linewidth(1.3)
    ax.spines['left'].set_linewidth(1.3)
    if sym:
        ax.spines['left'].set_position(('data', 0))  # t分布纵轴放中间
        ax.spines['left'].set_linestyle('--')
        ax.spines['left'].set_alpha(0.4)
    ax.set_ylim(0, max(y) * 1.15)
    ax.set_xlim(x[0], x[-1])
    ax.set_xticks([crit])
    ax.set_xticklabels([xlabel], fontsize=15)
    ax.set_yticks([])
    
    # 统一风格的黑色细箭头指向右尾 α
    arrow_x = crit + (x[-1] - crit) * 0.28
    arrow_y = pdf(arrow_x) * 0.45
    ax.annotate(r'$\alpha$', xy=(arrow_x, arrow_y),
                xytext=(arrow_x + (x[-1]-x[0])*0.08, max(y)*0.38),
                fontsize=16, ha='center',
                arrowprops=dict(arrowstyle='->', color='#333333', lw=1.4))

plt.tight_layout(w_pad=2.5)
plt.savefig('three_quantiles.png', transparent=True, bbox_inches='tight')
plt.show()