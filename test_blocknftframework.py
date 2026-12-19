# test_blocknftframework.py
"""
Tests for BlockNFTFramework module.
"""

import unittest
from blocknftframework import BlockNFTFramework

class TestBlockNFTFramework(unittest.TestCase):
    """Test cases for BlockNFTFramework class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTFramework()
        self.assertIsInstance(instance, BlockNFTFramework)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTFramework()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
