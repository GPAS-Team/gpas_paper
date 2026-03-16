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


top, bottom, left, right = .95, .2, .2, .95
axes_w, axes_h = right - left, top - bottom


plt.figure(figsize=(4.5 / 2.54, 4.5 / 2.54))
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


DF = pd.read_csv("../Data/Figure-2G-Enterobacteriaceae.csv")
FittedSP = DF[DF['misSpecies_num_n5_GPAS'] == 0].index
UnfittedSP = DF[DF['misSpecies_num_n5_GPAS'] != 0].index

ValKraken2Fitted = DF.loc[FittedSP, 'misSpecies_num_n5_Kraken2']
ValKraken2Unfitted = DF.loc[UnfittedSP, 'misSpecies_num_n5_Kraken2']
ValGPASFitted = DF.loc[FittedSP, 'misSpecies_num_n5_GPAS']
ValGPASUnfitted = DF.loc[UnfittedSP, 'misSpecies_num_n5_GPAS']


jitter_width = 0.6

x_kraken2_fitted = np.random.uniform(1-jitter_width*0.5, 1+jitter_width*0.5, size=len(FittedSP))
x_gpas_fitted = np.random.uniform(2-jitter_width*0.5, 2+jitter_width*0.5, size=len(FittedSP))

x_kraken2_unfitted = np.random.uniform(3-jitter_width*0.5, 3+jitter_width*0.5, size=len(UnfittedSP))
x_gpas_unfitted = np.random.uniform(4-jitter_width*0.5, 4+jitter_width*0.5, size=len(UnfittedSP))

alpha = 1
edge_width = 0
s = 0.6
plt.scatter(x_kraken2_fitted, ValKraken2Fitted, color='#DC5127', alpha=alpha, edgecolors='black', linewidths=edge_width, s=s, zorder=0)
plt.scatter(x_gpas_fitted, ValGPASFitted, color='#DC5127', alpha=alpha, edgecolors='black', linewidths=0, s=s, zorder=0)

plt.scatter(x_kraken2_unfitted, ValKraken2Unfitted, color='gray', alpha=alpha, edgecolors='black', linewidths=edge_width, s=s, zorder=0)
plt.scatter(x_gpas_unfitted, ValGPASUnfitted, color='gray', alpha=alpha, edgecolors='black', linewidths=0, s=s, zorder=0)

BoxColor = 'white'
BoxWidth = 1.5
MeanMarkerColor = BoxColor

plt.boxplot([ValKraken2Fitted, ValGPASFitted, ValKraken2Unfitted, ValGPASUnfitted], showfliers=False, showmeans=True, showcaps=False,
            widths=.2,
            boxprops=dict(color=BoxColor, linewidth=BoxWidth),
            whiskerprops=dict(color=BoxColor, linewidth=BoxWidth),
            medianprops=dict(color=BoxColor, linewidth=BoxWidth),
            meanprops=dict(marker="D", markerfacecolor=MeanMarkerColor, markeredgecolor="black", markeredgewidth=.2, markersize=3),
            zorder=2)

BoxColor = "black"
BoxWidth = 1.8
MeanMarkerColor = BoxColor

plt.boxplot([ValKraken2Fitted, ValGPASFitted, ValKraken2Unfitted, ValGPASUnfitted], showfliers=False, showmeans=False, showcaps=False,
            widths=.2,
            boxprops=dict(color=BoxColor, linewidth=BoxWidth),
            whiskerprops=dict(color=BoxColor, linewidth=BoxWidth),
            medianprops=dict(color=BoxColor, linewidth=BoxWidth),
            zorder=1)


plt.xticks([1, 2, 3, 4], ['', ] * 4)
plt.ylim(-10, 210)

plt.savefig(f'../Plot/Figure-2G-Enterobacteriaceae.jpg', dpi=800)

