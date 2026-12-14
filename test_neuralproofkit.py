# test_neuralproofkit.py
"""
Tests for NeuralProofKit module.
"""

import unittest
from neuralproofkit import NeuralProofKit

class TestNeuralProofKit(unittest.TestCase):
    """Test cases for NeuralProofKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralProofKit()
        self.assertIsInstance(instance, NeuralProofKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralProofKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
