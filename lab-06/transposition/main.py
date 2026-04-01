import tkinter as tk
from tkinter import ttk, messagebox
from transposition_cipher import TranspositionCipher

class TranspositionUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Transposition Cipher - Mã Hoá & Giải Mã")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Tạo style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Tiêu đề
        title_label = tk.Label(
            root, 
            text="TRANSPOSITION CIPHER", 
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=15
        )
        title_label.pack(fill=tk.X)
        
        # Frame chính
        main_frame = tk.Frame(root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Nhập khóa
        key_frame = tk.LabelFrame(main_frame, text="Khóa (Key)", font=("Arial", 12, "bold"))
        key_frame.pack(fill=tk.X, pady=10)
        
        self.key_entry = tk.Entry(key_frame, font=("Arial", 12), width=50)
        self.key_entry.pack(pady=10, padx=10)
        self.key_entry.insert(0, "5")  # Giá trị mặc định
        
        # Nhập thông điệp
        msg_frame = tk.LabelFrame(main_frame, text="Thông điệp (Message)", font=("Arial", 12, "bold"))
        msg_frame.pack(fill=tk.X, pady=10)
        
        self.msg_text = tk.Text(msg_frame, font=("Arial", 12), height=4, width=50)
        self.msg_text.pack(pady=10, padx=10)
        
        # Frame nút bấm
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=10)
        
        self.encrypt_btn = tk.Button(
            btn_frame, 
            text="🔒 Mã Hoá", 
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            width=15,
            command=self.encrypt_message
        )
        self.encrypt_btn.pack(side=tk.LEFT, padx=10)
        
        self.decrypt_btn = tk.Button(
            btn_frame, 
            text="🔓 Giải Mã", 
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            width=15,
            command=self.decrypt_message
        )
        self.decrypt_btn.pack(side=tk.LEFT, padx=10)
        
        self.clear_btn = tk.Button(
            btn_frame, 
            text="🗑️ Xóa", 
            font=("Arial", 12),
            bg="#95a5a6",
            fg="white",
            width=10,
            command=self.clear_all
        )
        self.clear_btn.pack(side=tk.RIGHT, padx=10)
        
        # Kết quả
        result_frame = tk.LabelFrame(main_frame, text="Kết Quả", font=("Arial", 12, "bold"))
        result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        self.result_text = tk.Text(result_frame, font=("Arial", 12), height=6, width=50)
        self.result_text.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(self.result_text, command=self.result_text.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.result_text.config(yscrollcommand=scrollbar.set)
        
        # Status bar
        self.status_label = tk.Label(
            root, 
            text="Sẵn sàng", 
            font=("Arial", 10),
            bg="#ecf0f1",
            fg="#2c3e50",
            pady=5
        )
        self.status_label.pack(fill=tk.X)
    
    def encrypt_message(self):
        """Xử lý mã hoá"""
        try:
            key = int(self.key_entry.get())
            message = self.msg_text.get("1.0", tk.END).strip()
            
            if not message:
                messagebox.showwarning("Cảnh báo", "Vui lòng nhập thông điệp!")
                return
            
            if key < 2:
                messagebox.showerror("Lỗi", "Khóa phải lớn hơn hoặc bằng 2!")
                return
            
            cipher = TranspositionCipher(key)
            encrypted = cipher.encrypt(message)
            
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert("1.0", encrypted)
            self.status_label.config(text="✓ Đã mã hoá thành công!")
            
        except ValueError:
            messagebox.showerror("Lỗi", "Khóa phải là số nguyên!")
    
    def decrypt_message(self):
        """Xử lý giải mã"""
        try:
            key = int(self.key_entry.get())
            message = self.msg_text.get("1.0", tk.END).strip()
            
            if not message:
                messagebox.showwarning("Cảnh báo", "Vui lòng nhập thông điệp cần giải mã!")
                return
            
            if key < 2:
                messagebox.showerror("Lỗi", "Khóa phải lớn hơn hoặc bằng 2!")
                return
            
            cipher = TranspositionCipher(key)
            decrypted = cipher.decrypt(message)
            
            self.result_text.delete("1.0", tk.END)
            self.result_text.insert("1.0", decrypted)
            self.status_label.config(text="✓ Đã giải mã thành công!")
            
        except ValueError:
            messagebox.showerror("Lỗi", "Khóa phải là số nguyên!")
    
    def clear_all(self):
        """Xóa tất cả"""
        self.key_entry.delete(0, tk.END)
        self.key_entry.insert(0, "5")
        self.msg_text.delete("1.0", tk.END)
        self.result_text.delete("1.0", tk.END)
        self.status_label.config(text="Sẵn sàng")

if __name__ == "__main__":
    root = tk.Tk()
    app = TranspositionUI(root)
    root.mainloop()