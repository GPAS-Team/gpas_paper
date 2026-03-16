from math import ceil
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import pandas as pd
from scipy.cluster.hierarchy import linkage, leaves_list
from scipy.spatial.distance import pdist
import matplotlib.colors as mcolors


def ax_reset():
    plt.rcParams["font.family"] = 'Arial'
    plt.rcParams["font.size"] = 8

    plt.rcParams["xtick.major.size"] = 2.5
    plt.rcParams["xtick.major.width"] = .75
    plt.rcParams["xtick.major.pad"] = 1.5

    plt.rcParams["ytick.major.size"] = 2.5
    plt.rcParams["ytick.major.width"] = .75
    plt.rcParams["ytick.major.pad"] = 1.5

    plt.rcParams["lines.linewidth"] = .75
    plt.rcParams["axes.linewidth"] = .5

    top, bottom, left, right = .99, .01, .01, .99

    plt.figure(figsize=(2 / 2.54, 2 / 2.54))
    ax = plt.gca()

    plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)
    return ax


ToolList = ["centrifuger", "kraken2", "ganon2", "gpas"]
ColorList = ['#FBB255', '#43B284', '#0D7BA2', '#DD5129']
ToolColorDict = dict(zip(ToolList, ColorList))

FamilyMetaDF = pd.read_csv("../Data/Figure-2F-MisClassificationOfTop5Family.csv", index_col=0)
TargetFamilies = ["family_" + str(i) for i in FamilyMetaDF.iloc[:200, :].index]

Temp = []
ToolMtxDict = dict()
for Tool in ToolList:
    MisClassificationDF = pd.read_csv(f"../Data/Figure-2C-InterFamilyMisClassification/{Tool}.csv", index_col=0)
    MisClassificationDF = MisClassificationDF.loc[TargetFamilies, TargetFamilies]

    ToolMtxDict[Tool] = MisClassificationDF

    Temp.append(np.log10(max(MisClassificationDF.max())))

order = leaves_list(linkage(pdist(ToolMtxDict['gpas']), method="average"))

MaxValue = ceil(max(Temp))

cmap = mcolors.LinearSegmentedColormap.from_list("custom_cmap", ["#ffe6b7", "#df7700"])

for Tool in ToolList:
    ax = ax_reset()

    TargetDF = ToolMtxDict[Tool]
    log_data = np.log(TargetDF)

    sns.heatmap(log_data, mask=TargetDF==0, ax=ax, cmap=cmap, vmin=0, vmax=MaxValue, cbar=False)

    ax.set_facecolor("#4475B4")

    for spine in ax.spines.values():
        spine.set_visible(True)

    plt.xticks([])
    plt.yticks([])

    plt.savefig(f'../Plot/Figure-2C-InterFamilyMisClassification/{Tool}.jpg', dpi=1000)
    plt.close()

