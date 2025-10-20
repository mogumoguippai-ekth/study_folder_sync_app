# main.py
# フォルダ同期アプリケーション - メインGUIアプリケーション
# 2つのフォルダを比較して、ファイルの同期を行うデスクトップアプリ

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
from datetime import datetime
from file_sync import FileSyncManager  # ファイル同期ロジックを管理するクラス

class FileSyncApp:
    """フォルダ同期アプリケーションのメインクラス"""

    def __init__(self, root):
        """アプリケーションの初期化"""
        self.root = root
        self.root.title("フォルダ同期アプリ")
        self.root.geometry("900x700")  # ウィンドウサイズを設定（幅900px、高さ700px）

        # フォルダパスを保存する変数（StringVarを使用してEntryウィジェットと連動）
        self.folder_a_path = tk.StringVar()  # フォルダA（コピー元）のパス
        self.folder_b_path = tk.StringVar()  # フォルダB（コピー先）のパス

        # ファイル同期マネージャーのインスタンスを作成
        self.sync_manager = FileSyncManager()

        # スキップするファイルのリスト（set型で重複を防ぎ、高速検索を実現）
        self.skipped_files = set()

        # UIを構築
        self.setup_ui()

    def setup_ui(self):
        """UIを構築するメソッド - すべてのGUI要素を配置"""
        # メインフレーム（すべてのウィジェットの親コンテナ）
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # === 1. アプリの使用方法説明文 ===
        description_frame = ttk.Frame(main_frame)
        description_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        # 使用方法のテキスト（複数行で表示）
        description_text = (
            "📋 使用方法: • フォルダA(コピー元)のファイルがフォルダB(コピー先)にない場合は、フォルダBにコピーします。\n"
            "                       • フォルダAのファイルがフォルダBより新しい場合は、フォルダBに上書きします。"
        )

        # 説明文のラベル（tk.Labelを使用して複数行テキストを確実に表示）
        description_label = tk.Label(
            description_frame,
            text=description_text,
            font=("Arial", 9),        # フォント設定
            fg="blue",               # 文字色を青色に設定
            justify="left",          # 左寄せ
            )
        description_label.grid(row=0, column=0, sticky=(tk.W, tk.E))

        # === 2. フォルダ選択セクション ===
        folder_frame = ttk.LabelFrame(main_frame, text="フォルダ選択", padding="10")
        folder_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        # フォルダA選択のUI要素
        ttk.Label(folder_frame, text="フォルダA (コピー元):").grid(row=0, column=0, sticky=tk.W)
        ttk.Entry(folder_frame, textvariable=self.folder_a_path, width=50).grid(row=0, column=1, padx=(5, 5))
        ttk.Button(folder_frame, text="参照", command=self.select_folder_a).grid(row=0, column=2)

        # フォルダB選択のUI要素
        ttk.Label(folder_frame, text="フォルダB (コピー先):").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        ttk.Entry(folder_frame, textvariable=self.folder_b_path, width=50).grid(row=1, column=1, padx=(5, 5), pady=(5, 0))
        ttk.Button(folder_frame, text="参照", command=self.select_folder_b).grid(row=1, column=2, pady=(5, 0))

        # 比較実行ボタン
        ttk.Button(folder_frame, text="比較実行", command=self.compare_folders).grid(row=2, column=1, pady=(10, 0))

        # === 3. 比較結果表示エリア ===
        self.result_frame = ttk.LabelFrame(main_frame, text="比較結果", padding="10")
        self.result_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # === 4. 同期実行ボタン ===
        ttk.Button(main_frame, text="同期実行", command=self.sync_folders).grid(row=3, column=1, pady=(0, 10))

        # === 5. ログ表示エリア ===
        log_frame = ttk.LabelFrame(main_frame, text="ログ", padding="10")
        log_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))

        # ログテキストウィジェット（高さ7行、幅80文字）
        self.log_text = tk.Text(log_frame, height=7, width=80)
        # スクロールバーの設定
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)

        # ログテキストとスクロールバーを配置
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

        # === 6. グリッドの重み設定（ウィンドウサイズ変更時の動作制御） ===
        self.root.columnconfigure(0, weight=1)           # メインウィンドウの列を拡張可能に
        self.root.rowconfigure(0, weight=1)              # メインウィンドウの行を拡張可能に
        main_frame.columnconfigure(1, weight=1)          # メインフレームの列を拡張可能に
        main_frame.rowconfigure(2, weight=1)             # 比較結果フレームの行を拡張可能に
        folder_frame.columnconfigure(1, weight=1)        # フォルダ選択フレームの列を拡張可能に
        log_frame.columnconfigure(0, weight=1)           # ログフレームの列を拡張可能に
        log_frame.rowconfigure(0, weight=1)              # ログフレームの行を拡張可能に

    def select_folder_a(self):
        """フォルダAを選択するメソッド"""
        # フォルダ選択ダイアログを開く
        folder = filedialog.askdirectory(title="フォルダAを選択")
        if folder:
            # 選択されたフォルダパスを変数に設定
            self.folder_a_path.set(folder)
            # ログに選択されたフォルダを記録
            self.log_message(f"フォルダAを選択しました: {folder}")

    def select_folder_b(self):
        """フォルダBを選択するメソッド"""
        # フォルダ選択ダイアログを開く
        folder = filedialog.askdirectory(title="フォルダBを選択")
        if folder:
            # 選択されたフォルダパスを変数に設定
            self.folder_b_path.set(folder)
            # ログに選択されたフォルダを記録
            self.log_message(f"フォルダBを選択しました: {folder}")

    def compare_folders(self):
        """フォルダを比較するメソッド"""
        # 両方のフォルダが選択されているかチェック
        if not self.folder_a_path.get() or not self.folder_b_path.get():
            messagebox.showerror("エラー", "両方のフォルダを選択してください")
            return

        try:
            # 比較開始のログを出力
            self.log_message("フォルダを比較中...")
            # ファイル同期マネージャーに比較を実行
            self.sync_manager.scan_folders(self.folder_a_path.get(), self.folder_b_path.get())
            # 比較結果を表示
            self.display_comparison_results()
            # 比較完了のログを出力
            self.log_message("比較が完了しました")
        except Exception as e:
            # エラーが発生した場合の処理
            messagebox.showerror("エラー", f"比較中にエラーが発生しました: {str(e)}")
            self.log_message(f"エラー: {str(e)}")

    def display_comparison_results(self):
        """比較結果を表示するメソッド"""
        # 既存の結果表示ウィジェットをすべて削除
        for widget in self.result_frame.winfo_children():
            widget.destroy()

        # === フォルダAのパス表示 ===
        folder_a_label = ttk.Label(
            self.result_frame, 
            text=f"📁 フォルダA: {self.folder_a_path.get()}", 
            font=("Arial", 9, "bold"),    # 太字で表示
            foreground="darkgreen"        # 緑色で表示
        )
        folder_a_label.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 5))

        # === 比較結果表示用のTreeview（テーブル） ===
        columns = ("ファイルパス", "アクション", "サイズ", "更新日時", "スキップ")
        tree = ttk.Treeview(self.result_frame, columns=columns, show="headings", height=5)

        # 各列のヘッダーと幅を設定
        for col in columns:
            tree.heading(col, text=col)      # 列ヘッダーを設定
            tree.column(col, width=150)      # 列幅を設定

        # 比較結果のデータをTreeviewに追加
        for file_info in self.sync_manager.get_comparison_results():
            # アクション（コピー/上書き）を日本語に変換
            action = "コピー" if file_info["action"] == "copy" else "上書き"

            # 相対パスを取得（フォルダAからの相対パス）
            relative_path = str(file_info["source"].relative_to(self.folder_a_path.get()))

            # スキップ状態をチェック（スキップされている場合は✓マークを表示）
            skip_status = "✓" if relative_path in self.skipped_files else ""

            # テーブルに行を追加
            tree.insert("", "end", values=(
                relative_path,              # ファイルパス（相対パス）
                action,                     # アクション（コピー/上書き）
                f"{file_info['size']} bytes",  # ファイルサイズ
                file_info["modified"],      # 更新日時
                skip_status                 # スキップ状態
            ))

        # === 個別ファイルのスキップ機能 ===
        def toggle_skip(event):
            """ファイルのスキップ状態を切り替える内部関数"""
            try:
                # 選択された行を取得
                item = tree.selection()[0]
                values = tree.item(item, "values")
                file_path = values[0]  # ファイルパスを取得

                # スキップ状態を切り替え
                if file_path in self.skipped_files:
                    # スキップ解除
                    self.skipped_files.remove(file_path)
                    self.log_message(f"スキップ解除: {file_path}")
                else:
                    # スキップ設定
                    self.skipped_files.add(file_path)
                    self.log_message(f"スキップ設定: {file_path}")

                # 表示を更新（再描画）
                self.display_comparison_results()
            except IndexError:
                # 何も選択されていない場合は何もしない
                pass

        # ダブルクリックイベントをバインド
        tree.bind("<Double-1>", toggle_skip)

        # === スクロールバーの設定 ===
        scrollbar = ttk.Scrollbar(self.result_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)

        # Treeviewとスクロールバーを配置
        tree.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=1, column=1, sticky=(tk.N, tk.S))

        # === 操作説明ラベル ===
        instruction_label = ttk.Label(
            self.result_frame,
            text="💡 ファイルをダブルクリックするとスキップ/解除ができます",
            font=("Arial", 10),
            foreground="black"
        )
        instruction_label.grid(row=2, column=0, columnspan=2, sticky=tk.W, pady=(5, 0))

        # フレーム内のグリッド設定
        self.result_frame.columnconfigure(0, weight=1)
        self.result_frame.rowconfigure(0, weight=1)

    def sync_folders(self):
        """フォルダを同期するメソッド"""
        # 比較結果があるかチェック
        if not self.sync_manager.has_comparison_results():
            messagebox.showwarning("警告", "まず比較を実行してください")
            return

        # === スキップされていないファイルのみを対象にする ===
        active_files = []
        for file_info in self.sync_manager.get_comparison_results():
            relative_path = str(file_info["source"].relative_to(self.folder_a_path.get()))
            if relative_path not in self.skipped_files:
                active_files.append(file_info)

        # 同期対象のファイルがない場合
        if not active_files:
            messagebox.showinfo("情報", "同期対象のファイルがありません（すべてスキップされています）")
            return

        # === 確認ダイアログの表示 ===
        # 各アクションのファイル数をカウント
        copy_count = len([f for f in active_files if f["action"] == "copy"])
        update_count = len([f for f in active_files if f["action"] == "update"])
        skip_count = len(self.skipped_files)

        # 確認ダイアログを表示
        result = messagebox.askyesno(
            "確認",
            f"以下の操作を実行しますか？\n"
            f"コピー: {copy_count} ファイル\n"
            f"上書き: {update_count} ファイル\n"
            f"スキップ: {skip_count} ファイル"
        )

        if result:  # ユーザーが「はい」を選択した場合
            try:
                self.log_message("同期を開始します...")

                # === スキップされていないファイルのみを同期 ===
                for file_info in active_files:
                    try:
                        # コピー先のディレクトリを作成（存在しない場合）
                        file_info["destination"].parent.mkdir(parents=True, exist_ok=True)

                        # ファイルをコピー（メタデータも含む）
                        import shutil
                        shutil.copy2(file_info["source"], file_info["destination"])

                        # ログに操作内容を記録
                        action_text = "コピー" if file_info["action"] == "copy" else "上書き"
                        self.log_message(f"{action_text}: {file_info['name']}")

                    except Exception as e:
                        # 個別ファイルのエラーをログに記録
                        self.log_message(f"エラー ({file_info['name']}): {str(e)}")
                        raise e

                # 同期完了の処理
                self.log_message("同期が完了しました")
                messagebox.showinfo("完了", "同期が完了しました")

                # スキップリストをクリア（次回の比較に備える）
                self.skipped_files.clear()

            except Exception as e:
                # 同期中のエラーを表示
                messagebox.showerror("エラー", f"同期中にエラーが発生しました: {str(e)}")
                self.log_message(f"エラー: {str(e)}")

    def log_message(self, message):
        """ログメッセージを表示するメソッド"""
        # 現在の日時を取得してフォーマット
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # ログテキストの末尾にメッセージを追加
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        # スクロールバーを自動的に一番下まで移動
        self.log_text.see(tk.END)
        # ウィンドウの更新を強制的に実行（リアルタイム表示のため）
        self.root.update()


# === メイン実行部分 ===
if __name__ == "__main__":
    # メインウィンドウを作成
    root = tk.Tk()
    # アプリケーションのインスタンスを作成
    app = FileSyncApp(root)
    # GUIイベントループを開始（ウィンドウを表示し、ユーザーの操作を待つ）
    root.mainloop()
