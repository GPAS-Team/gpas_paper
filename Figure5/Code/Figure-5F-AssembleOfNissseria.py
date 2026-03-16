from collections import defaultdict

import matplotlib.pyplot as plt
import pandas as pd


# =========================
# Data loaded
# =========================
REF_LEN = 2_195_659

ContigDF = pd.read_csv("../Data/Figure-5F-NeisseriaContigs.csv", index_col=0)
ContigDF = ContigDF.rename(columns={'sstart_send_cutoff': 'sstart_send'})
ContigDF.loc[:, 'sstart'] = [int(i.split('-')[0]) for i in ContigDF.loc[:, 'sstart_send']]
ContigDF.sort_values(by='sstart', inplace=True)


ContigVFDict = {'k141_30383': [(5968, 7836), (7973, 9223)]}

gene_len_sum = 7836 - 5968 + 9223 - 7973


ARGMsgDF = pd.read_csv("../Data/Figure-5F-NeisseriaARGs.csv", index_col=0)
ARGMsgDF = ARGMsgDF[ARGMsgDF['binary_prob'] > 0.8]
ContigARGDict = defaultdict(list)
for Idx, SR in ARGMsgDF.iterrows():
    ContigARGDict[SR['contig']].append((SR['start'], SR['end']))
    gene_len_sum += SR['end'] - SR['start']


# =========================
# Start plot
# =========================

fig, ax = plt.subplots(figsize=(9 / 2.54, 2 / 2.54))

h = 0.08

y_ref = 0
y_cov = 0
y_contig = 0.30
y_vir = 0.6
y_arg = 0.6

ConnectionColor = (.92, ) * 3

LineWidth = .7

contig_gap = (REF_LEN - sum(ContigDF.loc[:, 'qlen'])) / (ContigDF.shape[0] - 1)

gene_counts = sum(map(len, ContigARGDict.values())) + sum(map(len, ContigVFDict.values()))
len_amplifier = 10

gene_gap = (REF_LEN - gene_len_sum * len_amplifier) / (gene_counts - 1)


# =========================
# layer 1: ref genome
# =========================

ax.plot([0, REF_LEN], [y_ref, y_ref], color="black", linewidth=LineWidth)


x_offset_contig = 0
x_offset_gene = 0
for ContigID, Msg in ContigDF.iterrows():

    # =========================
    # layer 2: coverage of ref genome
    # =========================

    for seg in Msg['sstart_send'].split(';'):
        cover_start, cover_end = map(int, seg.split('-'))
        ax.add_patch(plt.Rectangle((cover_start, y_cov), cover_end - cover_start, h, color="black", linewidth=0))

    # =========================
    # layer 3: contig
    # =========================

    ax.plot([x_offset_contig, x_offset_contig + Msg['qlen']], [y_contig + h / 2, y_contig + h / 2], color="grey", linewidth=LineWidth)

    for seg in Msg['qstart_qend'].split(';'):
        seg_start, seg_end = map(int, seg.split('-'))
        seg_start += x_offset_contig
        seg_end += x_offset_contig
        ax.add_patch(plt.Rectangle((seg_start, y_contig), seg_end - seg_start, h, color="grey", linewidth=0))

    # =========================
    # connection of 2-4
    # =========================

    temp = Msg['qstart_qend'].split('-')
    align_s, align_e = int(temp[0]) + x_offset_contig, int(temp[-1]) + x_offset_contig

    temp = Msg['sstart_send'].split('-')
    cov_s, cov_e = int(temp[0]), int(temp[-1])

    head_x_start, head_x_end = align_s, cov_s
    tail_x_start, tail_x_end = align_e, cov_e
    y_start, y_end = y_contig, y_cov+h

    ax.add_patch(plt.Polygon([(head_x_start, y_start), (head_x_end, y_end), (tail_x_end, y_end), (tail_x_start, y_start)], facecolor=ConnectionColor, linewidth=0))

    # =========================
    # layer 4: virulence factors
    # =========================
    if ContigID in ContigVFDict:
        for start, end in ContigVFDict[ContigID]:

            gene_len = end - start
            gene_len_ampl = gene_len * len_amplifier
            ax.add_patch(plt.Rectangle((x_offset_gene, y_vir), gene_len_ampl, h, color="red", linewidth=0))
            ax.add_patch(plt.Polygon([(x_offset_gene, y_vir), (x_offset_contig + start, y_contig + h), (x_offset_contig + start + gene_len, y_contig + h), (x_offset_gene + gene_len_ampl, y_vir)], facecolor=ConnectionColor, linewidth=0))
            x_offset_gene += gene_len_ampl + gene_gap

    # =========================
    # layer 5: drug resistance genes
    # =========================
    if ContigID in ContigARGDict:
        for start, end in ContigARGDict[ContigID]:

            gene_len = end - start
            gene_len_ampl = gene_len * len_amplifier
            ax.add_patch(plt.Rectangle((x_offset_gene, y_arg), gene_len_ampl, h, color="deepskyblue", linewidth=0))
            ax.add_patch(plt.Polygon([(x_offset_gene, y_vir), (x_offset_contig + start, y_contig + h), (x_offset_contig + start + gene_len, y_contig + h), (x_offset_gene + gene_len_ampl, y_vir)], facecolor=ConnectionColor, linewidth=0))
            x_offset_gene += gene_len_ampl + gene_gap


    x_offset_contig += Msg['qlen'] + contig_gap


ax.set_xlim(0, REF_LEN)
ax.set_ylim(-0.05, 0.7)
ax.axis("off")

plt.subplots_adjust(left=0.02, right=0.98, top=0.98, bottom=0.02)
plt.savefig("../Plot/Figure-5F-AssembleOfNissseria.jpg", dpi=1000, format="jpg")
