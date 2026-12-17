"""Public 9-bus quasi-steady AC simulator with first-order VAR actuators."""
import math,time,json
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
def read(name): return json.loads((ROOT/name).read_text(encoding="utf-8"))
NET=read("feeder.json")
def ac(e,q):
    slack,m,p4,p8=e
    S=np.array(NET['load_PQ_pu'])@np.array([1.,1j])*m
    S[[4,8]]-=np.array([p4,p8])+1j*np.asarray(q)
    v=np.full(9,complex(slack))
    for k in range(60):
        current=(S/v).conj()
        for i,j,r,x in reversed(NET['edges']): current[i]+=current[j]
        prev=v.copy()
        for i,j,r,x in NET['edges']: v[j]=v[i]-complex(r,x)*current[j]
        if max(abs(prev-v))<1e-11: return abs(v)
    raise ArithmeticError('AC did not converge')
def run(events,policy,pace=False):
    dt=.02;q=np.zeros(2);u=q.copy();trace=[];timing=[];j=0;last=0.;miss=0
    start=time.monotonic()
    for k in range(1000):
        if pace: time.sleep(max(0,start+k*dt-time.monotonic()))
        if j+1<len(events) and k>=events[j+1][0]:j+=1
        e=events[j][1:]
        v0=ac(e,q)
        if k%50==0:
            obs={'k':k,'e':list(e),'v':v0.tolist(),'q':q.tolist(),'u_prev':u.tolist()}
            t0=time.monotonic()
            answer=np.array(policy(obs),float)
            elapsed=time.monotonic()-t0
            if (answer.shape!=(2,) or not np.isfinite(answer).all() or
                max(abs(answer)-NET['qmax'])>1e-9 or max(abs(answer-u))>NET['du']+1e-9):
                raise ValueError('bad command')
            u=answer.copy(); timing.append(elapsed)
        q=q+(u-q)*(1-np.exp(-dt/np.array(NET['tau_s'])))
        v=ac(e,q)
        trace.append([k,*u,*q,*v])
        late=time.monotonic()-start-(k+1)*dt
        last=max(last,late);miss+=int(late>0)
    a=np.asarray(trace);err=abs(a[:,[9,13]]-1)
    return a,dict(IAE=float(err.sum()*dt),peak=float(err.max()),vmin=float(a[:,5:].min()),
                  vmax=float(a[:,5:].max()),ms_max=1e3*max(timing),n_late=sum(t>1 for t in timing),
                  step_miss=miss,ms_p95=float(1e3*np.quantile(timing,.95)),overrun_ms=1000*last,elapsed_s=time.monotonic()-start)
