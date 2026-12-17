"""TASK01 v2. Balanced radial AC power flow with VAR dynamics."""
import json
import time
from pathlib import Path
import numpy as np

def read(name):
    return json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))

N = read("feeder.json")
B = np.array(N["bus"])
T = np.array(N["target"])
S = np.array(N["rating"])
D = np.array(N["du"])
alpha = 1 - np.exp(-.02 / np.array(N["tau"]))
base = np.array(N["load"]) @ np.array([1., 1j])

def impedance(mode):
    parents = {j:i for i,j,r,x in N["edges"]}
    if mode:
        for old,j,new in N["transfer"]:
            assert parents[j] == old
            parents[j] = new
    paths = np.zeros((37,36))
    for j in range(1,37):
        i = j
        while i:
            if paths[j,i-1]:
                raise ValueError("cycle")
            paths[j,i-1] = 1
            i = parents[i]
    z = np.array([complex(r,x) for _,_,r,x in N["edges"]])
    return (paths*z) @ paths.T

Z = [impedance(i) for i in (0,1)]

def ac(e,q):
    slack,m,p,mode = e
    demand = base * np.r_[0.,np.repeat(m,9)]
    demand[B[::2]] -= p
    demand[B] -= 1j*np.asarray(q)
    v = np.full(37,complex(slack))
    for _ in range(60):
        w = slack - Z[mode] @ (demand/v).conj()
        if np.max(np.abs(w-v)) < 1e-11:
            return np.abs(w)
        v = w
    raise ArithmeticError("AC convergence")

def run(events,step,pace=False):
    u = np.zeros(8)
    q = u.copy()
    a = np.empty((1000,54))
    times = []
    late = []
    j = -1
    start = time.perf_counter()
    for k in range(1000):
        if pace:
            time.sleep(max(0,start+.02*k-time.perf_counter()))
        if j+1<len(events) and events[j+1][0]==k:
            j += 1
            e = events[j][1:]
            cap = S.copy()
            cap[::2] = np.sqrt(S[::2]**2-np.square(e[2]))
            q = np.clip(q,-cap,cap)
        if k%50==0:
            obs = dict(k=k,e=json.loads(json.dumps(e)),v=ac(e,q).tolist(),
                       q=q.tolist(),u_prev=u.tolist(),cap=cap.tolist())
            tic = time.perf_counter()
            cmd = np.array(step(obs),float)
            times.append(time.perf_counter()-tic)
            if (cmd.shape!=(8,) or not np.isfinite(cmd).all() or
                np.any(abs(cmd)>cap+1e-9) or
                np.any(abs(cmd-np.clip(u,-cap,cap))>D+1e-9)):
                raise ValueError(f"invalid command at {k}")
            u = cmd
        q += alpha*(np.clip(u,-cap,cap)-q)
        v = ac(e,q)
        a[k] = np.r_[k,u,q,v]
        if pace:
            late.append(time.perf_counter()-start-.02*(k+1))
    err = abs(a[:,17+T]-1)
    return a,dict(IAE=float(err.sum()*.02),peak=float(err.max()),
        vmin=float(a[:,17:].min()),vmax=float(a[:,17:].max()),
        TV=float(abs(np.diff(a[:,1:9],axis=0,prepend=np.zeros((1,8)))).sum()),
        ms_max=max(times)*1000,ms_p95=float(np.percentile(times,95)*1000),
        n_late=sum(t>1 for t in times),step_miss=sum(t>0 for t in late) if pace else None,
        overrun_ms=max([0]+late)*1000 if pace else None,elapsed_s=time.perf_counter()-start)
