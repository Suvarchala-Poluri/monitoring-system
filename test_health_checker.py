import unittest
from app.health_checker import system_health

class TestHealthChecker(unittest.TestCase):

    def test_unhealthy(self):
        metrics = {"errors": 10, "warnings": 0}
        self.assertEqual(system_health(metrics), "UNHEALTHY")

    def test_healthy(self):
        metrics = {"errors": 0, "warnings": 1}
        self.assertEqual(system_health(metrics), "HEALTHY")

if __name__ == "__main__":
    unittest.main()