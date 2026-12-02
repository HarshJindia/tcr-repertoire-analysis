import matplotlib
matplotlib.use("Agg")


def save(fig, out):
    import matplotlib.pyplot as plt
    plt.rcParams["svg.fonttype"] = "none"
    plt.rcParams["svg.hashsalt"] = "portfolio"
    fig.savefig(out / "overview.svg", metadata={"Date": None})
    plt.close(fig)

from repertoire import clonotype_sharing
import numpy as np
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
rng=np.random.default_rng(42)
cells=[]
for i in range(6):
 for group,shift in [("A",0),("B",2*(i+1))]:
  for clone in rng.integers(0,16,80)+shift:
   cells.append({"sample":f"sample_{i}","group":group,"clone":f"clone_{clone}"})
t=pd.DataFrame(cells);r=clonotype_sharing(t)
out=Path("examples/output");out.mkdir(parents=True,exist_ok=True);r.to_csv(out/"clonotype_overlap.csv",index=False)
fig,ax=plt.subplots(figsize=(8,4.2),layout="constrained");ax.bar(r["sample"],r.jaccard,color="#397f70");ax.set_ylim(0,1);ax.set(title="Synthetic within-sample clone overlap",ylabel="Jaccard index",xlabel="Biological sample")
save(fig,out)
