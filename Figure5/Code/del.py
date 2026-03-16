import pandas as pd


# MetaDF = pd.read_csv("/Users/vans/PycharmProjects/GPAS/ArticlaFigurePlot-Github/Figure5/Data/Metadata.csv", index_col=0)
# UMapDF = pd.read_csv("/Users/vans/PycharmProjects/GPAS/ArticlaFigurePlot-Github/Figure5/Data/Figure-5C-UMAP.csv", index_col=0)

# UMapDF.loc[:, 'SampleType'] = MetaDF.loc[UMapDF.index, 'Sample_type']
# print(UMapDF)


DF = pd.read_csv("/Users/vans/PycharmProjects/GPAS/ArticlaFigurePlot-Github/Figure5/Data/Figure-5C-UMAP-Final.csv", index_col=0)

print(len(set(DF['SampleType'])))

# UMapDF.to_csv("/Users/vans/PycharmProjects/GPAS/ArticlaFigurePlot-Github/Figure5/Data/Figure-5C-UMAP-Final.csv")
