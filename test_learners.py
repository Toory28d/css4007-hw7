import unittest
import tempfile
from pathlib import Path
import numpy as np
from learners import Model, MC, TD, Q, END
import experiment as ex

class FakeEnv:
    """Deterministic interface fixture; NOT a Blackjack simulator."""
    def __init__(self,cut=False):self.cut=cut;self.seeds=[]
    def reset(self,seed=None):self.seeds.append(seed);return (18,6,False),{}
    def step(self,a):return (18,6,False), (0 if self.cut else 1), not self.cut,False,{}
    def close(self):pass

class TestLearners(unittest.TestCase):
    def test_terminal(self):
        td=TD();q=Q();td.v[END]=100;q.q[END,0]=100
        self.assertAlmostEqual(td.update('A',1,-1,END)[-1],-.1)
        self.assertAlmostEqual(q.update('A',1,-1,END)[-1],-.1)
    def test_mc_every_visit(self):
        mc=MC();mc.observe_game([('A',1,0,'A'),('A',0,1,END)])
        self.assertEqual(mc.count['A'],2);self.assertEqual(mc.values()['A'],1)
    def test_model_missing(self):
        m=Model();m.observe('A',1,0,'B');m.observe('B',1,0,'C')
        v,affected,*_=m.evaluate(lambda s:1)
        self.assertEqual(affected,{'A','B'});self.assertNotIn('C',v)
    def test_q_max_includes_unvisited(self):
        q=Q();q.q['B',0]=-.1
        self.assertEqual(q.update('A',1,0,'B')[1],0)
    def test_log_and_cutoff(self):
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'log.csv';env=FakeEnv()
            actual=list(ex.play(env,11,2,lambda s:0,path))
            self.assertEqual(actual,list(ex.read_games(path)))
            self.assertEqual(env.seeds,[11,None]);self.assertEqual(actual[0][1][-1][-1],END)
            result=list(ex.play(FakeEnv(cut=True),11,1,lambda s:1))[0]
            self.assertEqual(len(result[1]),100);self.assertTrue(result[3]);self.assertNotEqual(result[1][-1][-1],END)
            self.assertEqual(ex.outcome(*result[1:]),('cutoffs',None))
    def test_tie_random(self):
        q=Q();rng=np.random.default_rng(11);self.assertEqual({q.act('A',rng,0) for _ in range(100)},{0,1})
if __name__=='__main__':unittest.main()
