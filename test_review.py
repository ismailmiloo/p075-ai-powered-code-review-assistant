import unittest,json
from pathlib import Path
class ReviewContract(unittest.TestCase):
    def test_seeded_findings_have_exact_spans_and_safe_controls(self):
        from source_review import review
        p=Path(__file__).parent/'review-source.txt'
        findings=review(p.read_text())
        expected=[('dynamic-eval',3,3),('shell-true',7,7),('sql-interpolation',10,10)]
        self.assertEqual([(f['rule'],f['line_start'],f['line_end']) for f in findings],expected)
        text=p.read_text()
        for f in findings:self.assertEqual(text.encode()[f['byte_start']:f['byte_end']].decode(),f['span'])
        self.assertEqual(review('text = "eval(user_input)"\n# subprocess.run(user, shell=True)\n'),[])

if __name__=='__main__':unittest.main(verbosity=2)
