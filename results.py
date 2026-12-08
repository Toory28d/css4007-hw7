"""Generate interpretation from actual collected results, without invented numbers."""
from collections import defaultdict

def report(out,rows,summaries,examples,smoke):
    lines=['# Part D — Simulation results','',('SMOKE TEST ONLY — not full assignment.' if smoke else 'Full configured experiment.'),'','## Frozen evaluation','','| Training seed | Policy | Evaluation seed | Wins | Losses | Draws | Cut-offs | Mean reward |','|---|---|---|---|---|---|---|---|']
    for row in rows:lines.append('| '+' | '.join(str(x) for x in row)+' |')
    groups=defaultdict(list);baseline={r[0]:r[-1] for r in rows if r[1]=='baseline'}
    for r in rows:
        if r[-1] is not None:groups[r[1]].append(r[-1])
    lines+=['','All means exclude cut-offs; each completed game contributes +1, -1 or 0.','']
    for name,values in groups.items():lines.append(f'- {name}: average of {len(values)} available seed means = {sum(values)/len(values):.6f}.')
    for r in rows:
        if r[1]!='baseline' and r[-1] is not None and baseline[r[0]] is not None:
            diff=r[-1]-baseline[r[0]];lines.append(f'- Seed {r[0]} {r[1]} vs baseline: {diff:+.6f} ({"improved" if diff>0 else "worse" if diff<0 else "equal"}).')
    lines+=['','## Fixed-policy convergence and coverage','','|Seed|Games|Complete|Cut-offs|Observed states|Missing successor dependency|Sweeps|Converged|','|---|---|---|---|---|---|---|---|']
    for s in summaries:lines.append('| '+' | '.join(str(s[k]) for k in ['seed','games','complete','cutoffs','observed_states','affected_states','sweeps','converged'])+' |')
    lines+=['','## Frequently and rarely visited examples','','Selected by final visit frequency, not by outcome. Blank = no estimate. A dependency flag means zero was used provisionally for an unknown model successor.','','|Seed|Checkpoint|State|Final visits|Visits now|Model|MC|TD|Missing dependency|','|---|---|---|---|---|---|---|---|---|']
    for r in examples:lines.append('| '+' | '.join(str(x) for x in r)+' |')
    lines+=['','## Changes across checkpoints','']
    trajectories=defaultdict(list)
    for r in examples:trajectories[r[0],r[2]].append(r)
    for (seed,state),rs in trajectories.items():
        first,last=rs[0],rs[-1];parts=[]
        for i,name in [(5,'model'),(6,'MC'),(7,'TD')]:
            if first[i]=='' and last[i]!='':parts.append(f'{name} acquired estimate {float(last[i]):.4f}')
            elif first[i]!='' and last[i]!='':parts.append(f'{name} {float(first[i]):.4f} → {float(last[i]):.4f}')
        lines.append(f'- Seed {seed}, {state}: visits {first[4]} → {last[4]}; '+('; '.join(parts) or 'no comparable estimates')+'.')
    lines+=['','## Interpretation','Model-based learning estimates transition frequencies and mean rewards, then solves the empirical fixed-policy Bellman equations. MC averages observed full returns; TD uses observed one-step rewards and bootstraps with constant learning rate. MC and model can agree when complete trajectories cover the same empirical transitions, while TD remains sensitive to ordering and recent samples. More visits generally reduce sampling uncertainty, but do not guarantee monotonic improvement. Rare states and unobserved actions have poor coverage. Q-learning learns action values; its greedy policy may differ from the fixed policy. Epsilon 0 still has random greedy ties, and can get stuck with poorly explored actions. Initial zeros are not observed estimates (see action counts). An ace permits some hits without busting because its value can fall from 11 to 1. Terminal targets contain only reward. No learner reads hidden cards.','', 'Training curves are from exploratory training, not frozen evaluation. Paired environment seeds do not guarantee identical card trajectories when policies choose different actions. All seeds are shown above; finite experience and constant alpha do not guarantee an improvement.','', 'Cut-offs, if any, are listed in JSON files. Fixed-policy incomplete games are excluded from all three estimates; Q uses observed transitions before the cap without treating it as terminal. Cut-offs are excluded from win/loss/draw and mean reward. Investigate any listed game using its seed and game index.']
    (out/'part-d-results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
