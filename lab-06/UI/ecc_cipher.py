import tkinter as tk
from tkinter import messagebox, scrolledtext
from ecc_cipher import ECCCipher

class ECCSimpleUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ECC Encryption")
        self.root.geometry("700x600")
        
        self.ecc = ECCCipher()
        
        # Tiêu đề
        tk.Label(root, text="ECC - ELLIPTIC CURVE CRYPTOGRAPHY", 
                font=("Arial", 16, "bold"), bg="#2c3e50", fg="white",
                pady=10).pack(fill=tk.X)
        
        # Frame chính
        frame = tk.Frame(root, padx=15, pady=15)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # === NÚT TẠO KHÓA ===
        tk.Button(frame, text="🔑 Tạo khóa mới", 
                 command=self.generate_keys,
                 bg="#3498db", fg="white", 
                 font=("Arial", 11), 
                 width=20, height=2).pack(pady=5)
        
        # === KHÓA CÔNG KHAI ===
        tk.Label(frame, text="Khóa công khai:", 
                font=("Arial", 10, "bold")).pack(anchor=tk.W)
        self.pub_key_text = scrolledtext.ScrolledText(frame, height=3, width=80)
        self.pub_key_text.pack(pady=5)
        
        tk.Button(frame, text="📋 Copy khóa công khai", 
                 command=self.copy_pub_key,
                 bg="#95a5a6", fg="white",
                 width=20).pack(pady=2)
        
        # === NHẬP KHÓA ĐỐI TÁC ===
        tk.Label(frame, text="Khóa công khai đối tác:", 
                font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10,0))
        self.partner_key_text = scrolledtext.ScrolledText(frame, height=3, width=80)
        self.partner_key_text.pack(pady=5)
        
        tk.Button(frame, text="💾 Lưu khóa đối tác", 
                 command=self.save_partner_key,
                 bg="#95a5a6", fg="white",
                 width=20).pack(pady=2)
        
        # === THÔNG ĐIỆP ===
        tk.Label(frame, text="Thông điệp:", 
                font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10,0))
        self.msg_text = scrolledtext.ScrolledText(frame, height=4, width=80)
        self.msg_text.pack(pady=5)
        
        # === NÚT MÃ HÓA / GIẢI MÃ ===
        btn_frame = tk.Frame(frame)
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="🔒 MÃ HÓA", 
                 command=self.encrypt,
                 bg="#27ae60", fg="white",
                 font=("Arial", 11, "bold"),
                 width=15, height=2).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="🔓 GIẢI MÃ", 
                 command=self.decrypt,
                 bg="#e74c3c", fg="white",
                 font=("Arial", 11, "bold"),
                 width=15, height=2).pack(side=tk.LEFT, padx=10)
        
        # === KẾT QUẢ ===
        tk.Label(frame, text="Kết quả:", 
                font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10,0))
        self.result_text = scrolledtext.ScrolledText(frame, height=6, width=80)
        self.result_text.pack(pady=5)
        
        # === STATUS ===
        self.status = tk.Label(root, text="Sẵn sàng", 
                              bd=1, relief=tk.SUNKEN, anchor=tk.W)
        self.status.pack(side=tk.BOTTOM, fill=tk.X)
        
        # === NÚT XÓA ===
        tk.Button(frame, text="🗑️ Xóa tất cả", 
                 command=self.clear_all,
                 bg="#e74c3c", fg="white",
                 width=20).pack(pady=10)
    
    def generate_keys(self):
        """Tạo khóa mới"""
        try:
            self.ecc.generate_keys()
            pub_key = self.ecc.get_public_key_pem()
            
            self.pub_key_text.delete("1.0", tk.END)
            self.pub_key_text.insert("1.0", pub_key)
            
            self.status.config(text="✓ Đã tạo khóa thành công")
            messagebox.showinfo("Thành công", "Đã tạo khóa ECC mới!")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))
            self.status.config(text="✗ Lỗi tạo khóa")
    
    def copy_pub_key(self):
        """Copy khóa công khai"""
        pub_key = self.pub_key_text.get("1.0", tk.END).strip()
        if pub_key:
            self.root.clipboard_clear()
            self.root.clipboard_append(pub_key)
            self.status.config(text="✓ Đã copy khóa công khai")
    
    def save_partner_key(self):
        """Lưu khóa đối tác"""
        try:
            partner_key = self.partner_key_text.get("1.0", tk.END).strip()
            if partner_key:
                from cryptography.hazmat.primitives import serialization
                from cryptography.hazmat.backends import default_backend
                
                self.partner_public_key = serialization.load_pem_public_key(
                    partner_key.encode('utf-8'),
                    backend=default_backend()
                )
                self.status.config(text="✓ Đã lưu khóa đối tác")
                messagebox.showinfo("Thành công", "Đã lưu khóa đối tác!")
        except Exception as e:
            messagebox.showerror("Lỗi", f"Khóa không hợp lệ: {str(e)}")
            self.status.config(text="✗ Lỗi lưu khóa đối tác")
    
    def encrypt(self):
        """Mã hóa"""
        try:
            message = self.msg_text.get("1.0", tk.END).strip()
            if not message:
                messagebox.showwarning("Cảnh báo", "Nhập thông điệp!")
                return
            
            if not self.ecc.private_key:
                messagebox.showerror("Lỗi", "Tạo khóa trước!")
                return
            
            result = self.ecc.encrypt(message, self.partner_public_key if hasattr(self, 'partner_public_key') else None)
            
            # Hiển thị kết quả dạng đơn giản
            output = f"""CIPHERTEXT:
{result['ciphertext']}

IV:
{result['iv']}

PUBLIC KEY:
{result['public_key']}

--- HƯỚNG DẪN ---
Để giải mã, copy toàn bộ thông tin trên (ciphertext|iv|public_key)
và dán vào ô thông điệp, sau đó nhấn GIẢI MÃ"""
            
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert("1.0", output)
            self.status.config(text="✓ Mã hóa thành công")
            
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))
            self.status.config(text="✗ Lỗi mã hóa")
    
    def decrypt(self):
        """Giải mã"""
        try:
            data = self.msg_text.get("1.0", tk.END).strip()
            if not data:
                messagebox.showwarning("Cảnh báo", "Nhập dữ liệu cần giải mã!")
                return
            
            if not self.ecc.private_key:
                messagebox.showerror("Lỗi", "Tạo khóa trước!")
                return
            
            # Parse data (format: ciphertext\n\nIV:\niv\n\nPUBLIC KEY:\nkey)
            lines = data.split('\n')
            ciphertext = lines[1].strip() if len(lines) > 1 else ""
            iv = ""
            pub_key = ""
            
            for i, line in enumerate(lines):
                if "IV:" in line and i+1 < len(lines):
                    iv = lines[i+1].strip()
                if "PUBLIC KEY:" in line:
                    pub_key = '\n'.join(lines[i+1:]).strip()
                    break
            
            if not ciphertext or not iv or not pub_key:
                messagebox.showerror("Lỗi", "Dữ liệu không đúng định dạng!")
                return
            
            # Load public key
            from cryptography.hazmat.primitives import serialization
            from cryptography.hazmat.backends import default_backend
            
            peer_public_key = serialization.load_pem_public_key(
                pub_key.encode('utf-8'),
                backend=default_backend()
            )
            
            # Decrypt
            plaintext = self.ecc.decrypt(ciphertext, iv, peer_public_key)
            
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert("1.0", f"THÔNG ĐIỆP GỐC:\n\n{plaintext}")
            self.status.config(text="✓ Giải mã thành công")
            
        except Exception as e:
            messagebox.showerror("Lỗi", f"Giải mã thất bại: {str(e)}")
            self.status.config(text="✗ Lỗi giải mã")
    
    def clear_all(self):
        """Xóa tất cả"""
        self.pub_key_text.delete("1.0", tk.END)
        self.partner_key_text.delete("1.0", tk.END)
        self.msg_text.delete("1.0", tk.END)
        self.result_text.delete("1.0", tk.END)
        self.status.config(text="Đã xóa tất cả")

if __name__ == "__main__":
    root = tk.Tk()
    app = ECCSimpleUI(root)
    root.mainloop()