# test_nftquestlab.py
"""
Tests for NFTQuestLab module.
"""

import unittest
from nftquestlab import NFTQuestLab

class TestNFTQuestLab(unittest.TestCase):
    """Test cases for NFTQuestLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTQuestLab()
        self.assertIsInstance(instance, NFTQuestLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTQuestLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
