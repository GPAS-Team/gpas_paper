import matplotlib.pyplot as plt


fig = plt.figure(figsize=(3 / 2.54, 3 / 2.54))


plt.pie([91.2, 8.8], colors=["#50B9BF", "#D9D9D9"], startangle=90,
        counterclock=False, wedgeprops = {'edgecolor': 'white', 'linewidth': 0.4})
fig.subplots_adjust(top=0.98, bottom=0.02, left=0.08, right=0.92)
plt.savefig('../Plot/Figure-3E-TPRetained.jpg', format='jpg', dpi=800)


plt.pie([96.8, 3.2], colors=["#06B0F0", "#D9D9D9"], startangle=90,
        counterclock=False, wedgeprops = {'edgecolor': 'white', 'linewidth': 0.4})
fig.subplots_adjust(top=0.98, bottom=0.02, left=0.08, right=0.92)
plt.savefig('../Plot/Figure-3E-FPRemoval.jpg', format='jpg', dpi=800)

