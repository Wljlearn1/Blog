"""Public development replay. Run in this directory."""
import csv
import importlib.util
import sys
from plant import *

def local(obs):
    c = np.array(obs['cap'])
    u = np.clip(obs['u_prev'], -c, c)
    delta = 2.5*(1-np.asarray(obs['v'])[B])
    return np.clip(u+np.clip(delta,-D,D),-c,c)

def load_step(path):
    spec = importlib.util.spec_from_file_location('controller',path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.step

header = ['case','k']+[f'{prefix}{i}' for prefix in ('u','q') for i in B]+[f'v{i}' for i in range(37)]
if __name__ == '__main__':
    data = {}
    pace = '--pace' in sys.argv
    path = next((arg for arg in sys.argv[1:] if arg!='--pace'),None)
    stem = '' if path else 'baseline_'
    with open(stem+'trace.csv','w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        for name,e in read('events.json').items():
            z = run(e,lambda o:[0.]*8)[1]['IAE']
            b = run(e,local)[1]['IAE']
            a,m = run(e,load_step(path) if path else local,pace)
            writer.writerows([name,int(row[0]),*row[1:]] for row in a)
            data[name] = dict(**m,IAE0=z,IAE_local=b,R=1-m['IAE']/z,G=1-m['IAE']/b,pace=pace)
            print(name,data[name])
    Path(stem+'metrics.json').write_text(json.dumps(data,indent=2))
