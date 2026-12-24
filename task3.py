from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def attention(q,k,v):
    scores=q@k.T/np.sqrt(q.shape[-1])
    # Subtract the row maximum to avoid overflow.
    ex=np.exp(scores-scores.max(axis=1,keepdims=True))
    weights=ex/ex.sum(axis=1,keepdims=True)
    return weights,weights@v

def positions(n=10,d=8):
    angles=np.arange(n)[:,None]/10000**(np.arange(0,d,2)/d)
    pe=np.empty((n,d))
    pe[:,0::2]=np.sin(angles)
    pe[:,1::2]=np.cos(angles)
    return pe

def demo():
    rng=np.random.default_rng(42)
    x=rng.normal(size=(4,8))
    q,k,v=[x@rng.normal(size=(8,8))/np.sqrt(8) for _ in range(3)]
    w,out=attention(q,k,v)
    heads=[attention(*[a[:,s:s+4] for a in (q,k,v)]) for s in (0,4)]
    joined=np.concatenate([h[1] for h in heads],axis=1)
    projected=joined@(rng.normal(size=(8,8))/np.sqrt(8))
    for m in (w,heads[0][0],heads[1][0]):
        np.testing.assert_allclose(m.sum(axis=1),1)
    assert projected.shape==(4,8)
    pe=positions()
    results={"Q":q,"K":k,"V":v,"Attention weights (4x4)":w,"Row sums":w.sum(axis=1),
             "Single output":out,"Head 1":heads[0][0],"Head 2":heads[1][0],
             "Concatenation":joined,"Projected output":projected,"Positions":pe}
    report="\n\n".join(f"{key}\n{np.round(value,5)}" for key,value in results.items())
    print(report)
    Path("results/attention.txt").write_text(report,encoding="utf8")
    fig,ax=plt.subplots(figsize=(7,5),layout="constrained")
    img=ax.imshow(pe.T,cmap="RdBu_r",vmin=-1,vmax=1,aspect="auto")
    ax.set(title="Sinusoidal positional encoding",xlabel="Token position",ylabel="Dimension",xticks=range(10),yticks=range(8))
    fig.colorbar(img,ax=ax,label="Value")
    fig.savefig("results/positions.png",dpi=170)
    plt.close(fig)

if __name__=="__main__":
    demo()
