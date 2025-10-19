# main.py
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from datetime import datetime
from file_sync import FileSyncManager  # 第3段階で追加

class FileSyncApp:
    def __init__(self, root):
        self.root = root
        self.root.title("フォルダ同期アプリ")
        # self.root.geometry("800x600")
        self.root.geometry("900x700")  # 第4段階:ウィンドウサイズを少し大きく

        # フォルダパスを保存する変数
        self.folder_a_path = tk.StringVar()
        self.folder_b_path = tk.StringVar()

        # ファイル同期マネージャーを第3段階で追加
        self.sync_manager = FileSyncManager()
        
        # 第4段階で追加:スキップするファイルのリスト
        self.skipped_files = set()

        # UIを構築
        self.setup_ui()
    
    def setup_ui(self):
        """UIを構築するメソッド"""
        # メインフレーム
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 第4段階で追加: 1. アプリの説明文を追加
        description_frame = ttk.Frame(main_frame)
        description_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        description_text = (
            "📋 使用方法: • フォルダA(コピー元)のファイルがフォルダB(コピー先)にない場合は、フォルダBにコピーします。\n"
            "                       • フォルダAのファイルがフォルダBより新しい場合は、フォルダBに上書きします。"
        )
        
        description_label = tk.Label(  # 第4段階で変更:ttk.Labelをtk.Labelに変更
            description_frame,
            text=description_text,
            font=("Arial", 9),
            fg="blue",
            justify="left",  # justify="left"の代わりにanchor="w"を使用
            wraplength=800
            )

        description_label.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        """
        # 第4段階で追加:複数行のラベルを作成
        description_text1 = "📋 使用方法:"
        description_text2 = "• フォルダA(コピー元)のファイルがフォルダB(コピー先)にない場合は、フォルダBにコピーします。"
        description_text3 = "• フォルダAのファイルがフォルダBより新しい場合は、フォルダBに上書きします。"
        
        description_label1 = tk.Label(description_frame, text=description_text1, font=("Arial", 9, "bold"), fg="blue")
        description_label2 = tk.Label(description_frame, text=description_text2, font=("Arial", 9), fg="blue", wraplength=800)
        description_label3 = tk.Label(description_frame, text=description_text3, font=("Arial", 9), fg="blue", wraplength=800)
        
        description_label1.grid(row=0, column=0, sticky=(tk.W, tk.E))
        description_label2.grid(row=1, column=0, sticky=(tk.W, tk.E))
        description_label3.grid(row=2, column=0, sticky=(tk.W, tk.E))   
        """
        # フォルダ選択セクション
        folder_frame = ttk.LabelFrame(main_frame, text="フォルダ選択", padding="10")
        folder_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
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
        
        # 比較結果表示エリア（第3段階で実装）
        self.result_frame = ttk.LabelFrame(main_frame, text="比較結果", padding="10")
        self.result_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # 同期ボタン
        ttk.Button(main_frame, text="同期実行", command=self.sync_folders).grid(row=3, column=1, pady=(0, 10))
        
        # ログ表示エリア
        log_frame = ttk.LabelFrame(main_frame, text="ログ", padding="10")
        log_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.log_text = tk.Text(log_frame, height=7, width=80)
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # グリッドの重み設定（ウィンドウサイズ変更時の動作）
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        # main_frame.rowconfigure(1, weight=1)  # フォルダ選択フレームの重みを削除
        main_frame.rowconfigure(2, weight=1)  # 比較結果フレームに重みを設定
        # main_frame.rowconfigure(3, weight=1)  # ログフレームに重みを設定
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
        """フォルダを比較するメソッド（第3段階で実装）"""
        if not self.folder_a_path.get() or not self.folder_b_path.get():
            messagebox.showerror("エラー", "両方のフォルダを選択してください")
            return
        
        # self.log_message("比較機能は後で実装します")
        # messagebox.showinfo("情報", "比較機能は後で実装します")
        
        # tryを第3段階で追加
        try:
            self.log_message("フォルダを比較中...")
            self.sync_manager.scan_folders(self.folder_a_path.get(), self.folder_b_path.get())
            self.display_comparison_results()
            self.log_message("比較が完了しました")
        except Exception as e:
            messagebox.showerror("エラー", f"比較中にエラーが発生しました: {str(e)}")
            self.log_message(f"エラー: {str(e)}")

    # 比較結果表示を第3段階で追加
    def display_comparison_results(self):
        """比較結果を表示するメソッド"""
        # 既存の結果をクリア
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # 第4段階で追加: 2. フォルダAのパス表示を追加
        folder_a_label = ttk.Label(
            self.result_frame, 
            text=f"📁 フォルダA: {self.folder_a_path.get()}", 
            font=("Arial", 9, "bold"),
            foreground="darkgreen"
        )
        folder_a_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))

        # 従来の:結果表示用のTreeview
        columns = ("ファイルパス", "アクション", "サイズ", "更新日時", "スキップ")
        tree = ttk.Treeview(self.result_frame, columns=columns, show="headings", height=5)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # 従来の:データを追加
        # for file_info in self.sync_manager.get_comparison_results():
        #    action = "コピー" if file_info["action"] == "copy" else "上書き"
        #    tree.insert("", "end", values=(
        #        file_info["name"],
        #        action,
        #        f"{file_info['size']} bytes",
        #        file_info["modified"]
        #    ))
        
        # 第4段階で変更:データを追加
        for file_info in self.sync_manager.get_comparison_results():
            action = "コピー" if file_info["action"] == "copy" else "上書き"
            
            # 相対パスを取得（フォルダAからの相対パス）
            relative_path = str(file_info["source"].relative_to(self.folder_a_path.get()))
            
            # スキップ状態をチェック
            skip_status = "✓" if relative_path in self.skipped_files else ""
            
            tree.insert("", "end", values=(
                relative_path,  # 相対パスを表示
                action,
                f"{file_info['size']} bytes",
                file_info["modified"],
                skip_status
            ))

        # 第4段階で追加:3. 個別ファイルのスキップ機能を追加
        def toggle_skip(event):
            try:
                item = tree.selection()[0]
                values = tree.item(item, "values")
                file_path = values[0]

                if file_path in self.skipped_files:
                    self.skipped_files.remove(file_path)
                    self.log_message(f"スキップ解除: {file_path}")
                else:
                    self.skipped_files.add(file_path)
                    self.log_message(f"スキップ設定: {file_path}")

                # 表示を更新
                self.display_comparison_results()
            except IndexError:
                # 何も選択されていない場合
                pass

        tree.bind("<Double-1>", toggle_skip)  # ダブルクリックでスキップ切り替え


        # スクロールバー
        scrollbar = ttk.Scrollbar(self.result_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))

        # 第4段階:操作説明を追加
        instruction_label = ttk.Label(
            self.result_frame,
            text="💡 ファイルをダブルクリックするとスキップ/解除ができます",
            font=("Arial", 10),
            foreground="black"
        )
        instruction_label.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))

        self.result_frame.columnconfigure(0, weight=1)
        self.result_frame.rowconfigure(0, weight=1)
    
    def sync_folders(self):
        """フォルダを同期するメソッド（第3段階で実装）"""
        # self.log_message("同期機能は後で実装します")
        # messagebox.showinfo("情報", "同期機能は後で実装します")

        #第3段階で追加
        if not self.sync_manager.has_comparison_results():
            messagebox.showwarning("警告", "まず比較を実行してください")
            return

        # 第4段階で追加:スキップされていないファイルのみを対象にする
        active_files = []
        for file_info in self.sync_manager.get_comparison_results():
            relative_path = str(file_info["source"].relative_to(self.folder_a_path.get()))
            if relative_path not in self.skipped_files:
                active_files.append(file_info)
        
        if not active_files:
            messagebox.showinfo("情報", "同期対象のファイルがありません（すべてスキップされています）")
            return
        
        # 第4段階で変更:確認ダイアログ
        # copy_count = len(self.sync_manager.get_copy_files())
        # update_count = len(self.sync_manager.get_update_files())
        copy_count = len([f for f in active_files if f["action"] == "copy"])
        update_count = len([f for f in active_files if f["action"] == "update"])
        skip_count = len(self.skipped_files)

        result = messagebox.askyesno(
            "確認", 
            f"以下の操作を実行しますか？\n"
            f"コピー: {copy_count} ファイル\n"
            # f"上書き: {update_count} ファイル"
            f"上書き: {update_count} ファイル\n"
            f"スキップ: {skip_count} ファイル"  # 第4段階で追加
        )
        
        if result:
            try:
                self.log_message("同期を開始します...")

                # 第4段階で追加:スキップされていないファイルのみを同期
                for file_info in active_files:
                    try:
                        # コピー先のディレクトリを作成
                        file_info["destination"].parent.mkdir(parents=True, exist_ok=True)
                        
                        # ファイルをコピー
                        import shutil
                        shutil.copy2(file_info["source"], file_info["destination"])
                        
                        action_text = "コピー" if file_info["action"] == "copy" else "上書き"
                        self.log_message(f"{action_text}: {file_info['name']}")
                        
                    except Exception as e:
                        self.log_message(f"エラー ({file_info['name']}): {str(e)}")
                        raise e

                # self.sync_manager.sync_folders(self.log_message)
                self.log_message("同期が完了しました")
                messagebox.showinfo("完了", "同期が完了しました")

                # 第4段階で追加:スキップリストをクリア
                self.skipped_files.clear()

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
