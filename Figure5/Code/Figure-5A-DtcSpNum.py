import matplotlib.pyplot as plt


plt.rcParams['font.family'] = 'Arial'
plt.rcParams["font.size"] = 7
plt.rcParams["xtick.major.size"] = 1.5
plt.rcParams['xtick.major.pad'] = 1.5
plt.rcParams['xtick.major.width'] = .5
plt.rcParams["ytick.major.size"] = 1.5
plt.rcParams['ytick.major.pad'] = 1.5
plt.rcParams['ytick.major.width'] = .5


fig, ax = plt.subplots(figsize=(3.5 / 2.54, 3.5 / 2.54))

ax.bar(['Kraken2', 'GPAS'], [2345, 201], color=['lightgray', 'deepskyblue'], width=0.4, edgecolor='black', linewidth=.5)

ax.set_xlim(-.5, 1.5)
ax.set_ylim(0, 3000)

ax.grid(axis='y', linestyle='--', alpha=0.4, linewidth=0.5)
ax.set_axisbelow(True)

for spine in ax.spines.values():
    spine.set_linewidth(0.5)

ax.yaxis.set_major_locator(plt.MultipleLocator(1000))

top, bottom, left, right = 0.95, 0.2, 0.2, 0.95
plt.subplots_adjust(top=top, bottom=bottom, left=left, right=right, hspace=0, wspace=0)

plt.savefig('../Plot/Figure-5A-DtcSpNum.jpg', dpi=1000)
