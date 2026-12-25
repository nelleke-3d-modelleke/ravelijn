"""lokale assen: x = oost, y = noord (evenwijdig aan RD), oorsprong RD 78840/390475; z 0 = waterpeil gracht = NAP + 1,75 m"""
import numpy as np,os
P=os.path.dirname(os.path.abspath(__file__)); a,b,e,h=78770,390380,79030,390640; D=np.load(P+'/dsm.npy'); T=np.load(P+'/dtm.npy'); O=(78840,390475); PEIL=1.75
def rd(x,y): return O[0]+x,O[1]+y
def lok(X,Y): return np.asarray(X,float)-O[0],np.asarray(Y,float)-O[1]
def _v(A,x,y): X,Y=rd(np.asarray(x,float),np.asarray(y,float)); return A[np.clip(((h-Y)*2).astype(int),0,A.shape[0]-1),np.clip(((X-a)*2).astype(int),0,A.shape[1]-1)]-PEIL
def H(x,y): return _v(D,x,y)
def HT(x,y): return _v(T,x,y)
