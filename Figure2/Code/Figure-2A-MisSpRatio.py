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


RawMisSpeDF = pd.read_csv(f"../Data/Figure-2A-MisSpRatio.csv", index_col=0)


plt.figure(figsize=(4.5 / 2.54, 4.5 / 2.54))
ax = plt.gca()

top, bottom, left, right = .95, .2, .2, .95
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


MisSpeDF = RawMisSpeDF.copy()
MisSpeDF = MisSpeDF.iloc[:, 1:]
MisSpeDF.columns = [i.split("_")[0] for i in MisSpeDF.columns]

ToolList = ["centrifuger", "kraken2", "ganon", "gpas"]
MisSpeDF = MisSpeDF.loc[:, ToolList]


CounterDF = pd.DataFrame({
    '=0': (MisSpeDF == 0).mean(),
    '[1,5]': ((MisSpeDF >= 1) & (MisSpeDF <= 5)).mean(),
    '[6,10]': ((MisSpeDF >= 6) & (MisSpeDF <= 10)).mean(),
    '>10': (MisSpeDF > 10).mean()
})

bottom = np.zeros(4)
for val_range, color in zip(CounterDF.columns, ['#DD5129', '#0D7BA2', '#43B284', '#FBB255']):
    val_list = CounterDF[val_range]
    p = ax.bar(ToolList, val_list, .8, label=False, bottom=bottom, lw=0.2, edgecolor='white', color=color)
    bottom += val_list

plt.xticks(rotation=45, ha='right', fontsize=5.5)

ax.set_box_aspect(1)
plt.xlim(-.8, 3.8)

ax.yaxis.set_major_locator(plt.MultipleLocator(0.2))

plt.savefig(f"../Plot/Figure-2A-MisSpRatio.jpg", dpi=800)
plt.close()
