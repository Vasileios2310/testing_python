import sys
import unittest
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
print(str(Path(__file__).resolve().parent.parent))

#C:\Users\billk\OneDrive\Desktop\test_python_project\testing\tests\tests.py

from app import point as p 


class TestApp(unittest.TestCase):
    def test(self):
        p1 = p.Point(1, 4)
        p2 = p.Point(3, 7)
        p3 = p.Point(5, 9)
        
        expected_result = p.Point(4 , 11)
        
        self.assertEqual(p1 + p2 , expected_result)


  
    
if __name__ == '__main__':
    unittest.main() 