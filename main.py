# main.py
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from datetime import datetime
from file_sync import FileSyncManager  # 追加

class FileSyncApp:
    def __init__(self, root):
        self.root = root
        self.root.title("フォルダ同期アプリ")
        self.root.geometry("800x600")
        
        # フォルダパスを保存する変数
        self.folder_a_path = tk.StringVar()
        self.folder_b_path = tk.StringVar()

        # ファイル同期マネージャーを追加
        self.sync_manager = FileSyncManager()
        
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
        
        # 比較結果表示エリア（第2段階で実装）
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
        """フォルダを比較するメソッド（第2段階で実装）"""
        if not self.folder_a_path.get() or not self.folder_b_path.get():
            messagebox.showerror("エラー", "両方のフォルダを選択してください")
            return
        
        # self.log_message("比較機能は後で実装します")
        # messagebox.showinfo("情報", "比較機能は後で実装します")
        
        # tryを第2段階で追加
        try:
            self.log_message("フォルダを比較中...")
            self.sync_manager.scan_folders(self.folder_a_path.get(), self.folder_b_path.get())
            self.display_comparison_results()
            self.log_message("比較が完了しました")
        except Exception as e:
            messagebox.showerror("エラー", f"比較中にエラーが発生しました: {str(e)}")
            self.log_message(f"エラー: {str(e)}")

    # 比較結果表示を第2段階で追加
    def display_comparison_results(self):
        """比較結果を表示するメソッド"""
        # 既存の結果をクリア
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # 結果表示用のTreeview
        columns = ("ファイル名", "アクション", "サイズ", "更新日時")
        tree = ttk.Treeview(self.result_frame, columns=columns, show="headings", height=8)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # データを追加
        for file_info in self.sync_manager.get_comparison_results():
            action = "コピー" if file_info["action"] == "copy" else "上書き"
            tree.insert("", "end", values=(
                file_info["name"],
                action,
                f"{file_info['size']} bytes",
                file_info["modified"]
            ))
        
        # スクロールバー
        scrollbar = ttk.Scrollbar(self.result_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        self.result_frame.columnconfigure(0, weight=1)
        self.result_frame.rowconfigure(0, weight=1)
    
    def sync_folders(self):
        """フォルダを同期するメソッド（第2段階で実装）"""
        # self.log_message("同期機能は後で実装します")
        # messagebox.showinfo("情報", "同期機能は後で実装します")

        #第2段階で追加
        if not self.sync_manager.has_comparison_results():
            messagebox.showwarning("警告", "まず比較を実行してください")
            return
        
        # 確認ダイアログ
        copy_count = len(self.sync_manager.get_copy_files())
        update_count = len(self.sync_manager.get_update_files())
        
        result = messagebox.askyesno(
            "確認", 
            f"以下の操作を実行しますか？\n"
            f"コピー: {copy_count} ファイル\n"
            f"上書き: {update_count} ファイル"
        )
        
        if result:
            try:
                self.log_message("同期を開始します...")
                self.sync_manager.sync_folders(self.log_message)
                self.log_message("同期が完了しました")
                messagebox.showinfo("完了", "同期が完了しました")
            except Exception as e:
                messagebox.showerror("エラー", f"同期中にエラーが発生しました: {str(e)}")
                self.log_message(f"エラー: {str(e)}")
    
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
