import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import patches


plt.rcParams["font.family"] = 'Arial'
plt.rcParams["font.size"] = 8
plt.rcParams["xtick.major.size"] = 1.5
plt.rcParams['xtick.major.pad'] = 1.5
plt.rcParams['xtick.major.width'] = .5
plt.rcParams["ytick.major.size"] = 1.5
plt.rcParams['ytick.major.pad'] = 1.5
plt.rcParams['ytick.major.width'] = .5


ConsensusMap = pd.read_csv('../Data/Figure-3A-ConsensusMap.csv', header=0, index_col=0)
NormalizedDepth = np.load('../Data/Figure-3A-NormalizedDepth.npy')
GenomeLength = ConsensusMap.shape[0]

fig = plt.figure(figsize=(10 / 2.54, 5 / 2.54))
gs = fig.add_gridspec(nrows=3, ncols=1, height_ratios=[3, 2, 7], hspace=0.005)

ax_feature_map = fig.add_subplot(gs[0, 0])
ax_genome = fig.add_subplot(gs[1, 0])
ax_coverage = fig.add_subplot(gs[2, 0])

SpineLineWidth = .4

########################################################################################################################
# ax_feature_map

ax_feature_map.plot(ConsensusMap.index, ConsensusMap['NormDepth'], color='darkblue', lw=.6)
ax_feature_map.fill_between(ConsensusMap.index, ConsensusMap['NormDepth'], color='#9FDAE5')

ax_feature_map.set_xlim(0, 30000)

for spine in ax_feature_map.spines.values():
    spine.set_visible(True)
    spine.set_linewidth(SpineLineWidth)

ax_feature_map.set_xticks([])
ax_feature_map.set_yticks([])
ax_feature_map.set_ylim(0, ax_feature_map.get_ylim()[1])

########################################################################################################################
# ax_genome

ax_genome.plot([0, GenomeLength], [0, 0], lw=0.4, color='black')

SARS_COV2_GENES = [
    ("ORF1a",  266,  13468),
    ("ORF1b",  13468,  21555),
    ("S",     21563, 25384),
    ("3a", 25393, 26220),
    ("E",     26245, 26472),
    ("M",     26523, 27191),
    ("6",  27202, 27387),
    ("7a", 27394, 27759),
    ("7b", 27756, 27887),
    ("8",  27894, 28259),
    ("N",     28274, 29533),
    ("10", 29558, 29674),
]

base_colors = ["#D3D3D3", "#FFF2E1"] * 6

height = 0.4
y = 0

for i, (g_name, g_start, g_end) in enumerate(SARS_COV2_GENES):
    color = base_colors[i % len(base_colors)]
    left = g_start
    width = (g_end - g_start + 1)
    rect = patches.Rectangle((left, y - height / 2), width, height,
                             linewidth=.2, edgecolor='black',
                             facecolor=color, zorder=5)
    ax_genome.add_patch(rect)

    x_center = left + width / 2.0

    if g_name == '7a':
        x_offset = 50
    elif g_name == 'M':
        x_offset = -30
    elif g_name == '7b':
        x_offset = 300
        ax_genome.plot([x_center, x_center + x_offset/1.5], [y + height / 2, y + height / 2 + 0.06], lw=0.3, color='black')
    elif g_name == '8':
        x_offset = 500
        ax_genome.plot([x_center, x_center + x_offset/1.5], [y - height / 2 - 0.01, y - height / 2 - 0.1 + 0.02], lw=0.3, color='black')
    else:
        x_offset = 0

    if g_name in ['3a', 'M', '7a', '8', '10']:
        ax_genome.text(x_center + x_offset, y - height / 2 - 0.1, g_name, ha='center', va='top', fontsize=5)
    else:
        ax_genome.text(x_center + x_offset, y + height / 2, g_name, ha='center', va='bottom', fontsize=5)

ax_genome.text(0-10, 0.2, "3' UTR", ha='right', va='center', fontsize=5)
ax_genome.text(GenomeLength+10, 0.2, "5' UTR", ha='left', va='center', fontsize=5)

for spine in ax_genome.spines.values():
    spine.set_visible(False)

ax_genome.set_xticks([])
ax_genome.set_yticks([])
ax_genome.set_xlim(0, 30000)
ax_genome.set_ylim(-0.8, .8)

########################################################################################################################
# ax_coverage

cmap = plt.cm.Blues.copy()
cmap.set_under('white')

sns.heatmap(NormalizedDepth, cmap=cmap, linewidths=0, cbar=False, ax=ax_coverage,
            vmin=np.percentile(NormalizedDepth, 5), vmax=np.percentile(NormalizedDepth, 95))

ax_coverage.set_xticks([0, 10000, 20000, 30000], ['0', '10', '20', '30'], rotation=0)

ax_coverage.set_yticks([])
ax_coverage.set_xlabel('Genome site (kb)', labelpad=0)

for spine in ax_coverage.spines.values():
    spine.set_visible(True)
    spine.set_linewidth(SpineLineWidth)

########################################################################################################################

fig.subplots_adjust(top=0.99, bottom=0.18, left=0.08, right=0.92)
plt.savefig('../Plot/Figure-3A-GenoCovCOV2.jpg', format='jpg', dpi=1000)
