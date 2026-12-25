"""Vergelijkt de bovenkant van het model met de laserhoogtemeting (AHN, DSM). Gebruik: python3 controle_hoogte.py [kaart.png]
Let op: het grondlichaam is uit dezelfde meting (DTM) gemaakt; de onafhankelijke toets zit in muren, poort, bruggen en paviljoen."""
import sys,os,json; import numpy as np; R=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,R+'/lokaal'); from lok import H
Z=np.load(R+'/../renders/scene.npz'); x0,y0,st=-45,-10,.25; nx,ny=680,480; z=np.full((ny,nx),-9.)
for i,(k,kl) in enumerate(json.loads(str(Z['meta']))):
    if kl.startswith('ijs') and kl[-1].isdigit(): continue
    v,f=Z['v%d'%i],Z['f%d'%i]
    for m in Z['m%d'%i]:
        t=((v@m[:3,:3].T+m[:3,3])/1000)[f]; a=np.clip(((t[...,0].min(1)-x0)//st).astype(int),0,nx); b=np.clip(((t[...,0].max(1)-x0)//st).astype(int)+2,0,nx); c=np.clip(((t[...,1].min(1)-y0)//st).astype(int),0,ny); d=np.clip(((t[...,1].max(1)-y0)//st).astype(int)+2,0,ny)
        for q in np.flatnonzero((b>a)&(d>c)&(t[...,2].max(1)>-.3)):
            (x1,y1,z1),(x2,y2,z2),(x3,y3,z3)=t[q]; D=(y2-y3)*(x1-x3)+(x3-x2)*(y1-y3)
            if abs(D)<1e-6: continue
            X,Y=np.meshgrid(np.arange(a[q],b[q]),np.arange(c[q],d[q])); px,py=x0+X*st,y0+Y*st; l=((y2-y3)*(px-x3)+(x3-x2)*(py-y3))/D; w=((y3-y1)*(px-x3)+(x1-x3)*(py-y3))/D; o=1-l-w; ok=(l>=0)&(w>=0)&(o>=0); z[Y[ok],X[ok]]=np.maximum(z[Y[ok],X[ok]],(l*z1+w*z2+o*z3)[ok])
gx,gy=np.meshgrid(x0+np.arange(nx)*st,y0+np.arange(ny)*st); e=z-H(gx,gy); m=(z>-1)&~np.isnan(e)
for nm,(a,b,c,d) in {'noordelijke wal':(20,88,78,95),'oostelijke wal':(84,94,32,60),'zuidelijke wal':(16,32,20,30),'terreplein':(35,72,35,60),'hoofdpoort bovenkant':(94.2,95,62.6,66.4),'vaste brug dek':(97,115,63.4,65.6),'vlotbrug':(-25,5,18,48),'paviljoen':(35.5,46,18.5,25),'geschutsbedding':(79,83,76.5,83)}.items():
    q=e[m&(gx>a)&(gx<b)&(gy>c)&(gy<d)]; print('%-22s mediaan %+.2f m, 80%% binnen %.2f m, n=%d'%(nm,np.median(q),np.percentile(abs(q),80),len(q)) if len(q) else nm+' geen laserpunten')
if len(sys.argv)>1:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; plt.figure(figsize=(14,10)); plt.imshow(np.where(m,e,np.nan),origin='lower',extent=(x0,x0+nx*st,y0,y0+ny*st),cmap='RdBu_r',vmin=-2,vmax=2); plt.colorbar(label='model - laser (m)'); plt.grid(alpha=.3); plt.tight_layout(); plt.savefig(sys.argv[1],dpi=65)
