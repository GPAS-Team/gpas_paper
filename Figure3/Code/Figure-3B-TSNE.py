import pandas as pd
import matplotlib.pyplot as plt


plt.rcParams["font.family"] = 'Arial'
plt.rcParams["font.size"] = 8
plt.rcParams["xtick.major.size"] = 1.5
plt.rcParams['xtick.major.pad'] = 1.5
plt.rcParams['xtick.major.width'] = .5
plt.rcParams["ytick.major.size"] = 1.5
plt.rcParams['ytick.major.pad'] = 1.5
plt.rcParams['ytick.major.width'] = .5


VirusList = ['Human orthopneumovirus', 'Murine leukemia-related retroviruses', 'Murine leukemia virus', 'Human mastadenovirus B', 'TTV-like mini virus', 'Primate bocaparvovirus 2', 'Severe acute respiratory syndrome-related coronavirus', 'Primate bocaparvovirus 1', 'Human mastadenovirus C', 'Human gammaherpesvirus 4']
VirusColorDict = dict(zip(VirusList, plt.cm.tab10.colors))
tSNECoord = pd.read_csv("../Data/Figure-3B-TSNE.csv", index_col=0)


fig, ax = plt.subplots(figsize=(7 / 2.54, 7 / 2.54))

ax.scatter(tSNECoord['tSNE1'], tSNECoord['tSNE2'], s=3, alpha=0.8, color=[VirusColorDict[v] for v in tSNECoord['Virus']], edgecolors="none")


plt.xticks([])
plt.yticks([])

plt.tight_layout()
ax.set_box_aspect(1)

plt.savefig("../Plot/Figure-3B-TSNE.jpg", dpi=2000)
