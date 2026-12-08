"""Part D. Run with installed Gymnasium. Outputs are produced by real games only."""
import argparse, csv, json, platform, sys
from collections import Counter
from pathlib import Path
import numpy as np
from learners import Model, MC, TD, Q, END, fixed
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'outputs'
SEEDS=(11,22,33); CHECKPOINTS=(100,1000,10000); LIMIT=100
FIELDS=['seed','game','step','observation','action','reward','next_observation','terminal','cutoff','raw_next_observation']

def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f);w.writerow(fields);w.writerows(rows)

def dump(path,data):
    path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(data,indent=2),encoding='utf-8')

def obs(x): return tuple(map(int,x))

def encode(s): return END if s==END else json.dumps(s,separators=(',',':'))
def decode(s): return END if s==END else tuple(json.loads(s))

def play(env,seed,n,policy,log_path=None,update=None):
    """Reset seed once per run; action RNG is owned by caller. Yield every game."""
    f=None; w=None
    if log_path:
        log_path.parent.mkdir(parents=True,exist_ok=True);f=log_path.open('w',newline='');w=csv.writer(f);w.writerow(FIELDS)
    try:
        for game in range(1,n+1):
            x,_=env.reset(seed=seed if game==1 else None);s=obs(x);episode=[]
            for step in range(1,LIMIT+1):
                a=policy(s);x,r,terminated,truncated,_=env.step(a);r=float(r)
                t=END if terminated else obs(x)
                cutoff=not terminated and (truncated or step==LIMIT)
                episode.append((s,a,r,t))
                if w:w.writerow([seed,game,step,encode(s),a,r,encode(t),int(terminated),int(cutoff),encode(obs(x))])
                # An actual observed transition is valid for Q, even if the
                # external safety cap stops the following experience.
                if update:update(s,a,r,t)
                if terminated or cutoff:break
                s=t
            yield game,episode,bool(terminated),bool(cutoff)
    finally:
        if f:f.close()
        env.close()

def read_games(path):
    episode=[];game=None
    with path.open(newline='') as f:
        for row in csv.DictReader(f):
            g=int(row['game']);assert game is None or g==game;game=g
            episode.append((decode(row['observation']),int(row['action']),float(row['reward']),decode(row['next_observation'])))
            term=bool(int(row['terminal']));cut=bool(int(row['cutoff']))
            if term or cut:
                yield g,episode,term,cut;episode=[];game=None
    assert not episode

def states():
    # Include all potentially observed decision sums (4..21), and also
    # use actual observed states when writing if the installed env differs.
    return {(p,d,u) for p in range(4,22) for d in range(1,11) for u in (0,1)}

def grid(path,all_states,fn):
    for ace in (0,1):
        sums=sorted({s[0] for s in all_states if s[2]==ace})
        write_csv(path.with_name(path.stem+f'_ace{ace}.csv'),['player_sum']+list(range(1,11)),[[p]+[fn((p,d,ace)) for d in range(1,11)] for p in sums])

def fixed_experiment(make,seed,n):
    base=OUT/'fixed'/str(seed); log=base/'games.csv'; cuts=[]
    for _ in play(make(),seed,n,fixed,log):pass
    model,mc,td=Model(),MC(),TD(); complete=0; summaries=[]; examples=[]
    for g,episode,term,cut in read_games(log):
        if cut:cuts.append(g)
        if term:
            complete+=1;mc.observe_game(episode)
            for s,a,r,t in episode:model.observe(s,a,r,t);td.update(s,a,r,t)
        if g not in CHECKPOINTS and g!=n:continue
        v,affected,sweeps,converged,_=model.evaluate(fixed)
        mv=mc.values();all_s=states()|set(v)|set(mv)|set(td.v);folder=base/str(g)
        def fmt(x):return '' if x is None else x
        rows=[[p,d,u,mc.count[s],fmt(v.get(s)),int(s in affected),fmt(mv.get(s)),fmt(td.v.get(s))] for s in sorted(all_s) for p,d,u in [s]]
        write_csv(folder/'values.csv',['player_sum','dealer','usable_ace','visits','model','model_missing_successor_dependency','mc','td'],rows)
        for name,vals in [('model',v),('mc',mv),('td',td.v)]:
            grid(folder/name,all_s,lambda s:fmt(vals.get(s)))
        grid(folder/'visits',all_s,lambda s:mc.count[s]);grid(folder/'model_missing_dependency',all_s,lambda s:int(s in affected) if s in v else '')
        write_csv(folder/'model_transitions.csv',['state','action','next_state','count','pair_count','probability','mean_reward'],[[encode(s),a,encode(t),c,model.pairs[s,a],c/model.pairs[s,a],model.reward[s,a,t]/c] for (s,a,t),c in sorted(model.count.items(),key=lambda x:str(x[0]))])
        write_csv(folder/'pair_coverage.csv',['state','action','count','status'],[[encode(s),a,model.pairs[s,a],'observed' if model.pairs[s,a] else 'unobserved'] for s in sorted(all_s) for a in (0,1)])
        summaries.append(dict(seed=seed,games=g,complete=complete,cutoffs=len(cuts),observed_states=len(v),affected_states=len(affected),sweeps=sweeps,converged=converged))
        print(f'fixed seed={seed}, games={g}, sweeps={sweeps}, converged={converged}',flush=True)
    dump(base/'summary.json',summaries);dump(base/'cutoffs.json',cuts)
    # Select high/low visit states from final checkpoint and compare their
    # actual estimates across checkpoints, with blanks for missing values.
    visited=sorted(mc.count,key=lambda s:(mc.count[s],s));selected=list(dict.fromkeys(visited[:3]+visited[-3:]))
    for cp in summaries:
        g=cp['games']
        with (base/str(g)/'values.csv').open() as f:
            for row in csv.DictReader(f):
                s=tuple(int(row[k]) for k in ['player_sum','dealer','usable_ace'])
                if s in selected:examples.append([seed,g,encode(s),mc.count[s],row['visits'],row['model'],row['mc'],row['td'],row['model_missing_successor_dependency']])
    write_csv(base/'selected_states.csv',['seed','checkpoint','state','final_visits','checkpoint_visits','model','mc','td','model_missing_dependency'],examples)
    return summaries,examples

