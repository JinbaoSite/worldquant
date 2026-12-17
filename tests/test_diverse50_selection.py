import unittest
from unittest.mock import patch
import numpy as np
from worldquant.diverse50_common import select_sharpe

def entry(aid,sharpe,fitness=1.5,active_corr=.2):
    return {'alpha':{'id':aid,'is':{'sharpe':sharpe,'fitness':fitness}},'active_correlation':{'max_abs_correlation':active_corr,'comparisons':[{'id':'active','correlation':active_corr,'intervals':200}]}}

class SharpeSelectionTests(unittest.TestCase):
    def test_sharpe_beats_fitness_and_input_order(self):
        s=dict(enumerate(np.arange(200,dtype=float)))
        for ids in [('weak','best'),('best','weak')]:
            es={k:entry(k,3 if k=='best' else 2,1.2 if k=='best' else 5) for k in ids}
            keep,d,_=select_sharpe(es,{k:s for k in ids})
            self.assertEqual(keep,['best']);self.assertEqual(d['weak']['conflicts'][0]['id'],'best')
    def test_rejected_middle_does_not_eliminate_independent_third(self):
        # Exact correlation chain: A-B=.8, B-C=.8, A-C=.4.
        n=240;x=np.arange(n);q=np.array([np.cos(2*np.pi*x/n),np.sin(2*np.pi*x/n),np.cos(4*np.pi*x/n)])
        cov=np.array([[1,.8,.4],[.8,1,.8],[.4,.8,1]])
        values=np.linalg.cholesky(cov)@q
        series={k:dict(enumerate(v)) for k,v in zip('abc',values)}
        keep,d,_=select_sharpe({k:entry(k,s) for k,s in zip('abc',[3,2.5,2])},series)
        self.assertEqual(keep,['a','c']);self.assertEqual(d['b']['result'],'rejected_pair')
    def test_inverse_exposure_is_a_conflict(self):
        s=dict(enumerate(np.arange(200,dtype=float)))
        keep,d,_=select_sharpe({'a':entry('a',3),'b':entry('b',2)},{'a':s,'b':{k:-v for k,v in s.items()}})
        self.assertEqual(keep,['a']);self.assertLess(d['b']['conflicts'][0]['correlation'],-.99)
    def test_active_gate_is_strict_but_peer_equality_allowed(self):
        with patch('worldquant.diverse50_common.pearson',return_value={'correlation':.7,'intervals':200}):
            keep,d,_=select_sharpe({'a':entry('a',3),'b':entry('b',2),'c':entry('c',4,active_corr=.7)},{'a':{},'b':{},'c':{}})
            self.assertEqual(keep,['a','b']);self.assertEqual(d['c']['result'],'rejected_active')
    def test_ties_use_fitness_then_id(self):
        s=dict(enumerate(np.arange(200,dtype=float)))
        keep,_,_=select_sharpe({'b':entry('b',3,2),'a':entry('a',3,2),'c':entry('c',3,1)},{k:s for k in 'abc'})
        self.assertEqual(keep,['a'])

if __name__=='__main__':unittest.main()
