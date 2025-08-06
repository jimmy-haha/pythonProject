import unittest
from activities import eat, nap


class ActivityTests(unittest.TestCase):
    def test_eat_healthy(self):
        self.assertEqual(eat("broccoli", True), "I'm eating broccoli, because my body is a temp")
        
    def test_eat_unhealthy(self):
        self.assertEqual(eat("pizza", False), "I'm eating pizza, because YOLO!")
        
    
        
        
if __name__ == "__main__":
    unittest.main()