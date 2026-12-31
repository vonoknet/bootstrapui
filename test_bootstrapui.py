# test_bootstrapui.py
"""
Tests for bootstrapui module.
"""

import unittest
from bootstrapui import bootstrapui

class Testbootstrapui(unittest.TestCase):
    """Test cases for bootstrapui class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = bootstrapui()
        self.assertIsInstance(instance, bootstrapui)
        
    def test_run_method(self):
        """Test the run method."""
        instance = bootstrapui()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
