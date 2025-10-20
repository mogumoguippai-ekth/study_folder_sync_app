# 🚀 第2段階：ファイル同期ロジックの実装
作成するファイル
1. file_sync.py - ファイル同期のロジック
2. main.pyの更新 - 比較・同期機能の実装

## ✅ 第2段階完了：ファイル同期ロジック
* FileSyncManagerクラス: 完成
* ファイル比較ロジック: 実装済み
* 同期処理: 実装済み


## 解説:はじめに
file_sync.pyは、2つのフォルダ間でファイルを同期するためのロジックを実装するFileSyncManagerクラスを定義しています。このクラスは、ソースフォルダ（フォルダA）とデスティネーションフォルダ（フォルダB）のファイルを比較し、同期が必要なファイルを特定し、実際の同期操作を実行する機能を提供します。


## コードの主要部分
### クラス FileSyncManager
同期処理の中心となるクラスです。
* __init__(self):
    * self.folder_a_path, self.folder_b_path: フォルダのパスを保持する変数。初期値はNoneです。
    * self.comparison_results: 比較結果を格納するリスト。

### メソッド scan_folders(self, folder_a, folder_b)
2つのフォルダをスキャンし、比較結果を生成します。
* Path(folder_a): pathlibモジュールのPathオブジェクトを使用して、パスをよりオブジェクト指向的に扱います。これにより、osモジュールよりも直感的で安全なパス操作が可能になります。
* _get_file_list(self, ...): フォルダ内のすべてのファイル情報を再帰的に取得する内部メソッドを呼び出します。
* _compare_files(self, ...): ファイルリストを比較し、同期が必要なファイルを特定する内部メソッドを呼び出します。 

### メソッド _get_file_list(self, folder_path)
特定のフォルダ内のファイル情報を再帰的に取得します。
* folder_path.rglob("*"): 指定されたフォルダ内のすべてのファイルとフォルダを再帰的に（rはrecursiveの略）走査します。
* file_path.is_file(): パスがファイルであることを確認します。
* file_path.stat(): ファイルのメタデータ（サイズ、変更時刻など）を取得します。
* file_path.relative_to(folder_path): ファイルの、基準フォルダからの相対パスを取得します。
* datetime.fromtimestamp(...): タイムスタンプ（UNIX時間）をdatetimeオブジェクトに変換します。 

### メソッド _compare_files(self, files_a, files_b)
2つのファイルリストを比較し、同期アクションを決定します。
* files_b_dict = {str(f["relative_path"]): f for f in files_b}: フォルダBのファイルリストを、相対パスをキーとする辞書に変換します。これにより、フォルダAのファイルとの比較が高速になります。
* 新規ファイル: フォルダAのファイルがフォルダBの辞書に存在しない場合、actionが "copy" の結果として追加されます。
* 更新されたファイル: ファイルが両方のフォルダに存在する場合、タイムスタンプ（modified_timestamp）を比較します。フォルダAのファイルがフォルダBのファイルより新しい場合、actionが "update" の結果として追加されます。

### メソッド sync_folders(self, log_callback=None)
実際のファイルのコピーおよび上書きを実行します。
* file_info["destination"].parent.mkdir(parents=True, exist_ok=True): コピー先のディレクトリが存在しない場合、親ディレクトリも含めて作成します。
* shutil.copy2(file_info["source"], file_info["destination"]): ファイルをコピーします。copy2は、ファイルのメタデータ（タイムスタンプなど）も一緒にコピーするため、shutil.copyよりも詳細な同期に適しています。
* log_callback: オプションのコールバック関数で、進捗状況やエラーを外部（この場合はGUI）に通知するために使用されます。


## 連携のポイント
このFileSyncManagerクラスは、main.pyのFileSyncAppのGUIコードと組み合わせて使用することを想定しています。

1. 比較実行ボタン: GUIの「比較実行」ボタンが押されたときに、FileSyncManagerのscan_folders()メソッドを呼び出します。

2. 結果表示: scan_folders()が完了した後、get_comparison_results()メソッドで取得した結果をGUIの比較結果エリアに表示します。
3. 同期実行ボタン: GUIの「同期実行」ボタンが押されたときに、FileSyncManagerのsync_folders()メソッドを呼び出します。この際、log_callbackにGUIのlog_messageメソッドを渡すことで、同期の進捗をログエリアに表示できます。
