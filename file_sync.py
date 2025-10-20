# file_sync.py
# ファイル同期ロジック - フォルダ比較とファイル同期の核となる処理を管理
# 2つのフォルダ間でのファイル比較、同期対象の特定、実際の同期処理を実行

import os
import shutil
from datetime import datetime
from pathlib import Path

class FileSyncManager:
    """ファイル同期を管理するクラス
    
    フォルダAとフォルダBを比較し、以下の処理を行います：
    - 新規ファイルの特定（フォルダAにあってフォルダBにないファイル）
    - 更新ファイルの特定（フォルダAの方が新しいファイル）
    - 実際のファイル同期処理の実行
    """

    def __init__(self):
        """FileSyncManagerの初期化"""
        self.folder_a_path = None      # フォルダA（コピー元）のパス（Pathオブジェクト）
        self.folder_b_path = None      # フォルダB（コピー先）のパス（Pathオブジェクト）
        self.comparison_results = []   # 比較結果を格納するリスト

    def scan_folders(self, folder_a, folder_b):
        """フォルダをスキャンして比較結果を作成するメインメソッド
        
        Args:
            folder_a (str): フォルダA（コピー元）のパス
            folder_b (str): フォルダB（コピー先）のパス
        """
        # パスをPathオブジェクトに変換（クロスプラットフォーム対応）
        self.folder_a_path = Path(folder_a)
        self.folder_b_path = Path(folder_b)
        # 比較結果をリセット
        self.comparison_results = []

        # === 1. フォルダAの全ファイルを取得 ===
        files_a = self._get_file_list(self.folder_a_path)

        # === 2. フォルダBの全ファイルを取得 ===
        files_b = self._get_file_list(self.folder_b_path)

        # === 3. ファイル比較処理を実行 ===
        self._compare_files(files_a, files_b)

    def _get_file_list(self, folder_path):
        """フォルダ内のファイル情報を取得するプライベートメソッド
        
        Args:
            folder_path (Path): スキャンするフォルダのパス
            
        Returns:
            list: ファイル情報の辞書のリスト
                各辞書には以下のキーが含まれる：
                - name: ファイル名
                - path: 絶対パス
                - relative_path: フォルダからの相対パス
                - size: ファイルサイズ（バイト）
                - modified: 更新日時（datetimeオブジェクト）
                - modified_timestamp: 更新日時（タイムスタンプ）
        """
        files = []

        # フォルダ内のすべてのファイルを再帰的に検索（rglob("*")）
        for file_path in folder_path.rglob("*"):
            # ファイルのみを対象とする（ディレクトリは除外）
            if file_path.is_file():
                # ファイルの統計情報を取得
                stat = file_path.stat()

                # ファイル情報を辞書形式で格納
                files.append({
                    "name": file_path.name,
                    "path": file_path,
                    "relative_path": file_path.relative_to(folder_path),
                    "size": stat.st_size,
                    "modified": datetime.fromtimestamp(stat.st_mtime),
                    "modified_timestamp": stat.st_mtime
                })
        return files

    def _compare_files(self, files_a, files_b):
        """ファイルを比較して同期が必要なファイルを特定するプライベートメソッド
        
        Args:
            files_a (list): フォルダAのファイル情報リスト
            files_b (list): フォルダBのファイル情報リスト
        """
        # === フォルダBのファイルを辞書形式で整理（高速検索のため） ===
        # キー：相対パス（文字列）、値：ファイル情報辞書
        files_b_dict = {str(f["relative_path"]): f for f in files_b}

        # === フォルダAの各ファイルをチェック ===
        for file_a in files_a:
            relative_path = str(file_a["relative_path"])

            # === ケース1: 新規ファイル（フォルダBに存在しない） ===
            if relative_path not in files_b_dict:
                self.comparison_results.append({
                    "name": file_a["name"],
                    "action": "copy",
                    "source": file_a["path"],
                    "destination": self.folder_b_path / file_a["relative_path"],
                    "size": file_a["size"],
                    "modified": file_a["modified"].strftime("%Y-%m-%d %H:%M:%S")
                })

            # === ケース2: 既存ファイル（フォルダBにも存在） ===
            else:
                file_b = files_b_dict[relative_path]

                # フォルダAのファイルが新しい場合（更新日時で比較）
                if file_a["modified_timestamp"] > file_b["modified_timestamp"]:
                    self.comparison_results.append({
                        "name": file_a["name"],
                        "action": "update",
                        "source": file_a["path"],
                        "destination": file_b["path"],
                        "size": file_a["size"],
                        "modified": file_a["modified"].strftime("%Y-%m-%d %H:%M:%S")
                    })
                # フォルダBのファイルが新しいか同じ場合は何もしない（同期不要）

    def get_comparison_results(self):
        """比較結果を取得するパブリックメソッド
        
        Returns:
            list: 比較結果のリスト（同期が必要なファイルの情報）
        """
        return self.comparison_results

    def get_copy_files(self):
        """コピー対象のファイルのみを取得するメソッド
        
        Returns:
            list: コピー対象のファイル情報のリスト
        """
        return [f for f in self.comparison_results if f["action"] == "copy"]
    
    def get_update_files(self):
        """上書き対象のファイルのみを取得するメソッド
        
        Returns:
            list: 上書き対象のファイル情報のリスト
        """
        return [f for f in self.comparison_results if f["action"] == "update"]

    def has_comparison_results(self):
        """比較結果が存在するかチェックするメソッド
        
        Returns:
            bool: 比較結果が存在する場合はTrue、存在しない場合はFalse
        """
        return len(self.comparison_results) > 0

    def sync_folders(self, log_callback=None):
        """実際の同期処理を実行するメソッド
        
        Args:
            log_callback (function, optional): ログ出力用のコールバック関数
                                                指定された場合、処理状況をログに出力
        """
        # 比較結果がない場合は何もしない
        if not self.comparison_results:
            return

        # === 各ファイルの同期処理を実行 ===
        for file_info in self.comparison_results:
            try:
                # === 1. コピー先ディレクトリの作成 ===
                # 親ディレクトリが存在しない場合は作成
                # parents=True: 親ディレクトリも再帰的に作成
                # exist_ok=True: 既に存在する場合はエラーにしない
                file_info["destination"].parent.mkdir(parents=True, exist_ok=True)

                # === 2. ファイルのコピー ===
                # shutil.copy2: ファイルのメタデータ（更新日時など）も含めてコピー
                shutil.copy2(file_info["source"], file_info["destination"])

                # === 3. ログ出力 ===
                # アクション（コピー/上書き）を日本語に変換
                action_text = "コピー" if file_info["action"] == "copy" else "上書き"
                message = f"{action_text}: {file_info['name']}"

                # コールバック関数が指定されている場合はログを出力
                if log_callback:
                    log_callback(message)

            except Exception as e:
                # === エラーハンドリング ===
                # エラーメッセージを作成
                error_message = f"エラー ({file_info['name']}): {str(e)}"

                # コールバック関数が指定されている場合はエラーログを出力
                if log_callback:
                    log_callback(error_message)

                # エラーを再発生させて上位の処理に伝播
                raise e
