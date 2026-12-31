import os, sys, numpy as np
sys.argv=["x"]; sys.path.insert(0,os.getcwd())
import cicada_istrazivanje as ci; ci.EXT="podaci/ext"
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"diag87_fn.py"),encoding="utf-8").read(), ci.__dict__)
_e87_diag=ci._e87_diag; E70_JEZICI=ci.E70_JEZICI; _e58_p=ci._e58_p
from scipy.stats import gumbel_r
from multiprocessing import Pool
L=dict(zip(E70_JEZICI,range(99))); K={"KEYSKIP":0,"V-BACK":1,"V-SILENT":2}
cells=[("V-BACK","hun",160),("V-SILENT","hun",120),("V-SILENT","pol",120)]
jobs=[(ins,l,n,1,8700000+100000*K[ins]+1000*L[l]+10*n+1,D) for ins,l,n in cells for D in (1,3,6,12,25,50)]
if __name__=="__main__":
    with Pool(4) as p:
        for job,r in p.imap(_e87_diag,jobs):
            ins=job[0]; Lk=118818811*(220 if ins=="V-SILENT" else 330); L0=200000 if ins=="V-SILENT" else 2000000
            pp,zz=_e58_p(np.array([r[0]]),Lk,L0,np.array([gumbel_r.fit(r[3:])]))
            print(job, "z %.1f p×N %.2g gap %d"%(zz[0],pp[0],r[2]),flush=True)
