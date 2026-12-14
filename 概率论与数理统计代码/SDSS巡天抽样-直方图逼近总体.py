"""
SDSS 巡天抽样演示：不同样本量下，样本直方图如何逼近总体分布
用于《概率论与数理统计》5.1节《总体与样本》课堂导入

数据来源：SDSS (Sloan Digital Sky Survey) DR18 公开星表
         https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch
选取天区：RA ∈ [120°, 130°], Dec ∈ [40°, 50°] 内的恒星（type=6）
物理量：g 波段星等 modelMag_g（越亮数值越小）

运行：python3 SDSS巡天抽样-直方图逼近总体.py
产出：SDSS巡天抽样_直方图逼近总体.png
"""

import io
import urllib.request
import urllib.parse
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

# ---- 中文字体（macOS 自带 Songti SC / PingFang SC，找不到则回退） ----
rcParams["font.sans-serif"] = ["Songti SC", "PingFang SC", "Heiti SC",
                               "Arial Unicode MS", "DejaVu Sans"]
rcParams["axes.unicode_minus"] = False

RNG = np.random.default_rng(20241214)
OUT_PNG = "SDSS巡天抽样_直方图逼近总体.png"


# ============================================================
# 1. 从 SDSS 拉取真实恒星 g 波段星等
# ============================================================
def fetch_sdss_stars(limit=12000):
    """通过 SDSS SkyServer SQL 接口拉取恒星 g 星等。"""
    sql = (
        f"SELECT TOP {limit} modelMag_g, modelMag_r "
        "FROM PhotoObj "
        "WHERE ra BETWEEN 120 AND 130 AND dec BETWEEN 40 AND 50 "
        "  AND type = 6 "                       # type=6 表示恒星
        "  AND modelMag_g BETWEEN 12 AND 22 "   # 剔除过亮/过暗及坏值
        "  AND modelMag_r BETWEEN 12 AND 22"
    )
    url = ("https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch?"
           + urllib.parse.urlencode({"cmd": sql, "format": "csv"}))
    print("正在从 SDSS 拉取恒星数据 ...")
    with urllib.request.urlopen(url, timeout=120) as r:
        raw = r.read().decode("utf-8", "ignore")
    # 解析 CSV：首行是注释 #Table1，第二行表头
    lines = [ln for ln in raw.strip().splitlines() if not ln.startswith("#")]
    header = lines[0].split(",")
    idx_g = header.index("modelMag_g")
    g = np.array([float(ln.split(",")[idx_g]) for ln in lines[1:]])
    return g


# ============================================================
# 2. 绘图：总体分布 + 三种样本量直方图
# ============================================================
def plot_convergence(population):
    N = len(population)
    sample_sizes = [20, 100, 1000]
    bins = np.linspace(population.min(), population.max(), 40)

    fig, axes = plt.subplots(2, 2, figsize=(11, 8),
                             gridspec_kw={"hspace": 0.35, "wspace": 0.28})

    # 总体分布
    ax = axes[0, 0]
    ax.hist(population, bins=bins, density=True, color="#4C72B0", alpha=0.85,
            edgecolor="white", linewidth=0.4)
    ax.set_title(f"总体分布（SDSS 天区全部 N={N} 颗恒星的 g 星等）", fontsize=12)
    ax.set_xlabel("g 波段星等 / mag")
    ax.set_ylabel("概率密度")
    ax.text(0.02, 0.95, "总体 X", transform=ax.transAxes,
            fontsize=13, fontweight="bold", va="top")

    # 三个样本量
    colors = ["#DD8452", "#55A868", "#C44E52"]
    for ax, n, color in zip(axes.flat[1:], sample_sizes, colors):
        sample = RNG.choice(population, size=n, replace=False)
        ax.hist(sample, bins=bins, density=True, color=color, alpha=0.85,
                edgecolor="white", linewidth=0.4)
        # 叠加总体轮廓作参照
        ax.hist(population, bins=bins, density=True, histtype="step",
                color="gray", linewidth=1.5, alpha=0.7)
        title = f"样本容量 n = {n}"
        ax.set_title(title, fontsize=12)
        ax.set_xlabel("g 波段星等 / mag")
        ax.set_ylabel("概率密度")
        ax.text(0.02, 0.95, f"$X_1,\\dots,X_{{{n}}}$",
                transform=ax.transAxes, fontsize=13,
                fontweight="bold", va="top")

    fig.suptitle("由有限样本推断总体分布：样本量越大，直方图越逼近总体"
                 "\n（数据：SDSS DR18，RA∈[120°,130°], Dec∈[40°,50°] 恒星）",
                 fontsize=13, y=1.00)
    fig.savefig(OUT_PNG, dpi=300, bbox_inches="tight")
    print(f"已保存：{OUT_PNG}")


# ============================================================
# 主流程
# ============================================================
if __name__ == "__main__":
    try:
        pop = fetch_sdss_stars(limit=12000)
        print(f"成功获取 {len(pop)} 颗恒星的 g 星等；"
              f"范围 [{pop.min():.2f}, {pop.max():.2f}] mag，"
              f"均值 {pop.mean():.2f}，标准差 {pop.std():.2f}")
        plot_convergence(pop)
    except Exception as e:
        print(f"拉取 SDSS 数据失败：{e}")
        print("提示：若网络不可用，可改用模拟数据——把总体替换为 "
              "np.random.default_rng(0).normal(17, 2, 12000) 后运行。")