def outcome(episode,term,cut):
    if cut:return 'cutoffs',None
    assert term
    r=sum(r for _,_,r,_ in episode);return {1:'wins',-1:'losses',0:'draws'}[r],r

def q_train(make,seed,epsilon,n):
    q=Q();rng=np.random.default_rng(seed);base=OUT/'q'/f'eps{epsilon:g}'/str(seed)
    blocks=[];cnt=Counter();block=Counter();cutgames=[];total=0.0
    for g,ep,term,cut in play(make(),seed,n,lambda s:q.act(s,rng,epsilon),update=q.update):
        k,r=outcome(ep,term,cut);cnt[k]+=1;block[k]+=1
        if cut:cutgames.append(g)
        if g%1000==0 or g==n:
            complete=block['wins']+block['losses']+block['draws'];mean=(block['wins']-block['losses'])/complete if complete else ''
            blocks.append([seed,epsilon,g,block['wins'],block['losses'],block['draws'],block['cutoffs'],mean]);block.clear()
    write_csv(base/'training_blocks.csv',['seed','epsilon','end_game','wins','losses','draws','cutoffs','mean_reward'],blocks);dump(base/'cutoffs.json',cutgames)
    all_s=states()|{s for s,a in q.q}
    def policy_label(s):
        x,y=q.get(s,0),q.get(s,1)
        return 'tie' if x==y else 'stick' if x>y else 'hit'
    rows=[[p,d,u,q.get(s,0),q.get(s,1),q.count[s,0],q.count[s,1],policy_label(s)] for s in sorted(all_s) for p,d,u in [s]]
    write_csv(base/'q_values.csv',['player_sum','dealer','usable_ace','q_stick','q_hit','n_stick','n_hit','greedy'],rows)
    for a in (0,1):
        grid(base/f'q_action{a}',all_s,lambda s:q.get(s,a));grid(base/f'visits_action{a}',all_s,lambda s:q.count[s,a])
    grid(base/'policy',all_s,policy_label)
    print(f'Q seed={seed}, epsilon={epsilon}, games={n}, cutoffs={len(cutgames)}',flush=True)
    return q,blocks

def evaluate(make,seed,policy,n):
    counts=Counter();cuts=[]
    for g,ep,term,cut in play(make(),seed,n,policy):
        k,r=outcome(ep,term,cut);counts[k]+=1
        if cut:cuts.append(g)
    complete=counts['wins']+counts['losses']+counts['draws'];return [counts[k] for k in ('wins','losses','draws','cutoffs')]+[(counts['wins']-counts['losses'])/complete if complete else None],cuts

def main():
    import gymnasium as gym
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    p=argparse.ArgumentParser();p.add_argument('--smoke',action='store_true',help='Small test run, separate outputs; not assignment results');args=p.parse_args()
    global OUT
    if args.smoke:OUT=ROOT/'outputs-smoke'
    n_fixed,n_train,n_eval=(100,100,100) if args.smoke else (10000,50000,10000)
    make=lambda:gym.make('Blackjack-v1',natural=False,sab=False)
    dump(OUT/'versions.json',dict(python=platform.python_version(),gymnasium=gym.__version__,numpy=np.__version__,matplotlib=matplotlib.__version__,smoke=args.smoke))
    summaries=[];examples=[];rows=[];curves=[];eval_cuts=[]
    for seed in SEEDS:
        ss,ex=fixed_experiment(make,seed,n_fixed);summaries.extend(ss);examples.extend(ex)
        evseed=seed+1000
        result,cuts=evaluate(make,evseed,fixed,n_eval);rows.append([seed,'baseline',evseed]+result);eval_cuts.append([seed,'baseline',cuts])
        for epsilon in (.2,0.):
            q,blocks=q_train(make,seed,epsilon,n_train);curves.extend(blocks)
            before=(q.q.copy(),q.count.copy());rng=np.random.default_rng(evseed)
            result,cuts=evaluate(make,evseed,lambda s:q.greedy(s,rng),n_eval)
            assert before==(q.q,q.count),'Evaluation modified frozen table'
            rows.append([seed,f'Q eps={epsilon:g}',evseed]+result);eval_cuts.append([seed,f'Q eps={epsilon:g}',cuts])
    write_csv(OUT/'evaluation.csv',['training_seed','policy','evaluation_seed','wins','losses','draws','cutoffs','mean_reward'],rows)
    dump(OUT/'evaluation_cutoffs.json',eval_cuts);dump(OUT/'fixed_summary.json',summaries)
    fig,ax=plt.subplots(figsize=(10,6))
    for seed in SEEDS:
        for eps in (.2,0.):
            selected=[r for r in curves if r[0]==seed and r[1]==eps and r[-1]!='']
            ax.plot([r[2] for r in selected],[r[-1] for r in selected],label=f'seed {seed}, eps={eps:g}')
    ax.set(xlabel='Training games',ylabel='Mean reward in block',title='Q-learning training (not frozen evaluation)');ax.legend();ax.grid(alpha=.3);fig.tight_layout();fig.savefig(OUT/'training_curves.png',dpi=160);plt.close(fig)
    from results import report
    report(OUT,rows,summaries,examples,args.smoke)
    print('Completed:',OUT)
if __name__=='__main__':main()
