# 🚀 exe化の方法
## 推奨ツール: PyInstaller
最も一般的で使いやすいツールです。

1. PyInstallerのインストール
`pip install pyinstaller`

2. exeファイルの作成
プロジェクトディレクトリで以下のコマンドを実行：
```
# 基本的なexe作成
`pyinstaller main.py`

# より詳細なオプション付き（推奨）
```
pyinstaller --onefile --windowed --name="フォルダ同期アプリ" main.py
```

3. オプションの説明
* --onefile: 単一のexeファイルを作成
* --windowed: コンソールウィンドウを非表示（GUIアプリ用）
* --name: exeファイルの名前を指定

## 📁 作成されるファイル
desktop_app/
├── main.py
├── file_sync.py
├── dist/
│   └── フォルダ同期アプリ.exe  # これが実行ファイル
├── build/
└── フォルダ同期アプリ.spec

## 🔧 より高度な設定
specファイルを使用した詳細設定
```
# specファイルを生成
pyinstaller --onefile --windowed main.py

# 生成されたspecファイルを編集して再実行
pyinstaller フォルダ同期アプリ.spec
```

アイコンの追加
```
pyinstaller --onefile --windowed --icon=icon.ico --name="フォルダ同期アプリ" main.py
```

## 📝 実行手順
1. PyInstallerをインストール
2. コマンドを実行
3. distフォルダ内のexeファイルを実行

## ⚠️ 注意点
* 初回実行時: ウイルス対策ソフトが警告する場合があります
* ファイルサイズ: exeファイルは20-50MB程度になります
* 依存関係: Pythonがインストールされていない環境でも動作します

## 🎯 配布方法
* exeファイルをそのまま配布
* ZIPファイルにまとめて配布
* インストーラーを作成（より高度）
