"""Unit tests for the programmer calculator."""

import unittest
from calculator import Calculator


class TestCalculatorParsing(unittest.TestCase):
    """Test number parsing in different bases."""
    
    def test_parse_decimal(self):
        """Test decimal number parsing."""
        self.assertEqual(Calculator.parse("42"), 42)
        self.assertEqual(Calculator.parse("0"), 0)
        self.assertEqual(Calculator.parse("123456"), 123456)
    
    def test_parse_hexadecimal(self):
        """Test hexadecimal number parsing."""
        self.assertEqual(Calculator.parse("0x10"), 16)
        self.assertEqual(Calculator.parse("0xFF"), 255)
        self.assertEqual(Calculator.parse("0xABC"), 2748)
        self.assertEqual(Calculator.parse("0XDEF"), 3567)
    
    def test_parse_binary(self):
        """Test binary number parsing."""
        self.assertEqual(Calculator.parse("0b1010"), 10)
        self.assertEqual(Calculator.parse("0B1111"), 15)
        self.assertEqual(Calculator.parse("0b11111111"), 255)
    
    def test_parse_octal(self):
        """Test octal number parsing."""
        self.assertEqual(Calculator.parse("0o10"), 8)
        self.assertEqual(Calculator.parse("0O777"), 511)
        self.assertEqual(Calculator.parse("0o644"), 420)
    
    def test_parse_integer_passthrough(self):
        """Test that integers are passed through unchanged."""
        self.assertEqual(Calculator.parse(42), 42)
        self.assertEqual(Calculator.parse(0), 0)
    
    def test_parse_invalid(self):
        """Test parsing invalid input raises ValueError."""
        with self.assertRaises(ValueError):
            Calculator.parse("invalid")
        with self.assertRaises(ValueError):
            Calculator.parse("0xGGG")
        with self.assertRaises(ValueError):
            Calculator.parse([])


class TestCalculatorArithmetic(unittest.TestCase):
    """Test arithmetic operations."""
    
    def test_add_decimal(self):
        """Test addition with decimal numbers."""
        self.assertEqual(Calculator.add(10, 20), 30)
        self.assertEqual(Calculator.add(0, 5), 5)
        self.assertEqual(Calculator.add(-5, 10), 5)
    
    def test_add_hex(self):
        """Test addition with hexadecimal numbers."""
        self.assertEqual(Calculator.add("0x10", "0x20"), 48)
        self.assertEqual(Calculator.add("0xFF", 1), 256)
    
    def test_add_binary(self):
        """Test addition with binary numbers."""
        self.assertEqual(Calculator.add("0b1010", "0b0101"), 15)
        self.assertEqual(Calculator.add("0b1111", "0b0001"), 16)
    
    def test_add_mixed_bases(self):
        """Test addition with mixed number bases."""
        self.assertEqual(Calculator.add("0x10", "0b1000"), 24)
        self.assertEqual(Calculator.add("0o10", 10), 18)
    
    def test_sub_decimal(self):
        """Test subtraction with decimal numbers."""
        self.assertEqual(Calculator.sub(20, 10), 10)
        self.assertEqual(Calculator.sub(5, 5), 0)
        self.assertEqual(Calculator.sub(10, 20), -10)
    
    def test_sub_hex(self):
        """Test subtraction with hexadecimal numbers."""
        self.assertEqual(Calculator.sub("0xFF", "0x0F"), 240)
        self.assertEqual(Calculator.sub("0x100", 1), 255)
    
    def test_sub_mixed_bases(self):
        """Test subtraction with mixed number bases."""
        self.assertEqual(Calculator.sub("0x20", "0b10000"), 16)


