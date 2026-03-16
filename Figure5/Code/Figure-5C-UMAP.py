import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams['font.family'] = ['Arial']
plt.rcParams["savefig.dpi"] = 300

plt.rcParams['axes.linewidth'] = .5

plt.rcParams['xtick.major.width'] = 0.4
plt.rcParams['xtick.color'] = 'black'
plt.rcParams['xtick.major.size'] = 2
plt.rcParams['xtick.major.pad'] = 1

plt.rcParams['ytick.major.width'] = 0
plt.rcParams['ytick.major.size'] = 0
plt.rcParams['ytick.color'] = 'black'
plt.rcParams['ytick.major.pad'] = 3


SampleTypeColorDict = {
    'Air': 'black',
    'Snow': 'mediumblue',
    'Ground water': 'lime',
    'Seawater': 'forestgreen',
    'Waste water': 'purple',
    'Soil': 'darkgoldenrod',
    'Permafrost': 'orange',
    'Sediment': 'lightgray',

    'Fecal': 'fuchsia',
    'Skin': 'dimgray',
    'Oral': 'tomato',
    'Nasopharyngeal': 'cyan',
    'Pharynx': 'deepskyblue',
}

UMAPCoord = pd.read_csv("../Data/Figure-5C-UMAP.csv", index_col=0)


fig, ax = plt.subplots(figsize=(15 / 2.54, 15 / 2.54))

ax.scatter(UMAPCoord["UMAP1"][:-1], UMAPCoord["UMAP2"][:-1],
           c=[SampleTypeColorDict[st] for st in UMAPCoord["SampleType"][:-1]], linewidths=0.2, s=10, alpha=0.5)
ax.scatter(UMAPCoord.loc["SwabSample", "UMAP1"], UMAPCoord.loc["SwabSample", "UMAP2"], c="red", s=150, marker='D', zorder=10)
plt.xticks([], [])
plt.yticks([], [])

ax.set_xlabel('UMAP 1', fontsize=12)
ax.set_ylabel('UMAP 2', fontsize=12)

plt.tight_layout(pad=1.02, rect=(0, 0, 1, 1))
plt.savefig("../Plot/Figure-5C-UMAP.jpg", format='jpg', dpi=800)


