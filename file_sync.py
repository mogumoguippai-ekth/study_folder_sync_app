# file_sync.py
import os
import shutil
from datetime import datetime
from pathlib import Path

class FileSyncManager:
    def __init__(self):
        self.folder_a_path = None
        self.folder_b_path = None
        self.comparison_results = []
    
    def scan_folders(self, folder_a, folder_b):
        """フォルダをスキャンして比較結果を作成"""
        self.folder_a_path = Path(folder_a)
        self.folder_b_path = Path(folder_b)
        self.comparison_results = []
        
        # フォルダAの全ファイルを取得
        files_a = self._get_file_list(self.folder_a_path)
        
        # フォルダBの全ファイルを取得
        files_b = self._get_file_list(self.folder_b_path)
        
        # 比較処理
        self._compare_files(files_a, files_b)
    
    def _get_file_list(self, folder_path):
        """フォルダ内のファイル情報を取得"""
        files = []
        for file_path in folder_path.rglob("*"):
            if file_path.is_file():
                stat = file_path.stat()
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
        """ファイルを比較して同期が必要なファイルを特定"""
        # フォルダBのファイルを辞書形式で整理（相対パスをキーに）
        files_b_dict = {str(f["relative_path"]): f for f in files_b}
        
        for file_a in files_a:
            relative_path = str(file_a["relative_path"])
            
            if relative_path not in files_b_dict:
                # 新規ファイル（コピー）
                self.comparison_results.append({
                    "name": file_a["name"],
                    "action": "copy",
                    "source": file_a["path"],
                    "destination": self.folder_b_path / file_a["relative_path"],
                    "size": file_a["size"],
                    "modified": file_a["modified"].strftime("%Y-%m-%d %H:%M:%S")
                })
            else:
                file_b = files_b_dict[relative_path]
                if file_a["modified_timestamp"] > file_b["modified_timestamp"]:
                    # 更新されたファイル（上書き）
                    self.comparison_results.append({
                        "name": file_a["name"],
                        "action": "update",
                        "source": file_a["path"],
                        "destination": file_b["path"],
                        "size": file_a["size"],
                        "modified": file_a["modified"].strftime("%Y-%m-%d %H:%M:%S")
                    })
    
    def get_comparison_results(self):
        """比較結果を取得"""
        return self.comparison_results
    
    def get_copy_files(self):
        """コピー対象のファイルを取得"""
        return [f for f in self.comparison_results if f["action"] == "copy"]
    
    def get_update_files(self):
        """上書き対象のファイルを取得"""
        return [f for f in self.comparison_results if f["action"] == "update"]
    
    def has_comparison_results(self):
        """比較結果があるかチェック"""
        return len(self.comparison_results) > 0
    
    def sync_folders(self, log_callback=None):
        """実際の同期処理を実行"""
        if not self.comparison_results:
            return
        
        for file_info in self.comparison_results:
            try:
                # コピー先のディレクトリを作成
                file_info["destination"].parent.mkdir(parents=True, exist_ok=True)
                
                # ファイルをコピー
                shutil.copy2(file_info["source"], file_info["destination"])
                
                action_text = "コピー" if file_info["action"] == "copy" else "上書き"
                message = f"{action_text}: {file_info['name']}"
                
                if log_callback:
                    log_callback(message)
                
            except Exception as e:
                error_message = f"エラー ({file_info['name']}): {str(e)}"
                if log_callback:
                    log_callback(error_message)
                raise e
