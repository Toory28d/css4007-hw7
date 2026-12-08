"""Tabular RL; no access to environment internals. Transition=(s,a,r,next_s)."""
from collections import Counter, defaultdict
ALPHA = 0.1
END = 'END'

def fixed(s):
    return int(s[0] < 20)

class Model:
    def __init__(self):
        self.count = Counter()
        self.reward = defaultdict(float)
        self.pairs = Counter()
    def observe(self, s,a,r,t):
        self.count[s,a,t] += 1
        self.reward[s,a,t] += r
        self.pairs[s,a] += 1
    def evaluate(self, policy, tolerance=1e-6, max_sweeps=10000, exact=False):
        # Only visited policy pairs have estimates; unknown successor values
        # use zero provisionally, with transitive dependency flagged separately.
        edges = defaultdict(list)
        for (s,a,t),n in self.count.items():
            if a == policy(s):
                edges[s].append((t,n/self.pairs[s,a],self.reward[s,a,t]/n))
        values = dict.fromkeys(edges,0.0)
        affected = {s for s,es in edges.items() if any(t != END and t not in edges for t,p,r in es)}
        while True:
            extra = {s for s,es in edges.items() if any(t in affected for t,p,r in es)} - affected
            if not extra: break
            affected.update(extra)
        history = []
        converged = False
        for _ in range(max_sweeps):
            new = {s:sum(p*(r+values.get(t,0.0)) for t,p,r in es) for s,es in edges.items()}
            delta = max((abs(new[s]-values[s]) for s in new),default=0.0)
            values = new
            if exact: history.append(values.copy())
            if delta <= tolerance:
                converged = True
                if not exact: break
        return values, affected, _+1, converged if exact else delta <= tolerance, history

class MC:
    def __init__(self):
        self.count = Counter(); self.total = defaultdict(float)
    def observe_game(self, game):
        g=0.0; returns=[]
        for s,a,r,t in reversed(game):
            g += r; self.count[s] += 1; self.total[s] += g; returns.append((s,g))
        return list(reversed(returns))
    def values(self):
        return {s:self.total[s]/n for s,n in self.count.items()}

class TD:
    def __init__(self):
        self.v={}; self.count=Counter()
    def update(self,s,a,r,t):
        old=self.v.get(s,0.0); nxt=self.v.get(t,0.0) if t != END else 0.0
        target=r+nxt; new=old+ALPHA*(target-old)
        self.v[s]=new; self.count[s]+=1
        return old,nxt,target,new

class Q:
    def __init__(self):
        self.q={}; self.count=Counter()
    def get(self,s,a): return self.q.get((s,a),0.0)
    def greedy(self,s,rng):
        a,b=self.get(s,0),self.get(s,1)
        return int(rng.integers(2)) if a==b else int(b>a)
    def act(self,s,rng,epsilon):
        if epsilon>0 and rng.random()<epsilon: return int(rng.integers(2))
        return self.greedy(s,rng)
    def update(self,s,a,r,t):
        old=self.get(s,a); nxt=max(self.get(t,0),self.get(t,1)) if t != END else 0.0
        target=r+nxt; new=old+ALPHA*(target-old)
        self.q[s,a]=new; self.count[s,a]+=1
        return old,nxt,target,new
