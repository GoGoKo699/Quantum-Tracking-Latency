"""Stationary errors with the actual signal, stored guess and confidence."""
import itertools
from math import sqrt
import numpy as np

# Work directly with the conditional pure signals and the true sign.
ys=np.array([.8,1.25])
def classical(flip=False):
    a,b=ys
    A=(np.sqrt((1+ys**2)/2)-a)/(b-a); A=np.c_[1-A,A]
    B=A*ys[None,:]**2/(1+ys[:,None]**2)
    pi=np.array([A[1,0],A[0,1]])/(A[1,0]+A[0,1])
    alpha=pi[0]*a*a+pi[1]*(1+B[1].sum()*(b*b-1))
    ts=[]
    for p in [.001,.00001,1e-7]:
        M=np.zeros((8,8));e=np.zeros(8)
        for i,(truth,guess,y) in enumerate(itertools.product(range(2),repeat=3)):
            psi=np.array([1,0]);other=np.ones(2)/sqrt(2)
            # POVM amplitudes in the guessed computational frame.
            u=np.r_[np.sqrt(A[y]),0.]
            v=np.r_[np.sqrt(B[y]),np.sqrt(1-B[y].sum())]
            K=np.stack([u,v*sqrt(2)-u],axis=1)
            assert np.allclose(K.T@K,np.eye(2))
            for cur in [0,1]:
                for j,w in enumerate((K@(psi if cur==guess else other))**2):
                    inc=w*(p if truth!=cur else 1-p)
                    pred=guess ^ int(j==2 and ((y==1)^flip))
                    M[i,4*cur+2*(guess ^ int(j==2))+(j%2)]+=inc
                    e[i]+=inc*(pred!=truth)
        sta=np.linalg.solve(np.eye(8)-M.T+np.ones((8,8)),np.ones(8))
        ts.append(float(sta@e/p))
    return [float(alpha),ts]

if __name__ == "__main__":
    coeff, correct = classical()
    _, reversed_rule = classical(True)
    assert .94670 < coeff < .94672
    assert abs(correct[-1]-coeff) < 2e-6
    assert reversed_rule[-1] > 1.16
    print("Leading coefficient", coeff)
    print("Stationary cost / p", correct)
    print("Reversed click rule", reversed_rule)
