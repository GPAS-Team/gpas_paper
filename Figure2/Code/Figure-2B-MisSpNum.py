import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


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
ax = plt.gca()

top, bottom, left, right = .95, .2, .2, .95
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


ToolList = ["centrifuger", "kraken2", "ganon2", "gpas"]
ColorList = ['#FBB255', '#43B284', '#0D7BA2', '#DD5129']
ToolColorDict = dict(zip(ToolList, ColorList))

MisClassificationDF = pd.read_csv("../Data/Figure-2B-MisSpNum.csv", index_col=0)


depth_list = MisClassificationDF.columns

x = np.arange(len(depth_list))


for Tool in ToolList:
    value_array = MisClassificationDF.loc[Tool, :]
    color = ToolColorDict[Tool]

    if Tool == "gpas":
        linestyle = '-'
    else:
        linestyle = '--'

    ax.plot(x, value_array, linewidth=1, color=color, marker='o', markersize=2, markerfacecolor=color, linestyle=linestyle)


ax.set_xticks(x)
ax.set_xticklabels(depth_list)
ax.set_xlim(-.2, 3.2)
ax.set_ylim(-500, 18500)


ax.set_yticks([0, 6000, 12000, 18000], [0, 6, 12, 18])
ax.set_axisbelow(True)


plt.grid(axis='y', linestyle='--', lw=0.25, zorder=-100, dashes=(4, 4))


plt.savefig(f'../Plot/Figure-2B-MisSpNum.jpg', dpi=800)
