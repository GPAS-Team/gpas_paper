import pandas as pd
import matplotlib.pyplot as plt


plt.rcParams["font.family"] = 'Arial'
plt.rcParams["font.size"] = 6

plt.rcParams["xtick.major.size"] = 1.5
plt.rcParams["xtick.major.width"] = .5
plt.rcParams["xtick.major.pad"] = 1.5

plt.rcParams["ytick.major.size"] = 1.5
plt.rcParams["ytick.major.width"] = .5
plt.rcParams["ytick.major.pad"] = 1.5

plt.rcParams["lines.linewidth"] = .5
plt.rcParams["axes.linewidth"] = .5


SampleDepth = pd.read_csv(f'../Data/Figure-3D-Coverage.csv')
print(SampleDepth)


for Sample in SampleDepth.columns:
    fig, ax = plt.subplots(figsize=(7.96 / 2.54, 1 / 2.54))

    plt.plot(SampleDepth.index, SampleDepth.loc[:, Sample], color='black', lw=.2)
    plt.fill_between(SampleDepth.index, SampleDepth.loc[:, Sample], color='tomato', alpha=0.4, linewidth=0, edgecolor=None)

    plt.xlim(0, 30000)
    y_min, y_max = plt.ylim()
    plt.ylim(0, y_max*1.1)
    plt.xticks([])

    ax.yaxis.set_label_position("right")
    ax.yaxis.tick_right()

    top, bottom, left, right = (.85, .15, 0.005, .9)
    plt.subplots_adjust(top=top, bottom=bottom, left=left, right=right, hspace=0, wspace=0)
    plt.savefig(f'../Plot/Figure-3D-ConfAnalysis/Panel-1-{Sample}.jpg', dpi=1000, format='jpg')
    plt.close()
