import numpy as np
import matplotlib.pyplot as plt

# 1. 全局字体与学术公式样式设置
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False
plt.rcParams['mathtext.fontset'] = 'stix'

# 2. 正态分布概率密度函数
def normal_pdf(x, mu, sigma):
    return (1.0 / (np.sqrt(2 * np.pi) * sigma)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2)

x = np.linspace(-5.5, 5.5, 1000)

# 统一学术配色（呼应 PPT 整体风格）
colors = ['#D84A27', '#1A365D', '#2A9D8F']  # 橙红、深学术蓝、青绿
c_guide = '#A0AEC0'

# 3. 创建上下双子图
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 6.8), dpi=150,
                               gridspec_kw={'hspace': 0.38})

# ================= 上图：固定 σ = 1，改变 μ =================
mus = [-2, 0, 2]
sigma_fixed = 1.0

for mu, color in zip(mus, colors):
    y = normal_pdf(x, mu, sigma_fixed)
    ax1.plot(x, y, color=color, linewidth=2.4, label=rf'$\mu = {mu}$', zorder=3)
    # 画一条细虚线标出对称中心
    ax1.vlines(mu, 0, normal_pdf(mu, mu, sigma_fixed),
               color=color, linestyle='--', linewidth=1.2, alpha=0.65, zorder=2)

ax1.set_title(r'固定 $\sigma = 1$，改变 $\mu$（左右平移）',
              fontsize=13.5, fontweight='bold', color='#1A202C', pad=10)
ax1.set_ylim(0, 0.52)
ax1.set_yticks([0.0, 0.2, 0.4])
ax1.legend(loc='upper center', ncol=3, frameon=False, fontsize=12, handlelength=1.8)

# ================= 下图：固定 μ = 0，改变 σ =================
sigmas = [0.5, 1.0, 2.0]
mu_fixed = 0.0

for sigma, color in zip(sigmas, colors):
    y = normal_pdf(x, mu_fixed, sigma)
    label_str = rf'$\sigma = {sigma:g}$'
    ax2.plot(x, y, color=color, linewidth=2.4, label=label_str, zorder=3)

ax2.set_title(r'固定 $\mu = 0$，改变 $\sigma$（高瘦 vs 矮胖）',
              fontsize=13.5, fontweight='bold', color='#1A202C', pad=10)
ax2.set_ylim(0, 0.92)
ax2.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8])
ax2.legend(loc='upper right', frameon=False, fontsize=12, handlelength=1.8)

# 轻量文字提示（放在左侧空白区，不遮挡曲线）
ax2.annotate(r'$\sigma$ 越小，越“瘦高”',
             xy=(-0.35, 0.72), xytext=(-4.8, 0.72),
             fontsize=11.5, fontweight='bold', color='#D84A27', va='center',
             arrowprops=dict(arrowstyle='->', color='#D84A27', lw=1.4))

ax2.set_xlabel(r'$x$', fontsize=13.5, color='#1A202C')

# ================= 统一极简坐标轴美化 =================
for ax in (ax1, ax2):
    ax.set_xlim(-5.5, 5.5)
    ax.set_xticks([-4, -2, 0, 2, 4])
    ax.set_ylabel(r'$f(x)$', fontsize=13.5, color='#1A202C')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color('#4A5568')
    ax.spines['bottom'].set_color('#4A5568')
    ax.tick_params(colors='#2D3748', labelsize=11.5)
    ax.grid(axis='y', linestyle=':', alpha=0.4, color=c_guide)

plt.savefig('normal_params.png', dpi=300, transparent=True, bbox_inches='tight')
plt.show()