import csv, json
from pathlib import Path
from collections import defaultdict
from learners import Model, MC, TD, Q, fixed
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs/paper-replay'

def run():
    OUT.mkdir(parents=True,exist_ok=True)
    states={r['label']:(int(r['player_sum']),int(r['dealer_showing']),int(r['usable_ace'])) for r in csv.DictReader((ROOT/'data/states.csv').open())}
    games=defaultdict(list)
    for row in csv.DictReader((ROOT/'data/paper-games.csv').open()):
        t=row['next_state']; assert (t=='END')==(row['terminated']=='true')
        games[int(row['game'])].append((row['state'],int(row['action']),int(row['reward']),t))
    m,mc,td,q=Model(),MC(),TD(),Q(); lines=[]; comparisons=[]
    def compare(method,state,stage,paper,program):
        comparisons.append([method,state,stage,paper,program,program-paper,'match' if abs(program-paper)<1e-12 else 'investigate'])
    expected_model={('A',1,'B'):(2,3,2/3,0),('A',1,'END'):(1,3,1/3,-1),('B',0,'END'):(2,2,1,0),('C',1,'D'):(1,1,1,0),('D',1,'E'):(1,1,1,0),('E',0,'END'):(1,1,1,0)}
    returns_expected=[[1,1],[-1],[0,0,0],[-1,-1]]
    for g,episode in games.items():
        for s,a,r,t in episode: m.observe(s,a,r,t)
        for i,(s,ret) in enumerate(mc.observe_game(episode)):
            lines.append(f'MC game {g} step {i+1}: {s} return={ret}'); compare('MC',s,f'game {g} step {i+1} return',returns_expected[g-1][i],ret)
    for (s,a,t),n in m.count.items():
        vals=(n,m.pairs[s,a],n/m.pairs[s,a],m.reward[s,a,t]/n)
        lines.append(f'Model {s},{a},{t}: count,pair count,P,R={vals}')
        for field,paper,actual in zip(['count','pair count','P','R'],expected_model[s,a,t],vals): compare('Model',f'{s},{a},{t}',field,paper,actual)
    for s in states:
        for a in (0,1):
            if (s,a) not in m.pairs: lines.append(f'Model {s},{a}: UNOBSERVED')
    _,_,_,_,history=m.evaluate(lambda s:fixed(states[s]),max_sweeps=2,exact=True)
    for i,v in enumerate(history,1):
        lines.append(f'Model V{i}: {v}')
        for s in states: compare('Model',s,f'sweep {i}',-1/3 if s=='A' else 0,v[s])
    for s in states:
        lines.append(f'MC {s}: count={mc.count[s]}, value={mc.values()[s]}')
        compare('MC',s,'count',{'A':3,'B':2}.get(s,1),mc.count[s]);compare('MC',s,'mean',-1/3 if s=='A' else 0,mc.values()[s])
    td_manual=[(0,0,0,0),(0,0,1,.1),(0,0,-1,-.1),(0,0,0,0),(0,0,0,0),(0,0,0,0),(-.1,.1,.1,-.08),(.1,0,-1,-.01),(-.08,-.01,-.01,-.073),(-.01,0,1,.091),(-.073,0,-1,-.1657),(0,0,0,0),(0,0,0,0),(0,0,0,0),(-.1657,.091,.091,-.14003),(.091,0,-1,-.0181)]
    q_manual=td_manual[:8]+[(-.08,0,0,-.072),(-.01,0,1,.091),(-.072,0,-1,-.1648),(0,0,0,0),(0,0,0,0),(0,0,0,0),(-.1648,.091,.091,-.13922),(.091,0,-1,-.0181)]
    for method,learner,expected in [('TD',td,td_manual),('Q',q,q_manual)]:
        j=0
        for p in (1,2):
            for g,episode in games.items():
                for i,(s,a,r,t) in enumerate(episode,1):
                    result=learner.update(s,a,r,t); stage=f'pass {p} game {g} step {i}'; label=s if method=='TD' else f'{s},{a}'
                    lines.append(f'{method} {stage} {label}: reward={r}, old,next,target,new={result}')
                    for field,paper,actual in zip(['old','successor','target','new'],expected[j],result): compare(method,label,f'{stage} {field}',paper,actual)
                    j+=1
            if method=='TD':
                for s in states: compare(method,s,f'pass {p} final',({'A':-.08,'B':-.01} if p==1 else {'A':-.14003,'B':-.0181}).get(s,0),td.v[s])
                lines.append(f'TD final pass {p}: {td.v}')
            else:
                for s in states:
                    vals=[q.get(s,a) for a in (0,1)]
                    lines.append(f'Q final pass {p} {s}: stick={vals[0]}, hit={vals[1]}, greedy={"tie" if vals[0]==vals[1] else "stick" if vals[0]>vals[1] else "hit"}')
                    for a in (0,1): compare(method,f'{s},{a}',f'pass {p} final',({('A',1):-.08,('B',0):-.01} if p==1 else {('A',1):-.13922,('B',0):-.0181}).get((s,a),0),vals[a])
    with (OUT/'comparison.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['method','state/action','stage','paper','program','difference','explanation']);w.writerows(comparisons)
    bad=sum(abs(r[5])>=1e-12 for r in comparisons); lines.append(f'Comparisons: {len(comparisons)}; mismatches (tolerance 1e-12): {bad}')
    (OUT/'replay.txt').write_text('\n'.join(lines)+'\n');print('\n'.join(lines));assert not bad
if __name__=='__main__':run()
