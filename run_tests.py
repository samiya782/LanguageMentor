import unittest
import os

# Discover and run all tests in the 'tests' directory
def run_tests():
    loader = unittest.TestLoader()
    suite = loader.discover(start_dir='tests')
    runner = unittest.TextTestRunner()
    runner.run(suite)

if __name__ == '__main__':
    # Add the project root to the Python path to allow imports from 'src'
    import sys
    sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
    run_tests()
