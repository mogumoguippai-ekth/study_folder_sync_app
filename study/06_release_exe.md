# 🚀 GitHubリリースの作成手順
## 1. GitHubリポジトリにアクセス
1. 作成したGitHubリポジトリのページに移動
2. 「Releases」(右側にある)をクリック
3. 「Create a new release」をクリック

## 2. リリース情報を入力
### 基本情報
* Tag version: v1.0.0（例）
* Release title: フォルダ同期アプリ v1.0.0
* Description: リリースの説明を記入

### 説明文の例
```
## フォルダ同期アプリ v1.0.0

### 新機能
- フォルダAとフォルダBの比較機能
- 新規ファイルのコピー機能
- 更新されたファイルの上書き機能
- 個別ファイルのスキップ機能
- 操作前の確認ダイアログ

### 使用方法
1. exeファイルをダウンロード
2. ダブルクリックで実行
3. フォルダA（コピー元）とフォルダB（コピー先）を選択
4. 比較・同期を実行

### システム要件
- Windows 10/11
- 追加ソフトウェア不要
```

## 3. exeファイルをアップロード
### 方法1: ドラッグ&ドロップ
1. 「Attach binaries」エリアにフォルダ同期アプリ.exeをドラッグ&ドロップ

###方法2: ファイル選択
1. 「Attach binaries」の「Choose your files」をクリック
2. dist/フォルダ同期アプリ.exeを選択

## 4. README.txtとLICENSE.txtをアップロード
### README.txtの作成（オプション）
```
フォルダ同期アプリ v1.0.0
========================

使用方法:
1. フォルダA（コピー元）とフォルダB（コピー先）を選択
2. 「比較実行」ボタンをクリック
3. 比較結果を確認
4. 必要に応じてファイルをスキップ
5. 「同期実行」ボタンで同期を実行

注意事項:
- 重要なファイルは事前にバックアップを取ってください
- 同期前に確認ダイアログが表示されます

問題が発生した場合:
- GitHubのIssuesページで報告してください
- https://github.com/あなたのユーザー名/folder-sync-app
```

### LICENSE.txtをアップロード
```
MIT License

Copyright (c) 2024 [あなたの名前]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 5. リリースを公開
1. 「Publish release」をクリック
2. リリースが公開される

## 📁 推奨ファイル構成
### リリース用ファイル
v1.0.0/
├── フォルダ同期アプリ.exe    # メインのexeファイル
├── README.txt              # 使用方法（オプション）
└── LICENSE.txt             # ライセンス（オプション）
