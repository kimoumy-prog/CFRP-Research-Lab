"""Descriptive variance by metadata category, without inferential p-values."""
import numpy as np
import pandas as pd
from .signatures import D


def run():
    out = []
    for level in ['event','window']:
        f = pd.read_csv(D/f'{level}_sample.csv')
        f[['U1','U2']] = np.loadtxt(D/f'{level}_umap.csv',delimiter=',')
        f['flagged'] = f.Status.gt(0)
        for name in ['session','flagged','threshold_uV' if level=='event' else 'threshold_min_uV']:
            for space,cols in [('PCA',['PC1','PC2']),('UMAP',['U1','U2'])]:
                center = f.groupby(name)[cols].transform('mean')
                total = ((f[cols]-f[cols].mean())**2).sum().sum()
                out.append(dict(level=level,projection=space,factor=name,
                                between_share=1-((f[cols]-center)**2).sum().sum()/total))
    table = pd.DataFrame(out)
    print(table)
    table.to_csv(D.parent/'context.csv',index=False)


if __name__=='__main__':
    run()