class TestCalculatorBitwiseOperations(unittest.TestCase):
    """Test bitwise operations."""
    
    def test_and_operation(self):
        """Test bitwise AND operation."""
        self.assertEqual(Calculator.and_(0b1100, 0b1010), 0b1000)
        self.assertEqual(Calculator.and_("0xFF", "0x0F"), 0x0F)
        self.assertEqual(Calculator.and_(255, 128), 128)
    
    def test_or_operation(self):
        """Test bitwise OR operation."""
        self.assertEqual(Calculator.or_(0b1100, 0b1010), 0b1110)
        self.assertEqual(Calculator.or_("0xF0", "0x0F"), 0xFF)
        self.assertEqual(Calculator.or_(0, 255), 255)
    
    def test_xor_operation(self):
        """Test bitwise XOR operation."""
        self.assertEqual(Calculator.xor(0b1100, 0b1010), 0b0110)
        self.assertEqual(Calculator.xor("0xFF", "0xFF"), 0)
        self.assertEqual(Calculator.xor(0xAA, 0x55), 0xFF)
    
    def test_not_operation_default(self):
        """Test bitwise NOT operation with default 32 bits."""
        self.assertEqual(Calculator.not_(0), 0xFFFFFFFF)
        self.assertEqual(Calculator.not_(0xFFFFFFFF), 0)
        self.assertEqual(Calculator.not_("0b1010", 4), 0b0101)
    
    def test_not_operation_custom_bits(self):
        """Test bitwise NOT operation with custom bit width."""
        self.assertEqual(Calculator.not_(0, bits=8), 0xFF)
        self.assertEqual(Calculator.not_(0, bits=16), 0xFFFF)
        self.assertEqual(Calculator.not_(0xFF, bits=8), 0)
    
    def test_shl_operation(self):
        """Test shift left operation."""
        self.assertEqual(Calculator.shl(1, 4), 16)
        self.assertEqual(Calculator.shl("0b0001", 3), 8)
        self.assertEqual(Calculator.shl("0x01", 8), 256)
    
    def test_shr_operation(self):
        """Test shift right operation."""
        self.assertEqual(Calculator.shr(16, 4), 1)
        self.assertEqual(Calculator.shr("0b1000", 3), 1)
        self.assertEqual(Calculator.shr("0xFF", 4), 0x0F)


class TestCalculatorFormatting(unittest.TestCase):
    """Test number formatting output."""
    
    def test_format_hex(self):
        """Test hexadecimal formatting."""
        self.assertEqual(Calculator.format_hex(255), "0xff")
        self.assertEqual(Calculator.format_hex(16), "0x10")
    
    def test_format_bin(self):
        """Test binary formatting."""
        self.assertEqual(Calculator.format_bin(10), "0b1010")
        self.assertEqual(Calculator.format_bin(255), "0b11111111")
    
    def test_format_oct(self):
        """Test octal formatting."""
        self.assertEqual(Calculator.format_oct(8), "0o10")
        self.assertEqual(Calculator.format_oct(511), "0o777")
    
    def test_format_dec(self):
        """Test decimal formatting."""
        self.assertEqual(Calculator.format_dec(42), "42")
        self.assertEqual(Calculator.format_dec(0), "0")


class TestCalculatorComplexOperations(unittest.TestCase):
    """Test complex operation chains."""
    
    def test_chained_operations(self):
        """Test chaining multiple operations."""
        # (10 + 5) & 0xFF
        result = Calculator.and_(Calculator.add(10, 5), 0xFF)
        self.assertEqual(result, 15)
        
        # (0xFF << 8) | 0xAA
        result = Calculator.or_(Calculator.shl(0xFF, 8), 0xAA)
        self.assertEqual(result, 0xFFAA)
    
    def test_all_bases_in_one_expression(self):
        """Test expression using all supported bases."""
        # hex + binary - octal + decimal
        result = Calculator.add("0x10", "0b1000")  # 16 + 8 = 24
        result = Calculator.sub(result, "0o10")     # 24 - 8 = 16
        result = Calculator.add(result, 4)          # 16 + 4 = 20
        self.assertEqual(result, 20)


if __name__ == "__main__":
    unittest.main()
