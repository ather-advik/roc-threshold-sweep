from __future__ import annotations

def solve(labels,scores,threshold):
    if len(labels)!=len(scores) or not labels: raise ValueError("paired nonempty arrays required")
    tp=sum(y==1 and s>=threshold for y,s in zip(labels,scores)); fp=sum(y==0 and s>=threshold for y,s in zip(labels,scores)); fn=sum(y==1 and s<threshold for y,s in zip(labels,scores))
    return {"tp":tp,"fp":fp,"fn":fn,"f1":0 if 2*tp+fp+fn==0 else 2*tp/(2*tp+fp+fn)}
