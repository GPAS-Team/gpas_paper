import matplotlib.pyplot as plt
import numpy as np


plt.rcParams['font.family'] = 'Arial'
plt.rcParams["font.size"] = 6


fig = plt.figure(figsize=(3 / 2.54, 3 / 2.54))
ax = fig.add_subplot(111, polar=True)

labels = ['Virology', 'Biochemistry', 'Microbiology', 'Pathology', 'Anatomy', 'Physiology']
base_data = [33.73, 74.85, 71.31, 73.59, 66.67, 66.08]
ours_data = [56.02, 88.30, 76.23, 81.31, 77.78, 76.02]


base_data += [base_data[0]]
ours_data += [ours_data[0]]
angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False).tolist()
angles += [angles[0]]

ax.plot(angles, base_data, color='gray', linewidth=.5, linestyle='--',
        label='Baseline', alpha=0.8, marker='o', markersize=1, markerfacecolor='gray')
ax.fill(angles, base_data, color='gray', alpha=0.2)

ax.plot(angles, ours_data, color='dodgerblue', linewidth=.8, label='Ours',
        marker='o', markersize=1, markerfacecolor='dodgerblue')
ax.fill(angles, ours_data, color='dodgerblue', alpha=0.15)

ax.set_xticks(angles[:-1])
ax.set_ylim(0, 100)
ax.yaxis.set_major_locator(plt.MultipleLocator(25))
ax.tick_params(axis='both', which='major', zorder=100)

ax.grid(True, alpha=0.4, linestyle='--', linewidth=0.25)

plt.yticks([0, 25, 50, 75, 100], ["", ] * 5)

ax.spines['polar'].set_linewidth(0.5)

top, bottom, left, right = 0.95, 0.05, 0.05, 0.95
plt.subplots_adjust(top=top, bottom=bottom, left=left, right=right, hspace=0, wspace=0)


plt.savefig('../Plot/Figure-4C-DomainEnhancement.jpg', dpi=1000)
