"""Ravelijn Op den Zoom, Bergen op Zoom (rijksmonument 9251, Menno van Coehoorn, ca. 1700) - FreeCAD-model.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters, x = oost, y = noord, z 0 = waterpeil = NAP + 1,75 m (lokaal/lok.py).
[L] laserhoogte AHN en luchtfoto, [F] foto's, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Ravelijn'
for f_ in('gereedschap','bekleding'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
sys.path.insert(0,ROOT+'/scripts/lokaal'); import lok
G1='1 Vestingmuren'; G2='2 Aarden wal en terrein'; G3='3 Poorten'; G4='4 Vaste brug (1932)'; G5='5 Vlotbrug (2014)'; G6='6 Paviljoen (2015)'; G7='7 Geschut'; G8='8 Gracht en omgeving'
TINT['ijs']=['ijs0','ijs1','ijs2']; STEEN['ijs']=(188,188,9,9); RIJ=[(i*56.,(i+1)*56.,'ijs') for i in range(-120,260)]
R_=lambda x,y:(x-78840,y-390475)                 # RD -> lokaal
# ================================================================ hoogteveld uit de lasermeting, 0,5 m
nx=521; gx=np.arange(nx)*.5-70; gy=np.arange(nx)*.5-95; A_=lok.T[::-1]-lok.PEIL     # celmiddens, zuid -> noord
vul=A_.copy()
for _ in range(400):                              # gaten (gebouwen, bomen, water) dichtlopen met het gemiddelde van de buren
    leeg=np.isnan(vul)
    if not leeg.any(): break
    p=np.pad(vul,1,constant_values=np.nan); b_=np.stack([p[1+i:p.shape[0]-1+i,1+j:p.shape[1]-1+j] for i in(-1,0,1) for j in(-1,0,1) if i or j]); g=~np.isnan(b_); n_=g.sum(0); vul=np.where(leeg&(n_>0),np.where(g,b_,0).sum(0)/np.maximum(n_,1),vul)
def zt(x,y):
    """terreinhoogte (m) bilineair"""
    i=np.clip((np.asarray(x,float)+69.75)*2,0,518.99); j=np.clip((np.asarray(y,float)+94.75)*2,0,518.99); a,b=i.astype(int),j.astype(int); u,v=i-a,j-b; return (vul[b,a]*(1-u)+vul[b,a+1]*u)*(1-v)+(vul[b+1,a]*(1-u)+vul[b+1,a+1]*u)*v
# ================================================================ 1. vestingmuren: omtrek op de bovenkant [L], profiel van de bovenrand [F]
B0=3.7; TAL=.13                                   # gewone bovenkant muur; helling 13 cm per m
MUUR=[('noordface',R_(78935.4,390576),None),('noordwestoor',R_(78853.75,390555.1),None),
 ('noordwestflank',R_(78847.1,390539.9),[(0,3.7),(3.2,6.9),(7.4,6.9),(7.4,6.5),(11.36,6.5)]),
 ('keel west 1',R_(78857.4,390535.1),None),('keel west 2',R_(78855.5,390530.0),None),('keel west 3',R_(78849.9,390521.0),None),
 ('westflank',R_(78844.6,390513.3),[(0,3.7),(3.1,6.7),(8.2,6.7),(11.2,3.7),(17.18,3.7)]),
 ('zuidkeel',R_(78852.8,390498.2),[(0,3.7),(49.5,3.7),(52.6,6.4),(57.58,6.4)]),
 ('zuidoostkeel 1',R_(78908,390481.8),[(0,6.4),(2.2,6.4),(5.59,3.7)]),('zuidoostkeel 2',R_(78910.3,390486.9),None),('zuidoostkeel 3',R_(78914.7,390490.7),None),
 ('zuidoostflank',R_(78920.65,390493.95),[(0,5.9),(3.93,5.9)]),
 ('zuidoostoor',R_(78923.8,390491.6),[(0,5.9),(4.5,5.9),(7.2,3.7),(16.2,3.7)]),
 ('oostface',R_(78935.5,390502.8),[(0,3.7),(34.0,3.7),(34.0,8.25),(39.2,8.25),(39.2,3.7),(73.2,3.7)])]
P_=[np.array(m[1]) for m in MUUR]; NM=len(P_); EIL=Polygon([tuple(p) for p in P_]); EIL_MM=None
def nrm(i): d=P_[(i+1)%NM]-P_[i]; L=np.hypot(*d); d=d/L; return d,np.array([d[1],-d[0]]),L
def mit(i):                                       # verstekvector in hoekpunt i bij verplaatsing van 1 m naar buiten
    n0,n1=nrm((i-1)%NM)[1],nrm(i)[1]; return (n0+n1)/(1+n0@n1)
TOP=[]
for i,(nm,p,pr_) in enumerate(MUUR):
    L=nrm(i)[2]; q=[(0,B0),(L,B0)] if pr_ is None else [(a,b) for a,b in pr_]; q[-1]=(L,q[-1][1]); TOP.append(q)
def randz(x,y):
    """hoogte bovenkant muur bij het dichtstbijzijnde punt van de omtrek, met dat punt en de normaal"""
    best=np.full(x.shape,1e9); zz=np.zeros(x.shape); px=np.zeros(x.shape); py=np.zeros(x.shape); ux=np.zeros(x.shape); uy=np.zeros(x.shape)
    for i in range(NM):
        d,n,L=nrm(i); t=np.clip((x-P_[i][0])*d[0]+(y-P_[i][1])*d[1],0,L); qx,qy=P_[i][0]+t*d[0],P_[i][1]+t*d[1]; a=np.hypot(x-qx,y-qy); m=a<best-1e-9; best=np.where(m,a,best); zz=np.where(m,np.interp(t,[q[0]+k*1e-6 for k,q in enumerate(TOP[i])],[q[1] for q in TOP[i]]),zz)
        px,py,ux,uy=np.where(m,qx,px),np.where(m,qy,py),np.where(m,n[0],ux),np.where(m,n[1],uy)
    return best,zz,px,py,ux,uy
RAND=1.0
DEK=[]                                           # (veelhoek, minimale hoogte): gronddekking boven gewelven en ingangen
def zwal(x,y):
    """wal: laserhoogte, met de laatste meter vloeiend naar de bovenkant van de (achterover hellende) muur"""
    x,y=np.asarray(x,float),np.asarray(y,float); a,zz,px,py,ux,uy=randz(x,y); bin_=shapely.contains_xy(EIL,x,y); a=np.where(bin_,a,-a); leun=np.maximum(zz-B0,0)*TAL; b=a-leun-np.where(leun>.03,.25,0)
    f=np.clip(b/RAND,0,1); af=RAND+leun+np.where(leun>.03,.25,0); zi=zt(px-ux*af,py-uy*af); r=np.where(np.abs(a)>.05,af/np.maximum(np.abs(a),1e-6),0); zi=np.where(a>.05,zt(px+(x-px)*r,py+(y-py)*r),zi)
    z=np.where(b>=RAND,zt(x,y),(zz-.06)*(1-f)+f*zi); z=np.where((b<0)&(leun>.03),np.minimum(B0-.5+np.maximum(a,0)*2,zz-.5),z)
    for P,h in DEK: z=np.where(shapely.contains_xy(P,x,y),np.maximum(z,h),z)
    return z
def laag(P,zf,dz=0,st=.5):
    """hoogteveld zf als driehoeken, precies afgesneden op veelhoek P (m) -> (n,3,3) mm"""
    x0,y0,x1,y1=P.bounds; X=np.arange(math.floor(x0/st),math.ceil(x1/st)+1)*st; Y=np.arange(math.floor(y0/st),math.ceil(y1/st)+1)*st; gX,gY=np.meshgrid(X,Y); Zg=zf(gX,gY)+dz
    G=np.stack([gX,gY,Zg],-1); a,b,c,d=G[:-1,:-1],G[:-1,1:],G[1:,1:],G[1:,:-1]; T=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)]); shapely.prepare(P)
    poly=shapely.polygons(T[:,[0,1,2,0],:2]); vol=shapely.covers(P,poly); half=shapely.intersects(P,poly)&~vol; uit=[T[vol]]; ex=[]
    for k in np.flatnonzero(half):
        g=P.intersection(poly[k]); t=T[k]; m=np.linalg.solve(np.c_[t[:,:2],np.ones(3)],t[:,2])
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon' or q.area<1e-4: continue
            for w in shapely.constrained_delaunay_triangles(q).geoms: co=np.array(shapely.geometry.polygon.orient(w).exterior.coords)[:3]; ex.append(np.c_[co,co@m[:2]+m[2]])
    if ex: uit.append(np.array(ex))
    return np.concatenate(uit)*1000
# openingen in de muren: (muur, u, z, breedte, hoogte, soort)
OPN=[('noordwestflank',5.3,.95,1.9,2.45,'boog'),('noordwestflank',8.6,1.35,.8,1.75,'deur')]
OPN+=[('noordwestoor',u,z,.2,.55,'schiet') for u,z in((5.6,1.7),(8.8,1.7),(12.0,1.7),(5.4,2.85),(8.6,2.85),(11.8,2.85))]
OPN+=[('zuidoostoor',u,z,.2,.55,'schiet') for u,z in((2.6,1.6),(5.4,1.6),(8.6,1.6),(3.4,2.75),(7.0,2.75),(10.6,2.75),(13.4,2.75))]
OPN+=[('oostface',36.6,4.57,2.7,2.75,'poort')]
S_=math.sqrt(1+TAL*TAL); RBG=lambda w,h,r=.5:Polygon([(-w/2,0),(w/2,0)]+[(w/2*math.cos(t),h-w*r+w*r*math.sin(t)) for t in np.linspace(0,math.pi,21)])
kern=[];kap=[];schiet=[];nis=[]
for i,(nm,p,_) in enumerate(MUUR):
    d,n,L=nrm(i); U=V(d[0],d[1],0); VV=V(-n[0]*TAL,-n[1]*TAL,1); VV.normalize(); N_=U.cross(VV); O_=V(p[0]*1000,p[1]*1000,B0*1000); vz=lambda z:(z-B0)*S_
    hk=lambda j,z,e:(e+((mit(j)@d)*TAL*(B0-z)))    # u van de hoeklijn op hoogte z
    q=[(hk(i,-1.2,0),vz(-1.2)),(hk((i+1)%NM,-1.2,L),vz(-1.2))]; tp=[(u+(hk(i,z,0) if u<1e-6 else hk((i+1)%NM,z,L)-L if u>L-1e-3 else 0),vz(z)) for u,z in TOP[i]]; q+=tp[::-1]
    Pm=shapely.affinity.scale(Polygon(q),1000,1000,origin=(0,0)).buffer(0); M=App.Matrix(U.x,-N_.x,VV.x,O_.x, U.y,-N_.y,VV.y,O_.y, U.z,-N_.z,VV.z,O_.z, 0,0,0,1); og=[]
    for m_,u,z,w,h,s in OPN:
        if m_!=nm: continue
        g=mal=shapely.affinity.translate({'boog':RBG,'poort':RBG}.get(s,lambda w,h:sbox(-w/2,0,w/2,h))(w,h),u,vz(z)); g=shapely.affinity.scale(g,1000,1000,origin=(0,0)); og.append((g,s,u,z,w,h))
    dak=Pm.difference(shapely.affinity.translate(Pm,0,-115)).intersection(sbox(-1e6,-2.0e2,1e6,1e6)); open_=shapely.union_all([g for g,*_ in og]) if og else Polygon()
    ring=shapely.union_all([g.buffer(230 if s!='schiet' else 0,join_style=2).difference(g).intersection(sbox(-1e6,g.bounds[1],1e6,1e6)) for g,s,*_ in og]) if og else Polygon()
    bekleed((O_,U,VV,N_),Pm.intersection(sbox(-1e6,vz(-.12)*1000,1e6,1e6)).difference(dak).difference(open_).difference(ring),RIJ,G1+'/Metselwerk')
    wa,wb,ma,mb=P_[i],P_[(i+1)%NM],mit(i),mit((i+1)%NM); wv=prisma([mm(q_) for q_ in(wa+ma*1.5,wb+mb*1.5,wb-mb*1.5,wa-ma*1.5)],-3000,12000); s=pp(Pm,0,650)   # wv: verstek in de hoeken
    if og: s=s.cut(pp(shapely.union_all([g for g,*_ in og]),-100,900))
    kern.append(_tr(s,M).common(wv)); kap.append(_tr(pp(dak.buffer(-.5),-28,640),M).common(wv))
    for g,s,u,z,w,h in og:
        if s in('boog','poort','deur'): # rollaag van staande stenen rond de opening
            rl=[]; b=[(g.centroid.x-w*500,g.bounds[1]+k*62) for k in range(int((h-(w/2 if s!='deur' else 0))*1000/62))]
            for x_,y_ in b: rl+=[sbox(x_-215-(int(y_/62)%2)*-60,y_+4,x_,y_+58),sbox(x_+w*1000,y_+4,x_+w*1000+215-(int(y_/62)%2)*60,y_+58)]
            cy=g.bounds[3]-w*500; cx=g.centroid.x
            if s!='deur':
                nn=int(math.pi*w*500/66); rl+=[Polygon([(cx+r*math.cos(t),cy+r*math.sin(t)) for r,t in((w*500,a+.004),(w*500+220,a+.003),(w*500+220,c_-.003),(w*500,c_-.004))]) for k in range(nn) for a,c_ in((math.pi*k/nn,math.pi*(k+1)/nn),)]
            else: rl+=[sbox(g.bounds[0]+k*66+3,g.bounds[3]+4,g.bounds[0]+k*66+63,g.bounds[3]+215) for k in range(int(w*1000/66))]
            nis.append(_tr(pp(shapely.MultiPolygon(rl),-14,40),M)); kern.append(_tr(pp(ring,0,10),M))
        if s=='schiet': schiet.append(_tr(pp(g,420,440),M)); 
        if s=='boog':
            pl=[sbox(g.bounds[0]+k*(w*1000)/12+4,g.bounds[1],g.bounds[0]+(k+1)*w*1000/12-4,g.bounds[3]).intersection(g.buffer(-15)) for k in range(12)]; zet('Kanonkelder - houten deuren',_tr(comp([pp(q_,330,380) for q_ in pl]+[pp(g.buffer(-10),380,400)]),M),G3+'/Waterpoort','deurgroen')
            zet('Kanonkelder - gehengen en traliehek',_tr(comp([box(cx+e*930-(0 if e<0 else 640),cx+e*930+(640 if e<0 else 0),312,330,g.bounds[1]+zz,g.bounds[1]+zz+60) for e in(-1,1) for zz in(350,1350)]+[buis((cx+k*150,240,g.bounds[1]),(cx+k*150,240,g.bounds[1]+900),11) for k in range(-6,7)]+[box(cx-940,cx+940,225,255,g.bounds[1]+zz,g.bounds[1]+zz+35) for zz in(120,880)]),M),G3+'/Waterpoort','ijzer')
            MWP=M; GW=g
        if s=='deur': zet('Waterpoort - deur',_tr(pp(g,300,350),M),G3+'/Waterpoort','deurgroen')
zet('Muren - metselwerkkern',comp(kern),G1,'ijsvoeg'); zet('Muren - rollaag bovenrand',comp(kap),G1,'ijsrol'); zet('Muren - rollagen rond openingen',comp(nis),G1,'ijsrol'); zet('Schietgaten - donkere achterkant',comp(schiet),G1,'zwart'); log('muren')
# ================================================================ 3. poorten
def kader(A,a):                                   # assenstelsel: oorsprong A (m), lokale -y (naar buiten) wijst in kompashoek a (graden vanaf oost)
    t=math.radians(a); n=(math.cos(t),math.sin(t),0); return frame(n,V(A[0]*1000,A[1]*1000,0))
def portaal(nm,A,a,b,z0,zt_,vl,open_b,open_h,groep,boog_=True):
    """gemetselde ingang in de wal met aflopende vleugelmuren; b breedte, vl lengte vleugels; geeft de uitsparing in het terrein"""
    M=kader(A,a); g=(RBG(open_b,open_h) if boog_ else sbox(-open_b/2,0,open_b/2,open_h)); g=shapely.affinity.translate(shapely.affinity.scale(g,1000,1000,origin=(0,0)),0,z0*1000); W=sbox(-b*500-300,z0*1000-300,b*500+300,zt_*1000)
    bekleed(assen(M),W.difference(g.buffer(220,join_style=2).intersection(sbox(-9e3,z0*1000,9e3,9e4))),RIJ,groep); ks=[pp(W.difference(g),0,350)]
    n=int(math.pi*open_b*500/66); cy=g.bounds[3]-open_b*500; rl=[Polygon([(r*math.cos(t),cy+r*math.sin(t)) for r,t in((open_b*500,x+.004),(open_b*500+215,x+.003),(open_b*500+215,y-.003),(open_b*500,y-.004))]) for k in range(n) for x,y in((math.pi*k/n,math.pi*(k+1)/n),)]
    for k in range(int((cy-g.bounds[1])/62)): rl+=[sbox(e*open_b*500+(0 if e>0 else -215),g.bounds[1]+k*62+4,e*open_b*500+(215 if e>0 else 0),g.bounds[1]+k*62+58) for e in(-1,1)]
    kp=[box(-b*500-330,b*500+330,-40,380,zt_*1000,zt_*1000+90)]; vlg=Polygon([(-vl*1000,z0*1000-300),(0,z0*1000-300),(0,zt_*1000),(-vl*1000,z0*1000+350)])
    for e in(-1,1):
        x=e*b*500; Mz=M*App.Matrix(0,e*1.,0,x, 1,0,0,0, 0,0,1,0, 0,0,0,1)   # lokale x langs de vleugel
        ks.append(Part.Face(Part.makePolygon([V(x,p[0],p[1]) for p in vlg.exterior.coords])).extrude(V(e*300,0,0))); dh=(zt_-z0-.35)/vl
        kp.append(Part.Face(Part.makePolygon([V(x-e*30,p[0],p[1]) for p in((-vl*1000-30,z0*1000+350),(0,zt_*1000),(0,zt_*1000+90),(-vl*1000-30,z0*1000+440),(-vl*1000-30,z0*1000+350))])).extrude(V(e*360,0,0)))
        o=M.multVec(V(x,0,0)); y_=M.multVec(V(x,-1000,0))-o; y_.normalize(); nn=M.multVec(V(x-e*1000,0,0))-o; nn.normalize(); up=V(0,0,1); u=up.cross(nn); sg=1 if u.dot(y_)>0 else -1
        bekleed((o,u,up,nn),Polygon([(-sg*p[0],p[1]) for p in vlg.exterior.coords]).buffer(0),RIJ,groep)
    zet(nm+' - muurkern',_tr(comp(ks),M),groep,'ijsvoeg'); zet(nm+' - dekstenen',_tr(comp(kp),M),groep,'hardsteen'); zet(nm+' - rollaag',_tr(pp(shapely.MultiPolygon(rl),-14,30).fuse(pp(g.buffer(215,join_style=2).difference(g).intersection(sbox(-9e3,z0*1000,9e3,9e4)),0,12)),M),groep,'ijsrol')
    zet(nm+' - vloer',_tr(box(-b*500,b*500,-vl*1000,360,z0*1000-120,z0*1000),M),groep,'klinkgrijs'); h=[M.multVec(V(x,y,0)) for x,y in((-b*500-290,-vl*1000),(b*500+290,-vl*1000),(b*500+290,300),(-b*500-290,300))]; return M,g,Polygon([(p.x/1000,p.y/1000) for p in h])
UITS=[]
# hoofdpoort: gewelfde doorgang door de oostelijke wal [L]
YP=64.5; Mh,gh,h1=portaal('Hoofdpoort binnenzijde',(82.7,YP),180,4.0,4.5,8.35,3.4,2.7,2.8,G3+'/Hoofdpoort'); UITS.append(h1)
tn=box(82700+350,94700,(YP-2.3)*1000,(YP+2.3)*1000,3600,7900).cut(_tr(pp(shapely.affinity.translate(shapely.affinity.scale(RBG(2.7,2.8),1000,1000,origin=(0,0)),0,4500),-200,14500),Mh)); zet('Hoofdpoort - gewelf',tn,G3+'/Hoofdpoort','ijsrol'); zet('Hoofdpoort - bestrating doorgang',box(82700,95500,(YP-1.35)*1000,(YP+1.35)*1000,4300,4500),G3+'/Hoofdpoort','klinkgrijs')
for e in(-1,1): bekleed(assen(vlak((89,YP-2.31),(94.7,YP-2.31))[0] if e<0 else vlak((94.7,YP+2.31),(89,YP+2.31))[0]),sbox(0,4500,5650,7900),RIJ,G3+'/Hoofdpoort')
DEK.append((sbox(82.6,YP-2.4,94.2,YP+2.4),8.02)); yb=lambda z:95.4+TAL*(B0-z)
zet('Hoofdpoort - dekplaten en pijlers',comp([box((yb(8.2)-.75)*1000,(yb(8.2)+.12)*1000,(YP-2.75)*1000,(YP+2.75)*1000,8250,8400)]+[box((yb(8.2)-.7)*1000,(yb(8.2)+.1)*1000,(YP+e*2.3-.4)*1000,(YP+e*2.3+.4)*1000,8400,8780) for e in(-1,1)]+[box((yb(8.2)-.78)*1000,(yb(8.2)+.18)*1000,(YP+e*2.3-.48)*1000,(YP+e*2.3+.48)*1000,8780,8880) for e in(-1,1)]),G3+'/Hoofdpoort','hardsteen')
hk_=[box(x_,x_+45,(YP+e*.02)*1000+(0 if e>0 else -1290),(YP+e*.02)*1000+(1290 if e>0 else 0),4620+z_,4620+z_+45) for e,x_ in((1,93600),(-1,93600)) for z_ in(0,900,1550)]+[buis((93620,(YP+k*.128)*1000,4620),(93620,(YP+k*.128)*1000,6250),10) for k in range(-10,11)]; zet('Hoofdpoort - spijlenhek',comp(hk_),G3+'/Hoofdpoort','ijzer')
for nm,A,a,z0,zt_ in(('Ingang kanonkelder',(26.4,58.5),-25,3.3,6.35),('Ingang musketgalerij',(77.2,28.0),142,3.3,6.35)):   # [L] plaats, vorm [A]
    M,g,h=portaal(nm,A,a,2.0,z0,zt_,2.6,1.25,2.15,G3+'/'+nm); UITS.append(h); zet(nm+' - deur',_tr(comp([pp(g.buffer(-8),260,300)]+[box(-500,560,240,262,z0*1000+z_,z0*1000+z_+50) for z_ in(350,1300)]),M),G3+'/'+nm,'deurgroen')
    q=[M.multVec(V(x,y,0)) for x,y in((-1400,0),(1400,0),(1400,1900),(-1400,1900))]; DEK.append((Polygon([(p.x/1000,p.y/1000) for p in q]),zt_+.02)); st=[box(-1000,1000,-2600-(k+1)*300,-2600-k*300,z0*1000-200,z0*1000+(k+1)*150) for k in range(4)]; zet(nm+' - treden',_tr(comp(st),M),G3+'/'+nm,'hardsteen')
    q=[M.multVec(V(x,y,0)) for x,y in((-1000,-3800),(1000,-3800),(1000,-2600),(-1000,-2600))]; UITS.append(Polygon([(p.x/1000,p.y/1000) for p in q]))
log('poorten')
# ================================================================ 6. paviljoen (RO&AD, 2015) in de zuidwal [L][F]
KA=R_(78874.75,390495.45); kd=np.array([10.65,-2.85]); KB=np.hypot(*kd); kd=kd/KB; MK=App.Matrix(kd[0],-kd[1],0,KA[0]*1000, kd[1],kd[0],0,KA[1]*1000, 0,0,1,0, 0,0,0,1); KB*=1000
Zs=lambda v:6900. if v<=1400 else 6900-(v-1400)*(2900/3500.); Z0=4000.; sn=[(0,3800),(4900,3800),(4900,Zs(4900)),(1400,6900),(0,6900)]
def wig(u0,u1,pts): return Part.Face(Part.makePolygon([V(u0,*p) for p in pts]+[V(u0,*pts[0])])).extrude(V(u1-u0,0,0))
op_=lambda dz,v0=0.,v1=4900.:[(v0,Zs(v0)+dz) ,(max(v0,1400.),Zs(max(v0,1400.))+dz),(v1,Zs(v1)+dz)]
# planken tegen de keerwanden: verticale delen van 200 mm met naad
def plankwand(as_,P,groep,kl='accoya'): bekleed(as_,P,[(-9e3,9e4,kl)],groep)
TINT['accoya']=['hout0','hout1','hout2']; STEEN['accoya']=(196,196,7,18); TINT['dek']=['dek0','dek1','dek2']; STEEN['dek']=(140,140,9,12)
zet('Paviljoen - keerwanden',_tr(comp([wig(0,170,sn),wig(KB-170,KB,sn),box(170,KB-170,0,170,3800,6900)]),MK),G6,'houtkern'); bin=[(1250,3800),(4900,3800),(4900,Zs(4900)-60),(1400,6840),(1250,6840)]
kbx0,kbx1=KB/2-1850,KB/2+1850; zet('Paviljoen - bouwlichaam',_tr(wig(1230,KB-1230,bin).cut(box(kbx0+90,kbx1-90,1500,5200,4950,6700)),MK),G6,'houtkern')
def kas(u,v,du,dv):                               # assenstelsel op een verticale wand in het paviljoen
    o=MK.multVec(V(u,v,0)); a=MK.multVec(V(u+du,v+dv,0))-o; a.normalize(); return (o,a,V(0,0,1),a.cross(V(0,0,1)))
W1=Polygon([(p[0],max(p[1],Z0)) for p in sn]); W2=Polygon([(1250,Z0),(4900,Z0),(4900,Zs(4900)-60),(1400,6840),(1250,6840)]).buffer(0); sp=lambda P:shapely.affinity.scale(P,-1,1,origin=(0,0))
for as_,P in((kas(170,0,0,1),None),): pass
plankwand(kas(170,0,0,-1),sp(W1).intersection(sbox(-9e3,Z0,-170,9e4)),G6+'/Beschieting'); plankwand(kas(KB-170,0,0,1),W1.intersection(sbox(170,Z0,9e3,9e4)),G6+'/Beschieting')
plankwand(kas(1230,0,0,-1),sp(W2),G6+'/Beschieting') if False else plankwand(kas(1230,0,0,-1)[:1]+(kas(1230,0,0,-1)[1]*-1,V(0,0,1),kas(1230,0,0,-1)[3]*-1),W2,G6+'/Beschieting'); q=kas(KB-1230,0,0,1); plankwand((q[0],q[1]*-1,q[2],q[3]*-1),sp(W2),G6+'/Beschieting')
q=kas(170,170,1,0); plankwand((q[0],q[1]*-1,q[2],q[3]*-1),sbox(-(KB-340),Z0,0,6900),G6+'/Beschieting')
zet('Paviljoen - zinken randen',_tr(comp([Part.Face(Part.makePolygon([V(u0,a,b) for a,b in((-30,6890),(1410,6890),(4960,Zs(4960)-12),(4960,Zs(4960)+38),(1410,6945),(-30,6945),(-30,6890))])).extrude(V(230,0,0)) for u0 in(-30,KB-200)]+[box(-30,KB+30,-30,200,6890,6945)]+[Part.Face(Part.makePolygon([V(u0,a,b) for a,b in((1220,6830),(1410,6830),(4930,Zs(4930)-72),(4930,Zs(4930)-18),(1410,6890),(1220,6890),(1220,6830))])).extrude(V(90,0,0)) for u0 in(1200,KB-1290)]+[box(1200,3700,1190,1280,6830,6890),box(KB-3700,KB-1200,1190,1280,6830,6890)]),MK),G6,'zink')
kb=[box(kbx0,kbx0+90,1500,4640,4860,6800),box(kbx1-90,kbx1,1500,4640,4860,6800),box(kbx0,kbx1,1500,4640,4860,4950),box(kbx0+90,kbx1-90,4300,4640,5120,5160),box(kbx0,kbx1,1500,1560,4950,6700)]; snij=Part.Face(Part.makePolygon([V(kbx0-50,a,b) for a,b in((1400,7060),(4800,6420),(4800,7500),(1400,7500),(1400,7060))])).extrude(V(kbx1-kbx0+100,0,0)); zet('Paviljoen - uitgifte (kast)',_tr(comp([k.cut(snij) for k in kb]),MK),G6,'accoya')
zet('Paviljoen - uitgifte achterwand rvs',_tr(box(kbx0+900,kbx1-900,1560,1580,5250,6150),MK),G6,'zink'); zet('Paviljoen - uitgifte dak',_tr(Part.Face(Part.makePolygon([V(kbx0-40,a,b) for a,b in((1380,7060),(4700,6435),(4700,6490),(1380,7120),(1380,7060))])).extrude(V(kbx1-kbx0+80,0,0)),MK),G6,'zink')
kl_=box(kbx0-20,kbx1+20,0,1500,0,55); kl_.Placement=App.Placement(V(0,4660,6430),App.Rotation(V(1,0,0),4)); zet('Paviljoen - geopende klep',_tr(kl_,MK),G6,'accoya'); zet('Paviljoen - gasveren',_tr(comp([buis((x,4600,5650),(x,5350,6470),16) for x in(kbx0+60,kbx1-60)]),MK),G6,'ijzer')
zet('Paviljoen - onderrand',_tr(box(kbx0-150,kbx1+150,4840,4930,Z0-100,4330),MK),G6,'accoya'); zet('Paviljoen - keitjes onder uitgifte',_tr(Part.Face(Part.makePolygon([V(kbx0-150,a,b) for a,b in((4830,4000),(4830,4300),(4500,4950),(3500,4950),(3500,4000),(4830,4000))])).extrude(V(kbx1-kbx0+300,0,0)),MK),G6,'keien')
zet('Paviljoen - vloer gangen',_tr(comp([box(170,1230,170,4900,Z0-150,Z0),box(KB-1230,KB-170,170,4900,Z0-150,Z0),box(1230,KB-1230,170,1250,Z0-150,Z0)]),MK),G6,'beton'); zet('Paviljoen - overkapping achtergang',_tr(box(3700,KB-3700,100,1300,6700,6900),MK),G6,'houtkern')
for u0 in(1500,2350,KB-2250,KB-3100): pass
zet('Paviljoen - deuren',_tr(comp([box(u,u+760,1205,1232,Z0,Z0+2050) for u in(1700,2700,KB-2460,KB-3460)]+[box(1205,1232,v,v+760,Z0,Z0+1900) for v in(1900,)]),MK),G6,'accoya')
def kgras(u0,u1,v0,v1,dz=0):
    r=[]; vs=sorted({v0,v1,*[v for v in np.arange(0,4901,350.) if v0<v<v1],*([1400.] if v0<1400<v1 else [])})
    for a,b in zip(vs,vs[1:]): p=[MK.multVec(V(u,v,Zs(v)+dz)) for u,v in((u0,a),(u1,a),(u1,b),(u0,b))]; r+=[(p[0],p[1],p[2]),(p[0],p[2],p[3])]
    return r
mesh('Paviljoen - begroeid dak',np.array([[tuple(q) for q in t] for t in kgras(1290,kbx0,1280,4900,-25)+kgras(kbx1,KB-1290,1280,4900,-25)+kgras(3700,KB-3700,0,1500,20)+kgras(kbx0-10,kbx1+10,1280,1500,10)]),G6,'gras')
h=[MK.multVec(V(u,v,0)) for u,v in((0,0),(KB,0),(KB,4900),(0,4900))]; PAV=Polygon([(p.x/1000,p.y/1000) for p in h]); UITS.append(PAV); log('paviljoen')
# ================================================================ 2. wal, terre-plein en paden [L]
px=lambda l:[(q[0]*.0545,110-q[1]*.0545) for q in l]
pad=[shapely.LineString(px(l)).buffer(1.0,cap_style=2,join_style=2) for l in([(1325,880),(1318,1408),(1212,1530),(600,1345),(537,1215),(680,900),(718,798),(1275,572)],[(685,905),(1270,823)],[(560,990),(620,1000)])]+[Polygon(px(l)) for l in([(1255,560),(1465,500),(1470,642),(1290,642)],[(1268,742),(1395,742),(1405,800),(1455,800),(1450,862),(1405,865),(1400,895),(1268,893)],[(708,1390),(902,1450),(853,1605),(683,1545)],[(1330,1430),(1375,1475),(1350,1500),(1300,1455)])]
gat=shapely.union_all(UITS); tun=sbox(93.7,YP-2.35,96,YP+2.35); gat=gat.union(tun); EI=EIL.buffer(-.02); PAD=shapely.union_all(pad).intersection(EI).difference(gat); KP=Polygon([R_(78918.9,390551.4),R_(78923.0,390551.4),R_(78923.0,390558.3),R_(78918.9,390558.3)])
PAD=PAD.difference(KP); mesh('Paden en pleinen (grijze klinkers)',laag(PAD,zwal),G2,'klinkgrijs'); mesh('Aarden wal en terreplein',laag(EI.difference(PAD).difference(gat).difference(KP),zwal),G2,'gras'); zk=8.36
zet('Geschutsbedding - planken',comp([box(KP.bounds[0]*1000+k*205,KP.bounds[0]*1000+k*205+197,KP.bounds[1]*1000,KP.bounds[3]*1000,zk*1000-120,zk*1000) for k in range(20)]),G7,'dek1'); zet('Geschutsbedding - onderbouw',prisma([mm(p) for p in KP.buffer(.02,join_style=2).exterior.coords[:-1]],zk*1000-1100,zk*1000-120),G7,'dek2'); kx0,ky0,kx1,ky1=[q*1000 for q in KP.bounds]; zet('Geschutsbedding - keerplanken',comp([box(kx1-10,kx1+60,ky0-60,ky1+60,zk*1000-600,zk*1000+z_) for z_ in(640,)]+[box(kx0+600,kx1,y_-30,y_+30,zk*1000-600,zk*1000+380) for y_ in(ky1+20,)]+[box(kx1-2600,kx1,ky0-60,ky0,zk*1000-600,zk*1000+200)]),G7,'dek2'); log('terrein')
# ================================================================ 7. geschut: twee kanonnen op rolpaard (aanwezig op de luchtfoto, model [A])
lp=[(0,0),(60,0),(75,-40),(60,-90),(30,-110),(170,-130),(185,-200),(165,-240),(150,-700),(150,-720),(162,-740),(150,-770),(128,-1500),(140,-1520),(128,-1550),(110,-1960),(130,-2010),(140,-2080),(105,-2120),(55,-2120)]
sh_=Part.Face(Part.makePolygon([V(r,0,-z) for r,z in lp]+[V(55,0,1300),V(0,0,1300),V(0,0,0)])).revolve(V(0,0,0),V(0,0,1),360); sh_.Placement=App.Placement(V(-900,0,800),App.Rotation(V(0,1,0),87)); lpn=[sh_,buis((-120,-260,790),(-120,260,790),55)]
wang=[(-1050,190),(500,190),(500,560),(250,700),(-60,700),(-60,620),(-400,560),(-400,480),(-750,420),(-750,350),(-1050,300)]; af=[_tr(pp(Polygon(wang),y-50,y+50),schuif(0,0,0)) for y in(-230,230)]+[box(-900,-700,-180,180,230,330),box(250,400,-180,180,230,420),box(-60-900+80,-500,-90,90,430,560)]+[buis((x,-400,170),(x,400,170),50) for x in(-780,280)]; wl=[buis((x,y-45,170),(x,y+45,170),170) for x in(-780,280) for y in(-335,335)]
MC=[schuif(*[q*1000 for q in R_(78921.6,y)],zk*1000) for y in(390556.1,390553.0)]; reeks('Kanon - loop',comp(lpn),MC,G7,'gietijzer'); reeks('Kanon - rolpaard',comp(af+wl),MC,G7,'affuit')
# ================================================================ 4. vaste houten brug aan de oostkant, 1932 [L][F]
X0,X1=95.5,116.6; ZD=4.55; b0=1.65
br=[box((X0-.1)*1000+k*150,(X0-.1)*1000+k*150+143,(YP-b0)*1000,(YP+b0)*1000,ZD*1000-70,ZD*1000) for k in range(int((X1-X0+.1)/.15))]; zet('Vaste brug - dekplanken',comp(br),G4,'dek1'); zet('Vaste brug - toeloop',prisma([mm(p) for p in((X1,YP-b0),(119.1,YP-3.4),(119.1,YP+3.4),(X1,YP+b0))],ZD*1000-300,ZD*1000-5),G4,'klinkgrijs')
zet('Vaste brug - liggers',comp([box(X0*1000,X1*1000,(YP+y)*1000-110,(YP+y)*1000+110,ZD*1000-370,ZD*1000-70) for y in(-1.35,-.45,.45,1.35)]),G4,'brughout'); JK=[X0+4.25,X0+8.5,X0+12.75,X0+17]
jk=[box(-130,130,-1750,1750,ZD*1000-630,ZD*1000-370)]+[buis((0,y,-1500),(0,y*.94,ZD*1000-630),120) for y in(-1500,-500,500,1500)]+[staaf((e*130,-1550,700),(e*130,1500,3500),70,160) for e in(-1,1)]+[box(-190,190,-1700,1700,500,650).cut(box(-120,120,-1800,1800,400,700))]; reeks('Vaste brug - juk',comp(jk),[schuif(x*1000,YP*1000,0) for x in JK],G4,'brughout')
def leuning(p,nm):
    r=[]; L=0
    for a,b in zip(p,p[1:]):
        a_,b_=np.array(a),np.array(b); d=b_-a_; l=np.hypot(*d); n=max(1,round(l/2.1)); r+=[staaf((*(a_*1000),ZD*1000+z),(*(b_*1000),ZD*1000+z),w,h_) for z,w,h_ in((1040,130,70),(700,45,110),(350,45,110))]
        for k in range(n+1): q=(a_+d*k/n)*1000; r.append(box(q[0]-55,q[0]+55,q[1]-55,q[1]+55,ZD*1000-350,ZD*1000+1010))
    zet(nm,comp(r),G4,'leuningwit')
for e,s in((-1,'zuid'),(1,'noord')): leuning([(X0+.1,YP+e*1.6),(X1,YP+e*1.6),(119.0,YP+e*3.3)],'Vaste brug - witte leuning '+s)
# ================================================================ 5. vlotbrug, RO&AD 2014 [L]
CL=[R_(*p) for p in((78802.2,390478.9),(78804.5,390482.9),(78807.8,390488.6),(78812.9,390494.9),(78818.6,390500.3),(78825.2,390504.5),(78831.2,390508.7),(78837.2,390513.5),(78842,390518.3),(78846.8,390524.9),(78849.8,390530.6),(78851.5,390534.6))]
bs=Part.BSplineCurve(); bs.interpolate([V(x*1000,y*1000,0) for x,y in CL]); LB=bs.length(); BW=3600; n=int(LB/150); ms=[]
for k in range(n): t=bs.parameterAtDistance((k+.5)*LB/n); p=bs.value(t); d=bs.tangent(t)[0]; ms.append(App.Matrix(d.x,-d.y,0,p.x, d.y,d.x,0,p.y, 0,0,1,0, 0,0,0,1))
reeks('Vlotbrug - dekplank',comp([box(-LB/n/2+4,LB/n/2-4,-BW/2,BW/2,120,160)]+[Part.Face(Part.makePolygon([V(-LB/n/2+4,e*a,b) for a,b in((BW/2,120),(BW/2,160),(BW/2+260,-60),(BW/2+240,-90),(BW/2,120))])).extrude(V(LB/n-8,0,0)) for e in(-1,1)]),ms,G5,'dek0')
hj=[]
for y in(-1350,-450,450,1350):
    for k in range(0,n-6,6): a=ms[k].multVec(V(0,y,-60)); b=ms[min(k+6,n-1)].multVec(V(0,y,-60)); hj.append(buis(a,b,170))
zet('Vlotbrug - drijfbuizen (kunststof)',comp(hj),G5,'zwart'); log('vlotbrug %.1f m'%(LB/1000))
# steiger voor de waterpoort en treden naar de deur
f0=MWP.multVec(V(1500,0,0)); du=nrm(2)[0]; dn=nrm(2)[1]; Mst=App.Matrix(du[0],-dn[0],0,(P_[2][0]+dn[0]*TAL*(B0-.1))*1000, du[1],-dn[1],0,(P_[2][1]+dn[1]*TAL*(B0-.1))*1000, 0,0,1,0, 0,0,0,1)
zet('Vlotbrug - steiger voor de poort',_tr(comp([box(2500+k*150,2500+k*150+142,-2900,-30,110,160) for k in range(50)]+[box(2500,9990,y-60,y+60,-50,110) for y in(-2700,-1500,-300)]+[buis((x,y,-1500),(x,y,110),110) for x in(2700,6200,9800) for y in(-2750,-250)]),Mst),G5,'dek2'); zet('Vlotbrug - treden naar de poort',_tr(comp([box(4250,6350,-1500+k*280,-1500+(k+1)*280+30,160+k*160,160+(k+1)*160) for k in range(5)]),Mst),G5,'dek2')
# trap langs de kademuur naar de straat: de brug ligt tot aan de muur op het water [L], vorm van de trap [A]
w_=np.array([-30.5,8.8]); w_/=np.hypot(*w_); q0=np.array([-37.6,3.25]); Mt=App.Matrix(w_[0],w_[1],0,q0[0]*1000, w_[1],-w_[0],0,q0[1]*1000, 0,0,1,0, 0,0,0,1); Mt=App.Matrix(w_[0],-w_[1],0,q0[0]*1000, w_[1],w_[0],0,q0[1]*1000, 0,0,1,0, 0,0,0,1)
zeind=float(zt(*(q0+w_*8.6))); nt=int(round((zeind*1000-160)/170)); LT=6600/nt; zet('Vlotbrug - trap naar de straat',_tr(comp([box(-1500,2050,-1000,900,60,158)]+[box(2000+k*LT,2000+(k+1)*LT+30,-900,900,160+k*(zeind*1000-160)/nt-40,160+(k+1)*(zeind*1000-160)/nt) for k in range(nt)]),Mt),G5,'dek2'); log('straat bij vlotbrug z=%.2f, %d treden'%(zeind,nt))
# ================================================================ 8. gracht, kades en omgeving [L]
KN=[R_(*p) for p in((78822,390567.5),(78858.5,390577.3),(78876,390582),(78905,390589.3),(78934,390596.6),(78940,390597.2),(78945.5,390595.6),(78950.5,390591.5),(78954,390585.5),(78955.6,390578),(78955.8,390472.8))]; KZ=[R_(*p) for p in((78862.8,390421),(78844.8,390456.2),(78829.5,390468.8),(78799,390477.6))]
GR=Polygon(KN+KZ); LN=[(shapely.LineString(KN),2.85),(shapely.LineString(KZ),3.3)]; TAL_=[shapely.LineString([KN[-1],KZ[0]]),shapely.LineString([KZ[-1],KN[0]])]
def zom(x,y):
    z=zt(x,y); p=shapely.points(x,y)
    for l,h in LN: a=shapely.distance(l,p); z=np.where(a<1.2,h-.05+(z-h+.05)*np.clip(a/1.2,0,1)**2,z)
    for l in TAL_: a=shapely.distance(l,p); m=a<1.5; z=np.where(m,np.minimum(z,-.25+a*.55),z)
    return z
zet('Gracht - water',Part.Face(Part.makePolygon([V(x*1000,y*1000,0) for x,y in list(GR.buffer(.6,join_style=2).exterior.coords)])).extrude(V(0,0,-1100)).cut(prisma([mm(p) for p in EIL.buffer(.2,join_style=2).exterior.coords[:-1]],-2000,500)),G8,'water')
for nm,l,h in(('noord en oost',KN,2.85),('zuidwest',KZ,3.3)):
    ls=shapely.LineString(l); kd_=(GR.buffer(.5,join_style=2).difference(GR)).intersection(ls.buffer(.62,cap_style=2,join_style=2)); kd_=max(getattr(kd_,'geoms',[kd_]),key=lambda g:g.area); pt_=[mm(p) for p in kd_.exterior.coords[:-1]]; zet('Kademuur '+nm,prisma(pt_,-1200,h*1000-120),G8,'kademuur'); dk=GR.buffer(.56,join_style=2).difference(GR.buffer(-.06,join_style=2)).intersection(ls.buffer(.7,cap_style=2,join_style=2)); dk=max(getattr(dk,'geoms',[dk]),key=lambda g:g.area); zet('Kademuur %s - deksteen'%nm,prisma([mm(p) for p in dk.exterior.coords[:-1]],h*1000-120,h*1000),G8,'hardsteen')
OM=sbox(-69,-94,189,164).difference(GR.buffer(.02)); rb=lambda l,b:shapely.LineString([R_(*p) for p in l]).buffer(b/2,cap_style=2,join_style=1)
fp=shapely.union_all([rb([(78961.5,390381),(78961.5,390639)],4.2),rb([(78979,390381),(78976.5,390639)],3.4)]).difference(sbox(119.3,-200,119.31,-199)); rw=shapely.union_all([rb([(78977,390381),(78969.5,390470),(78969.5,390639)],8),rb([(78771,390617),(78830,390614),(78905,390612),(78958,390609)],7),rb([(78771,390473),(78800,390470),(78830,390457),(78848,390437),(78868,390405),(78884,390381)],9),rb([(78815,390612),(78803,390560),(78790,390490),(78786,390476)],5)]).intersection(OM); fp=fp.intersection(OM).difference(rw)
mesh('Omgeving - rijwegen',laag(rw,zom,0,1.),G8,'klinker'); mesh('Omgeving - fietspaden en stoepen',laag(fp,zom,0,1.),G8,'fietspad'); mesh('Omgeving - gras en oevers',laag(OM.difference(rw).difference(fp),zom,0,1.),G8,'gras'); log('omgeving')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate(l); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding, %d in meshes'%(BD,tot))
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()
