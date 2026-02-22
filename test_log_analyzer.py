import unittest
from app.log_analyzer import analyze_logs

class TestLogAnalyzer(unittest.TestCase):

    def test_error_count(self):
        with open("test.log", "w") as f:
            f.write("ERROR Something failed\n")
            f.write("WARNING Slow response\n")

        result = analyze_logs("test.log")
        self.assertEqual(result["errors"], 1)
        self.assertEqual(result["warnings"], 1)

if __name__ == "__main__":
    unittest.main()