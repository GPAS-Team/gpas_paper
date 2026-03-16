import seaborn as sns
import pandas as pd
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


fig, ax = plt.subplots(figsize=(3 / 2.54, 3 / 2.54))


ValDF = pd.read_csv("../Data/Figure-5B-CaseControlComparison.csv", index_col=0)
TargetCount, TargetDiv = 201, 0.97496

cmap = sns.color_palette("mako_r", as_cmap=True)
cmap.set_bad(color="white")
sns.kdeplot(data=ValDF, x="SpeciesCount", y="AlphaDiv", cmap=cmap, fill=True, thresh=0.12, levels=200)

plt.xlim(-10, 230)
plt.ylim(0.78, 1.02)

plt.scatter(TargetCount, TargetDiv, s=8, marker='D', linewidths=0.08, edgecolors="black", color=(1, 0, 0))

top, bottom, left, right = (0.95, 0.15, 0.15, 0.95)
plt.subplots_adjust(top=top, bottom=bottom, left=left, right=right, hspace=0, wspace=0)

plt.gca().yaxis.set_major_locator(plt.MultipleLocator(0.1))
plt.xlabel('')

plt.savefig(r'../Plot/Figure-5B-Distribution.jpg', format='jpg', dpi=2000)
