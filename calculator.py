"""Programmer Calculator - supports hex, binary, octal, and decimal operations."""


class Calculator:
    """A programmer calculator supporting multiple number bases and bitwise operations."""
    
    @staticmethod
    def parse(value):
        """
        Parse a number from string in various bases.
        
        Supports:
        - Hexadecimal: 0xABC, 0XABC
        - Binary: 0b1010, 0B1010
        - Octal: 0o777, 0O777
        - Decimal: 123
        
        Args:
            value: String or int to parse
            
        Returns:
            int: Parsed integer value
            
        Raises:
            ValueError: If the input cannot be parsed
        """
        if isinstance(value, int):
            return value
        
        if not isinstance(value, str):
            raise ValueError(f"Cannot parse type {type(value).__name__}")
        
        value = value.strip()
        
        try:
            # Python's int() handles 0x, 0b, 0o prefixes automatically with base 0
            return int(value, 0)
        except ValueError as e:
            raise ValueError(f"Invalid number format: {value}") from e
    
    @staticmethod
    def add(a, b):
        """Add two numbers."""
        return Calculator.parse(a) + Calculator.parse(b)
    
    @staticmethod
    def sub(a, b):
        """Subtract b from a."""
        return Calculator.parse(a) - Calculator.parse(b)
    
    @staticmethod
    def and_(a, b):
        """Bitwise AND operation."""
        return Calculator.parse(a) & Calculator.parse(b)
    
    @staticmethod
    def or_(a, b):
        """Bitwise OR operation."""
        return Calculator.parse(a) | Calculator.parse(b)
    
    @staticmethod
    def xor(a, b):
        """Bitwise XOR operation."""
        return Calculator.parse(a) ^ Calculator.parse(b)
    
    @staticmethod
    def not_(a, bits=32):
        """
        Bitwise NOT operation.
        
        Args:
            a: Number to invert
            bits: Number of bits for the result (default 32)
            
        Returns:
            int: Inverted value within the specified bit width
        """
        value = Calculator.parse(a)
        # Create a mask for the specified number of bits
        mask = (1 << bits) - 1
        # Invert and mask to the bit width
        return ~value & mask
    
    @staticmethod
    def shl(a, shift):
        """
        Shift left operation.
        
        Args:
            a: Number to shift
            shift: Number of positions to shift left
            
        Returns:
            int: Result of left shift
        """
        return Calculator.parse(a) << Calculator.parse(shift)
    
    @staticmethod
    def shr(a, shift):
        """
        Shift right operation.
        
        Args:
            a: Number to shift
            shift: Number of positions to shift right
            
        Returns:
            int: Result of right shift
        """
        return Calculator.parse(a) >> Calculator.parse(shift)
    
    @staticmethod
    def format_hex(value):
        """Format value as hexadecimal string."""
        return hex(value)
    
    @staticmethod
    def format_bin(value):
        """Format value as binary string."""
        return bin(value)
    
    @staticmethod
    def format_oct(value):
        """Format value as octal string."""
        return oct(value)
    
    @staticmethod
    def format_dec(value):
        """Format value as decimal string."""
        return str(value)
