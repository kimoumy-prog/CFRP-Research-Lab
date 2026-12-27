import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from .signatures import C,D

def draw():
    plt.rcParams.update({'svg.hashsalt':'cfrp3','font.size':9,'axes.spines.top':False,
                         'axes.spines.right':False,'axes.titleweight':'bold'})
    def read(name):
        return pd.read_csv(D/(name+'.csv'))
    def save(name):
        for fmt in ['png','svg']:
            plt.savefig(D/(name+'.'+fmt),dpi=300,metadata={'Date':None} if fmt=='svg' else {})
        plt.close()
    def pair():
        return plt.subplots(1,2,figsize=(11,4.5),layout='constrained')[1]
    levels = ['event','window']
    for ax,l in zip(pair(),levels):
        v = read(l+'_variance')
        ax.plot(np.arange(len(v))+1,v.pca.cumsum(),'o-',color='#006666',label='PCA')
        ax.plot(np.arange(len(v))+1,v.incremental.cumsum(),'x--',color='#d56230',label='Incremental')
        ax.set(title=l.title(),xlabel='Components',ylabel='Cumulative explained variance')
        ax.legend()
    save('variance')
    for key in ['axes','profiles']:
        for ax,l in zip(pair(),levels):
            if key=='axes':
                m = pd.read_csv(D/f'{l}_axes.csv',index_col=0)
                m.columns = ['PC'+str(i+1) for i in range(len(m))]
            else:
                f = read(l+'_sample')
                z = np.log1p(f[C[l]])
                m = ((z-z.mean())/z.std()).groupby(f.signature).median().T
                m.columns = list('ABC')
            im = ax.imshow(m,cmap='RdBu_r',vmin=-1 if key=='axes' else -2,vmax=1 if key=='axes' else 2,aspect='auto')
            ax.set_xticks(range(len(m.columns)),m.columns)
            ax.set_yticks(range(len(m)),m.index)
            ax.set_title(l.title()+(' • PCA coefficients' if key=='axes' else ' • median standardized log values'))
            plt.colorbar(im,ax=ax)
        save(key)
    for l in levels:
        f = read(l+'_sample')
        for ax,xy,title in zip(pair(),[f[['PC1','PC2']].values,np.loadtxt(D/f'{l}_umap.csv',delimiter=',')],['PC','UMAP']):
            for i,color in enumerate(['#167575','#e48622','#673a99']):
                ax.scatter(*xy[f.signature==i].T,s=4,color=color,alpha=.6,label='Signature '+'ABC'[i])
            ax.scatter(*xy[f.Status>0].T,s=17,facecolor='none',edgecolor='black',lw=.5,label='Status present')
            ax.set(title=l.title(),xlabel=title+' 1',ylabel=title+' 2')
            ax.legend(fontsize=7)
        save(l+'_maps')
    for col,name in [('silhouette','quality'),('ARI','stability')]:
        for ax,l in zip(pair(),levels):
            m = read(l+'_models')
            if col=='ARI':
                m = m[m.seed!=C['seeds'][0]]
            for method,g in m.groupby('method'):
                if method=='HDBSCAN':
                    ax.axhline(g[col].iloc[0],ls=':',label=method)
                else:
                    a = g.groupby('k')[col].mean()
                    ax.plot(a.index,a,'o-',label=method)
            ax.set(title=l.title(),xlabel='Requested groups',ylabel=col,xticks=[2,3,4])
            ax.legend(fontsize=8)
        save(name)
    for ax,l in zip(pair(),levels):
        m = read(l+'_sensitivity')
        ax.barh(m.case,m.ARI,color='#187a77')
        ax.set(title=l.title(),xlabel='Adjusted Rand index vs reference')
    save('sensitivity')
    for ax,l in zip(pair(),levels):
        f = read(l+'_sample')
        for col in ['forest','robust','lof']:
            ax.hist(np.log1p(f[col]),bins=55,histtype='step',label=col)
        ax.set(yscale='log',xlabel='ln(1 + score)',ylabel='Observations',title=l.title())
        ax.legend()
    save('scores')
    f = read('event_sample')
    for ax,col in zip(pair(),['amplitude_uV','duration_us']):
        for k,g in f.groupby(f.votes>=2):
            ax.scatter(g[col],g.energy_eu,s=6,label='≥2 votes' if k else 'Other',alpha=.6)
        ax.set(xscale='log',yscale='log',xlabel=col,ylabel='Energy (eu)')
        ax.legend()
    save('inspection')
    w = read('monitor')
    for name in ['evolution','changes','index']:
        fig,axes = plt.subplots(5,4,figsize=(13,10),layout='constrained')
        for ax,(s,g) in zip(axes.flat,w.groupby('session')):
            x = (g.end_s-g.start_s.iloc[0])/60
            if name=='evolution':
                for col,color in zip('ABC',['#167575','#e48622','#673a99']):
                    ax.plot(x,g[col],'.-',lw=.6,ms=2,color=color,label=col)
            else:
                ax.plot(x,g.AAI,'.-',ms=2,lw=.7,label='AAI')
                if name=='changes':
                    ax.scatter(x[g.change],g.AAI[g.change],color='#ce481c',s=10,label='Shift candidate')
                else:
                    ax.plot(x,g['rolling'],color='#13755e',label='Trailing median')
                    ax.fill_between(x,g.energy_heavy,g.rate_heavy,alpha=.25,label='Weight sensitivity')
            ax.set_title(s,loc='left')
        axes.flat[-1].axis('off')
        axes.flat[-1].legend(*axes.flat[0].get_legend_handles_labels(),loc='center')
        fig.supxlabel('Acquisition minutes since Resume • independent axes')
        fig.supylabel('Signature share in active bins' if name=='evolution' else 'Acoustic Activity Index (dimensionless)')
        save(name)
