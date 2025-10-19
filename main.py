# main.py
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from datetime import datetime

class FileSyncApp:
    def __init__(self, root):
        self.root = root
        self.root.title("フォルダ同期アプリ")
        self.root.geometry("800x600")
        
        # フォルダパスを保存する変数
        self.folder_a_path = tk.StringVar()
        self.folder_b_path = tk.StringVar()
        
        # UIを構築
        self.setup_ui()
    
    def setup_ui(self):
        """UIを構築するメソッド"""
        # メインフレーム
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # フォルダ選択セクション
        folder_frame = ttk.LabelFrame(main_frame, text="フォルダ選択", padding="10")
        folder_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # フォルダA選択
        ttk.Label(folder_frame, text="フォルダA (コピー元):").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(folder_frame, textvariable=self.folder_a_path, width=50).grid(row=0, column=1, padx=(5, 5))
        ttk.Button(folder_frame, text="参照", command=self.select_folder_a).grid(row=0, column=2)
        
        # フォルダB選択
        ttk.Label(folder_frame, text="フォルダB (コピー先):").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        ttk.Entry(folder_frame, textvariable=self.folder_b_path, width=50).grid(row=1, column=1, padx=(5, 5), pady=(5, 0))
        ttk.Button(folder_frame, text="参照", command=self.select_folder_b).grid(row=1, column=2, pady=(5, 0))
        
        # 比較ボタン
        ttk.Button(folder_frame, text="比較実行", command=self.compare_folders).grid(row=2, column=1, pady=(10, 0))
        
        # 比較結果表示エリア（後で実装）
        self.result_frame = ttk.LabelFrame(main_frame, text="比較結果", padding="10")
        self.result_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 同期ボタン
        ttk.Button(main_frame, text="同期実行", command=self.sync_folders).grid(row=2, column=1, pady=(0, 10))
        
        # ログ表示エリア
        log_frame = ttk.LabelFrame(main_frame, text="ログ", padding="10")
        log_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.log_text = tk.Text(log_frame, height=10, width=80)
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # グリッドの重み設定（ウィンドウサイズ変更時の動作）
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        main_frame.rowconfigure(3, weight=1)
        folder_frame.columnconfigure(1, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
    
    def select_folder_a(self):
        """フォルダAを選択するメソッド"""
        folder = filedialog.askdirectory(title="フォルダAを選択")
        if folder:
            self.folder_a_path.set(folder)
            self.log_message(f"フォルダAを選択しました: {folder}")
    
    def select_folder_b(self):
        """フォルダBを選択するメソッド"""
        folder = filedialog.askdirectory(title="フォルダBを選択")
        if folder:
            self.folder_b_path.set(folder)
            self.log_message(f"フォルダBを選択しました: {folder}")
    
    def compare_folders(self):
        """フォルダを比較するメソッド（後で実装）"""
        if not self.folder_a_path.get() or not self.folder_b_path.get():
            messagebox.showerror("エラー", "両方のフォルダを選択してください")
            return
        
        self.log_message("比較機能は後で実装します")
        messagebox.showinfo("情報", "比較機能は後で実装します")
    
    def sync_folders(self):
        """フォルダを同期するメソッド（後で実装）"""
        self.log_message("同期機能は後で実装します")
        messagebox.showinfo("情報", "同期機能は後で実装します")
    
    def log_message(self, message):
        """ログメッセージを表示するメソッド"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update()

if __name__ == "__main__":
    root = tk.Tk()
    app = FileSyncApp(root)
    root.mainloop()
