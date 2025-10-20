# 🚀 GitHub配布の手順
## 1. GitHubリポジトリの作成
1. GitHub.comにアクセス
2. 「New repository」をクリック
3. リポジトリ名: folder-sync-app（例）
4. 説明: フォルダ同期アプリ - Python Tkinter
5. Publicを選択
6. 「Create repository」をクリック

## 2. ローカルでGitリポジトリを初期化
```
# プロジェクトディレクトリで実行
git init
git add .
git commit -m "Initial commit: フォルダ同期アプリ"
```

## 3. GitHubリポジトリと接続
```
git remote add origin https://github.com/あなたのユーザー名/folder-sync-app.git
git branch -M main
git push -u origin main
```


# 📁 配布用ファイル構成
## 必要なファイル
folder-sync-app/
├── main.py                 # メインアプリケーション
├── file_sync.py           # ファイル同期ロジック
├── requirements.txt       # 依存関係
├── README.md             # プロジェクト説明
├── LICENSE               # ライセンス
├── dist/                 # exeファイル（オプション）
│   └── フォルダ同期アプリ.exe
└── .gitignore            # Git除外設定

## README.mdの作成
```
# フォルダ同期アプリ

デスクトップ上の2つのフォルダを比較して、ファイルを同期するPythonアプリケーションです。

## 機能

- フォルダAとフォルダBの比較
- 新規ファイルのコピー
- 更新されたファイルの上書き
- 個別ファイルのスキップ機能
- 操作前の確認ダイアログ

## 使用方法

1. フォルダA（コピー元）とフォルダB（コピー先）を選択
2. 「比較実行」ボタンをクリック
3. 比較結果を確認
4. 必要に応じてファイルをスキップ
5. 「同期実行」ボタンで同期を実行

## インストール

### Python環境での実行

```bash
git clone https://github.com/あなたのユーザー名/folder-sync-app.git
cd folder-sync-app
python main.py
```

### exeファイルでの実行

`dist/フォルダ同期アプリ.exe`をダウンロードして実行

## 要件

- Python 3.7以上
- Tkinter（標準ライブラリ）

## ライセンス

MIT License
```

# exeファイルでの実行
dist/フォルダ同期アプリ.exeをダウンロードして実行


# 要件
* Python 3.7以上(Python 3.13.5でOK)
* Tkinter（標準ライブラリ）


# ライセンス
MIT License
```
### **requirements.txtの更新*ンは標準ライブラリの用
# 追加の依存関プシ係は不要

# 開発用（オプシン）
# pyinstal=5.0.0
```

# .gitignoreの作成
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# PyInstaller
*.manifest
*.spec

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

# 🎯 配布のメリット
* オープンソース: コードを公開して学習に貢献
* バージョン管理: 更新履歴を管理
* Issue/PR: バグ報告や機能追加の提案
* ダウンロード: 他の人が簡単に利用可能


