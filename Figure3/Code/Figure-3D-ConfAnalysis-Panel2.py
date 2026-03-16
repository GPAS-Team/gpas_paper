import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


plt.rcParams["font.family"] = 'Arial'
plt.rcParams["font.size"] = 6
plt.rcParams["xtick.major.size"] = 2
plt.rcParams["xtick.major.width"] = .5
plt.rcParams["xtick.major.pad"] = .5
plt.rcParams["ytick.major.size"] = 2
plt.rcParams["ytick.major.width"] = .5
plt.rcParams["ytick.major.pad"] = .5

plt.rcParams['axes.linewidth'] = 0.5


RefSimilarityDF = pd.read_csv("../Data/Figure-3D-RefDistribution.csv")


TestSimilarityDict = {"TF": 0.31781376518218624, "TPHighCov": 0.037287573420506814, "TPLowCov": 0.9643530635623402}


for Case in ["TF", "TPHighCov", "TPLowCov"]:
    fig, ax = plt.subplots(figsize=(2.5 / 2.54, 1.7 / 2.54))

    RefSimilarity = RefSimilarityDF[Case]
    TestSimilarity = TestSimilarityDict[Case]

    sns.kdeplot(RefSimilarity, color="dodgerblue", fill=True, bw_adjust=2, linewidth=.3, ax=ax)

    x_min, x_max = plt.xlim()
    plt.plot([x_min, x_max], [0, 0], lw=.5, color="black")


    y_min, y_max = plt.ylim()
    y_range = y_max - y_min
    jitter_range = y_range / 2

    y_jitter = np.random.uniform(-jitter_range * 0.8, -jitter_range * 0.2, size=len(RefSimilarity))

    plt.fill_between([x_min, x_max], -jitter_range, 0, color=(.94, )*3, lw=0)

    plt.xlim(x_min, x_max)
    plt.ylim(-jitter_range, y_max)

    plt.scatter(RefSimilarity, y_jitter, color="dodgerblue", s=1, zorder=100, alpha=.3, clip_on=False, lw=0.05, edgecolors="black")
    plt.scatter(TestSimilarity, -jitter_range * 0.5, color="red", marker='D', s=6, zorder=100, alpha=.8, clip_on=False, linewidths=0.05, edgecolors="black")

    plt.ylabel('')

    top, bottom, left, right = (0.95, 0.24, 0.14, 0.99)
    plt.subplots_adjust(top=top, bottom=bottom, left=left, right=right, hspace=0, wspace=0)
    plt.savefig(f'../Plot/Figure-3D-ConfAnalysis/Panel-2-{Case}.jpg', format='jpg', dpi=1000)
