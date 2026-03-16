import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from brokenaxes import brokenaxes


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


plt.figure(figsize=(4.5 / 2.54, 4.5 / 2.54))

top, bottom, left, right = .95, .2, .2, .95
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)

bax = brokenaxes(ylims=((-.15, 0.9), (0.9, 1.005)), hspace=.2, wspace=.1, despine=False, height_ratios=[10, 3])

ToolList = ["centrifuger", "kraken2", "ganon2", "gpas", "sylph"]
ColorList = ['#FBB255', '#43B284', '#0D7BA2', '#DD5129', 'deepskyblue']
ToolColorDict = dict(zip(ToolList, ColorList))

MisClassificationDF = pd.read_csv("../Data/Figure-2I-Sensitivity.csv", index_col=0)

CoverageDepth = MisClassificationDF.columns

x = np.arange(len(CoverageDepth))
for Tool in ToolList:
    value_array = MisClassificationDF.loc[Tool, :]
    color = ToolColorDict[Tool]

    if Tool == "gpas":
        linestyle = '-'
    else:
        linestyle = '--'

    if Tool == "sylph":
        ax = bax.axs[1]
    else:
        ax = bax.axs[0]

    ax.plot(x, value_array, linewidth=1, color=color, marker='o', markersize=2, markerfacecolor=color,
            linestyle=linestyle, zorder=2)

bax.axs[0].set_yticks([0.9, 1.0], [0.9, 1.0])
bax.axs[1].set_yticks([0, 0.5, 0.9], [0, 0.5, 0.9])

bax.axs[1].set_xticks(x, CoverageDepth)

plt.savefig(f'../Plot/Figure-2I-Sensitivity.jpg', dpi=800)
