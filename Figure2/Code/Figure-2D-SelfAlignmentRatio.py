import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from matplotlib.patches import Rectangle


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
axes_w, axes_h = right - left, top - bottom
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


SelfAlignRatioDF = pd.read_csv("../Data/Figure-2D-SelfAlignmentRatio-OtherTools.csv", index_col=0)
SelfAlignRatioDFGPAS = pd.read_csv("../Data/Figure-2D-SelfAlignmentRatio-GPAS.csv", index_col=0)
TargetTaxoList = sorted(set(SelfAlignRatioDF.index).intersection(SelfAlignRatioDFGPAS.index))

SelfAlignRatioDF = SelfAlignRatioDF.loc[TargetTaxoList, :]
SelfAlignRatioDF.loc[TargetTaxoList, "gpas_selfAlign"] = SelfAlignRatioDFGPAS.loc[TargetTaxoList, "selfAlign"]


SelfAlignRatioDF = SelfAlignRatioDF.iloc[:, 1:]
SelfAlignRatioDF *= 0.01

ToolList = ["centrifuger", "kraken2", "ganon", "gpas"]

for Tool, Color in zip(ToolList, ['#FBB255', '#43B284', '#0D7BA2', '#DD5129']):
    if Tool == "gpas":
        linestyle = '-'
    else:
        linestyle = '--'

    ValuePool = SelfAlignRatioDF[Tool+'_selfAlign'].sort_values(ascending=False)
    plt.plot(range(SelfAlignRatioDF.shape[0]), ValuePool, color=Color, lw=1, linestyle=linestyle)

ax.yaxis.set_major_locator(plt.MultipleLocator(0.2))

plt.xlim(-1500, 31500)
plt.ylim(-0.05, 1.05)
plt.xticks([0, 10000, 20000, 30000], ['0', '1', '2', '3'])

plt.savefig(f"../Plot/Figure-2D-SelfAlignmentRatio.jpg", dpi=800)
