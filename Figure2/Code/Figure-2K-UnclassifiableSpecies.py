import matplotlib.pyplot as plt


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


golden_ratio = 0.618

top, bottom, left, right = 0.95, 0.2, 0.2, 0.95
axes_w, axes_h = right - left, top - bottom

fig_height = 4.5 / 2.54
fig_width = fig_height * (axes_h / axes_w) / golden_ratio
plt.figure(figsize=(fig_width, fig_height))
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)


ValList10X = [368, 387, 366, 49]
ValList1X = [404, 462, 385, 125]

ToolList = ["centrifuger", "kraken2", "ganon", "gpas"]
ColorList = ['#FBB255', '#43B284', '#0D7BA2', '#DD5129']

XList10X = [1, 2, 3, 4]
XList1X = [7, 8, 9, 10]

plt.bar(XList10X+XList1X, ValList10X+ValList1X, width=0.5, color=ColorList, lw=0.75, edgecolor='black', zorder=100)
plt.xlim(0, 11)
plt.xticks([2.5, 8.5], ['10×', '1×'])

ax = plt.gca()
ax.yaxis.set_major_locator(plt.MultipleLocator(100))

plt.ylim(0, 500)

plt.grid(axis='y', linestyle='--', lw=0.25, zorder=-100, dashes=(4, 4))

plt.savefig('../Plot/Figure-2J-UnclassifiableSpecies.jpg', format='jpg', dpi=500)

