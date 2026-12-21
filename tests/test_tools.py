import unittest
from tools.routine_audit import audit
from tools.context_pack import pack

class ToolsTest(unittest.TestCase):
    def test_audit(self):
        result=audit([{"name":"A","runs":"2","usage":"3"},{"name":"B","runs":"1","usage":"1"}])
        self.assertEqual(result[0],("A",2,3.0,75.0))
    def test_empty(self):
        self.assertEqual(audit([]),[])
    def test_negative(self):
        with self.assertRaises(ValueError):
            audit([{"name":"A","runs":"1","usage":"-1"}])
    def test_pack(self):
        self.assertIn("## Objective\nTest",pack({"objective":"Test"}))

if __name__=="__main__":
    unittest.main()
