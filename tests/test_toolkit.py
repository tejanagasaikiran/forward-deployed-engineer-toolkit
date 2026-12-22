import sys, unittest
sys.path.insert(0,"src")
from toolkit import validate_rows, readiness_score, value_estimate
class TestToolkit(unittest.TestCase):
    def test_validation(self):
        rows=[{"customer_id":"1","name":"A","email":"bad","status":"active"},{"customer_id":"1","name":"","email":"a@b.com","status":""}]
        self.assertGreaterEqual(len(validate_rows(rows)),3)
    def test_score(self): self.assertEqual(readiness_score({"data":True,"access":True}),50)
    def test_value(self): self.assertEqual(value_estimate(10,60),520.0)
if __name__=="__main__": unittest.main()
