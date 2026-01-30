import unittest
from string_utils import StringUtils  

class TestStringUtils(unittest.TestCase):
    def setUp(self):
        self.utils = StringUtils()

    # Тесты для метода capitalize
    def test_capitalize_positive(self):
        self.assertEqual(self.utils.capitalize("skypro"), "Skypro")
        self.assertEqual(self.utils.capitalize("hello"), "Hello")
    
    def test_capitalize_empty(self):
        self.assertEqual(self.utils.capitalize(""), "")
    
    def test_capitalize_one_char(self):
        self.assertEqual(self.utils.capitalize("a"), "A")
    
    # Тесты для метода trim
    def test_trim_with_spaces(self):
        self.assertEqual(self.utils.trim("   skypro"), "skypro")
        self.assertEqual(self.utils.trim("      test string"), "test string")
    
    def test_trim_no_spaces(self):
        self.assertEqual(self.utils.trim("noSpaces"), "noSpaces")
    
    def test_trim_only_spaces(self):
        self.assertEqual(self.utils.trim("     "), "")
    
    def test_trim_empty_string(self):
        self.assertEqual(self.utils.trim(""), "")
    
    # Тесты для метода contains
    def test_contains_found(self):
        self.assertTrue(self.utils.contains("SkyPro", "S"))
        self.assertTrue(self.utils.contains("SkyPro", "k"))
        self.assertTrue(self.utils.contains("SkyPro", "P"))
        
    def test_contains_not_found(self):
        self.assertFalse(self.utils.contains("SkyPro", "U"))
        self.assertFalse(self.utils.contains("SkyPro", "x"))
        self.assertFalse(self.utils.contains("", "a"))
    
    def test_contains_empty_string(self):
        self.assertFalse(self.utils.contains("", "a"))
    
    # Тесты для метода delete_symbol
    def test_delete_symbol_single(self):
        self.assertEqual(self.utils.delete_symbol("SkyPro", "k"), "SyPro")
        self.assertEqual(self.utils.delete_symbol("SkyPro", "Pro"), "Sky")
    
    def test_delete_symbol_not_found(self):
        self.assertEqual(self.utils.delete_symbol("SkyPro", "x"), "SkyPro")
        self.assertEqual(self.utils.delete_symbol("SkyPro", "z"), "SkyPro")
    
    def test_delete_symbol_empty_string(self):
        self.assertEqual(self.utils.delete_symbol("", "a"), "")

    def test_delete_symbol_symbol_in_multiple_positions(self):
        self.assertEqual(self.utils.delete_symbol("kik", "k"), "i")
        self.assertEqual(self.utils.delete_symbol("abccba", "b"), "acca") 
    
        # Проверка, что все вхождения удалены
        self.assertEqual(self.utils.delete_symbol("banana", "a"), "bnn")
        
if __name__ == '__main__':
    unittest.main()