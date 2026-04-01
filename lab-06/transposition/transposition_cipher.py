import math

class TranspositionCipher:
    def __init__(self, key):
        self.key = key
    
    def encrypt(self, message):
        """Mã hoá thông điệp sử dụng Transposition Cipher"""
        ciphertext = [''] * self.key
        
        for col in range(self.key):
            pointer = col
            while pointer < len(message):
                ciphertext[col] += message[pointer]
                pointer += self.key
        
        return ''.join(ciphertext)
    
    def decrypt(self, ciphertext):
        """Giải mã thông điệp sử dụng Transposition Cipher"""
        num_columns = math.ceil(len(ciphertext) / self.key)
        num_rows = self.key
        num_shaded_boxes = (num_columns * num_rows) - len(ciphertext)
        
        plaintext = [''] * num_columns
        
        col = 0
        row = 0
        
        for symbol in ciphertext:
            plaintext[col] += symbol
            col += 1
            
            if (col == num_columns) or (col == num_columns - 1 and row >= num_rows - num_shaded_boxes):
                col = 0
                row += 1
        
        return ''.join(plaintext)