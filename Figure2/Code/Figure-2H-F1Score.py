import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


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
ax = plt.gca()

top, bottom, left, right = .95, .2, .2, .95
axes_w, axes_h = right - left, top - bottom
plt.subplots_adjust(left=left, right=right, bottom=bottom, top=top)

F1ScoreDF = pd.read_csv("../Data/Figure-2H-F1Score.csv")


ToolList = ["contrifuger", "braken2", "ganon2", 'sylph', "gpas"]
ColorList = ['#FBB255', '#43B284', '#0D7BA2', 'deepskyblue', '#DD5129']

sns.boxplot(data=F1ScoreDF, x='software', y='F1_score', linewidth=0.5, fliersize=False, showcaps=False,
            palette=ColorList, legend=False, width=0.6, saturation=1, ax=ax, zorder=99, order=ToolList)

sns.stripplot(F1ScoreDF, x='software', y='F1_score', palette=ColorList, s=2, linewidth=.1, edgecolor='black',
              jitter=.3, alpha=0.5, ax=ax, zorder=100, order=ToolList)

plt.grid(axis='y', linestyle='--', lw=0.25, zorder=-100, dashes=(4, 4))

plt.ylim(0.2, 1)
plt.xticks(rotation=45, ha='right', fontsize=5.5)

plt.xlabel("")
plt.ylabel("")

plt.savefig(f"../Plot/Figure-2H-F1Score.jpg", dpi=800)
