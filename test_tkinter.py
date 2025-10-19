# test_tkinter.py というファイルを作成して実行
import tkinter as tk

# 簡単なテストウィンドウを作成
root = tk.Tk()
root.title("Tkinterテスト")
label = tk.Label(root, text="Tkinterが正常に動作しています！")
label.pack(pady=20)
root.mainloop()
