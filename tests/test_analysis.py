import sys
import unittest
import tempfile
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from analyze import analyze, wilson

class AnalysisTests(unittest.TestCase):
    def test_known_rates_and_bucket_boundaries(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'sample.csv'
            p.write_text('contact;campaign;y;duration\ncellular;1;yes;10\nunknown;2;no;0\ntelephone;3;no;20\ncellular;4;yes;30\ncellular;5;no;20\nunknown;6;no;2\n',encoding='utf-8')
            r=analyze(p)
            self.assertEqual((r['records'],r['subscribed'],r['rate']),(6,2,33.33))
            self.assertEqual([x['records'] for x in r['attempts']],[1,1,1,2,1])
            self.assertEqual(r['quality']['unknown_fields']['contact'],2)
    def test_invalid_label_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'bad.csv'; p.write_text('contact;campaign;y;duration\ncellular;1;maybe;0\n')
            with self.assertRaises(ValueError): analyze(p)
    def test_public_dataset_totals_reconcile(self):
        r=analyze()
        self.assertEqual(r['records'],45211)
        self.assertEqual(r['subscribed'],5289)
        for key in ['channels','attempts']:
            self.assertEqual(sum(x['records'] for x in r[key]),r['records'])
            self.assertEqual(sum(x['subscribed'] for x in r[key]),r['subscribed'])
    def test_wilson_edges(self):
        self.assertEqual(wilson(0,0),[0,0])
        self.assertTrue(0<=wilson(0,10)[0]<=wilson(0,10)[1]<100)
        self.assertTrue(0<wilson(10,10)[0]<=wilson(10,10)[1]<=100)

if __name__=='__main__': unittest.main()
