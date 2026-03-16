import matplotlib.pyplot as plt
import numpy as np


plt.rcParams['font.family'] = 'Arial'
plt.rcParams["font.size"] = 6
plt.rcParams["xtick.major.size"] = 1.5
plt.rcParams['xtick.major.pad'] = 1.5
plt.rcParams['xtick.major.width'] = .5
plt.rcParams["ytick.major.size"] = 1.5
plt.rcParams['ytick.major.pad'] = 1.5
plt.rcParams['ytick.major.width'] = .5


fig, ax = plt.subplots(figsize=(6 / 2.54, 3.5 / 2.54))


benchmarks = ['MMLU Med', 'MedQA\n(USMLE)', 'PubMedQA', 'MedMCQA']
base_vals = [82.55, 72.35, 61.50, 63.30]
ours_vals = [85.58, 81.15, 69.60, 70.81]

x = np.arange(len(benchmarks))
width = 0.32

ax.bar(x - width/2, base_vals, width, label='Baseline', color='lightgray', edgecolor='black', linewidth=.5)
ax.bar(x + width/2, ours_vals, width, label='Ours', color='deepskyblue', edgecolor='black', linewidth=.5)

ax.set_xticks(x)
ax.set_xticklabels(benchmarks)
ax.set_ylim(40, 100)

for spine in ax.spines.values():
    spine.set_linewidth(0.5)

ax.grid(axis='y', linestyle='--', alpha=0.4, linewidth=0.5)
ax.set_axisbelow(True)

top, bottom, left, right = 0.95, 0.15, 0.1, 0.98
plt.subplots_adjust(top=top, bottom=bottom, left=left, right=right, hspace=0, wspace=0)

plt.savefig('../Plot/Figure-4B-BenchmarkAccuracy.jpg', dpi=1000)
