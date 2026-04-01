from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

class ECCCipher:
    def __init__(self):
        self.private_key = None
        self.public_key = None
        self.shared_key = None
    
    def generate_keys(self):
        """Tạo cặp khóa ECC"""
        self.private_key = ec.generate_private_key(ec.SECP256R1(), default_backend())
        self.public_key = self.private_key.public_key()
        return self.public_key
    
    def get_public_key_pem(self):
        """Xuất khóa công khai dạng PEM"""
        if self.public_key:
            return self.public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo
            ).decode('utf-8')
        return None
    
    def load_public_key(self, public_key_pem):
        """Nạp khóa công khai từ PEM"""
        self.public_key = serialization.load_pem_public_key(
            public_key_pem.encode('utf-8'),
            backend=default_backend()
        )
    
    def derive_shared_key(self, peer_public_key):
        """Tạo khóa chung từ khóa riêng và khóa công khai của đối tác"""
        self.shared_key = self.private_key.exchange(ec.ECDH(), peer_public_key)
        
        # Derive key cho AES
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'ecc encryption',
            backend=default_backend()
        ).derive(self.shared_key)
        
        return derived_key
    
    def encrypt(self, plaintext, peer_public_key=None):
        """Mã hoá thông điệp sử dụng ECC + AES"""
        if not self.private_key:
            self.generate_keys()
        
        if peer_public_key:
            shared_key = self.derive_shared_key(peer_public_key)
        else:
            # Tự mã hoá với khóa của chính mình
            shared_key = self.derive_shared_key(self.public_key)
        
        # Tạo IV ngẫu nhiên
        iv = os.urandom(16)
        
        # Mã hoá bằng AES
        cipher = Cipher(algorithms.AES(shared_key), modes.CFB(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(plaintext.encode('utf-8')) + encryptor.finalize()
        
        return {
            'ciphertext': ciphertext.hex(),
            'iv': iv.hex(),
            'public_key': self.get_public_key_pem()
        }
    
    def decrypt(self, ciphertext_hex, iv_hex, peer_public_key, own_private_key=None):
        """Giải mã thông điệp"""
        # Chuyển hex về bytes
        ciphertext = bytes.fromhex(ciphertext_hex)
        iv = bytes.fromhex(iv_hex)
        
        # Tạo khóa chung
        if own_private_key:
            shared_key = own_private_key.exchange(ec.ECDH(), peer_public_key)
        else:
            shared_key = self.private_key.exchange(ec.ECDH(), peer_public_key)
        
        # Derive key cho AES
        derived_key = HKDF(
            algorithm=hashes.SHA256(),
            length=32,
            salt=None,
            info=b'ecc encryption',
            backend=default_backend()
        ).derive(shared_key)
        
        # Giải mã bằng AES
        cipher = Cipher(algorithms.AES(derived_key), modes.CFB(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        
        return plaintext.decode('utf-8')