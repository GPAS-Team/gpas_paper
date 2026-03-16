import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


plt.rcParams["font.family"] = 'Arial'
plt.rcParams["font.size"] = 8

plt.rcParams["xtick.major.size"] = 2.5
plt.rcParams["xtick.major.width"] = .75
plt.rcParams["xtick.major.pad"] = 1.5

plt.rcParams["ytick.major.size"] = 2.5
plt.rcParams["ytick.major.width"] = .75
plt.rcParams["ytick.major.pad"] = 1.5

plt.rcParams["lines.linewidth"] = .75
plt.rcParams["axes.linewidth"] = .75



plt.figure(figsize=(4.28 / 2.54, 4 / 2.54))
ax = plt.gca()

top, bottom, left, right = .99, .1, .05, .88
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


df = pd.read_csv("../Data/Figure-2F-MisClassificationOfTop5Family.csv", index_col=0)


df["GPAS_correct"] = df["assembly_num"] - df["assembly_with_misReport_num_GPAS"]
df["Kraken2_correct"] = df["assembly_num"] - df["assembly_with_misReport_num_kraken2"]
df = df.iloc[:5, :]
df = df.loc[::-1, :]


y = np.arange(len(df)) * 2
bar_height = 0.6
gap = 0.2

y_our = y - gap/2 - bar_height / 2
y_kraken = y + gap/2 + bar_height / 2


# ========= assembly_num bar =========
base_color = (.9, ) * 3
edge_width = 0.25

# OurTool background
ax.barh(
    y_our,
    df["assembly_num"],
    height=bar_height,
    color=base_color,
    zorder=0
)

# OurTool background edge
ax.barh(
    y_our,
    df["assembly_num"],
    height=bar_height,
    fill=False,
    edgecolor="black",
    linewidth=edge_width,
    linestyle="-",
    zorder=2
)

# Kraken2 background
ax.barh(
    y_kraken,
    df["assembly_num"],
    height=bar_height,
    color=base_color,
    zorder=0
)

# Kraken2 background edge
ax.barh(
    y_kraken,
    df["assembly_num"],
    height=bar_height,
    fill=False,
    edgecolor="black",
    linewidth=edge_width,
    linestyle="-",
    zorder=2
)

# ========= correct bar =========

color_correct_gpas = "#DD5129"
color_correct_kraken2 = "#0D7BA2"


# OurTool correct
ax.barh(
    y_our,
    df["GPAS_correct"],
    height=bar_height,
    color=color_correct_gpas,
    lw=0,
    zorder=1
)

# Kraken2 correct
ax.barh(
    y_kraken,
    df["Kraken2_correct"],
    height=bar_height,
    color=color_correct_kraken2,
    lw=0,
    zorder=1
)

# ========= axes =========

ax.xaxis.set_major_locator(plt.MultipleLocator(3500))
ax.set_yticks([])

ax.set_xlim(-10, 7000)

# ========= spine  =========

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_visible(True)

# ========= tick =========

ax.tick_params(axis='y', length=0)

plt.savefig("../Plot/Figure-2F-Top5Families.jpg", dpi=800)
