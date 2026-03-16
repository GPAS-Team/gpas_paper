import matplotlib.pyplot as plt

from brokenaxes import brokenaxes

import seaborn as sns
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

top, bottom, left, right = .95, .2, .2, .95
axes_w, axes_h = right - left, top - bottom
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


Kraken2DF = pd.read_csv("../Data/Figure-2E-FPSpNum-Kraken2.tsv", index_col=0, sep='\t').iloc[:, 0]
GPASDF = pd.read_csv("../Data/Figure-2E-FPSpNum-GPAS.tsv", index_col=0, sep='\t').iloc[:, 0]


KrakenValList = list(Kraken2DF) + [0, ] * (40000 - len(Kraken2DF))
GPASValList = list(GPASDF) + [0, ] * (40000 - len(GPASDF))


ax = brokenaxes(ylims=((-3, 100), (150, 300)), hspace=.2, wspace=.1, despine=False, height_ratios=[1, 5])


sns.boxplot(data=[KrakenValList, GPASValList], width=.3,
            showfliers=False, palette=['#0C7BA3', '#DC5127'], showcaps=False, linewidth=.75, saturation=1,
            ax=ax.axs[0], showmeans=True, linecolor='black',)
sns.boxplot(data=[KrakenValList, GPASValList], width=.3,
            showfliers=False, palette=['#0C7BA3', '#DC5127'], showcaps=False, linewidth=.75, saturation=1,
            ax=ax.axs[1], showmeans=True, linecolor='black',
            meanprops=dict(marker="D", markerfacecolor='white', markeredgecolor="black", markeredgewidth=.2, markersize=3))


ax.axs[0].set_xlim(-.5, 1.5)
ax.axs[1].set_xlim(-.5, 1.5)

ax.axs[0].set_xticks([0, 1], ['Kraken2', 'GPAS'])
ax.axs[1].set_xticks([0, 1], ['Kraken2', 'GPAS'])
ax.axs[1].set_yticks([0, 50, 100], [0, 50, 100])

plt.savefig('../Plot/Figure-2E-FPSpNum.jpg', dpi=800)
