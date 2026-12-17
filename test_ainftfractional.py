# test_ainftfractional.py
"""
Tests for AINFTFractional module.
"""

import unittest
from ainftfractional import AINFTFractional

class TestAINFTFractional(unittest.TestCase):
    """Test cases for AINFTFractional class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AINFTFractional()
        self.assertIsInstance(instance, AINFTFractional)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AINFTFractional()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
