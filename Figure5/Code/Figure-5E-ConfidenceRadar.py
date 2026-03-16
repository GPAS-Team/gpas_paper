import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = 'Arial'
plt.rcParams["font.size"] = 6
plt.rcParams["savefig.dpi"] = 500
plt.rcParams["xtick.major.size"] = 2
plt.rcParams["xtick.minor.size"] = 1
plt.rcParams["xtick.major.pad"] = 2
plt.rcParams["ytick.major.size"] = 2
plt.rcParams["ytick.minor.size"] = 1
plt.rcParams["ytick.major.pad"] = 2

plt.rcParams["lines.linewidth"] = .8


labels = [
    "Virulence",
    "Beta-lactam",
    "Macrolide",
    "Tetracycline",
    "Efflux",
    "Other ARGs"
]

values = np.array([98, 95.6, 100, 60, 90, 100])

max_value = 100
values = values / max_value

N = len(labels)

rotation = np.pi / 6
angles = np.linspace(0, 2 * np.pi, N, endpoint=False) + rotation

angles_closed = np.concatenate([angles, [angles[0]]])
values_closed = np.concatenate([values, [values[0]]])

fig, ax = plt.subplots(figsize=(4 / 2.54, 4 / 2.54))
ax.set_aspect("equal")
ax.axis("off")

grid_levels = [0.2, 0.4, 0.6, 0.8, 1.0]
for level in grid_levels:
    x = level * np.cos(angles_closed)
    y = level * np.sin(angles_closed)
    if level == 1:
        color = (.6, ) *3
        z_order = 2
    else:
        color = (.95, ) *3
        z_order = 0
    ax.plot(x, y, color=color, linewidth=.5, zorder=z_order)

for angle in angles:
    ax.plot([0, .99*np.cos(angle)], [0, .99*np.sin(angle)], color=(.6, ) *3, linewidth=.5, zorder=1)

x_data = values_closed * np.cos(angles_closed)
y_data = values_closed * np.sin(angles_closed)

ax.plot(x_data, y_data, linewidth=1, color="dodgerblue")
ax.scatter(x_data, y_data, s=6, linewidth=None, color="dodgerblue", zorder=100)
ax.fill(x_data, y_data, alpha=0.3, color="deepskyblue")

plt.tight_layout()
# plt.show()
plt.savefig("../Plot/Figure-5E-ConfidenceRadar.jpg", dpi=1000)
