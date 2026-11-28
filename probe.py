import sys, platform, tkinter as tk
from tkinter import ttk
smoke = "--smoke" in sys.argv
print("python", sys.version.split()[0], "tk", tk.TkVersion, platform.platform())
root = tk.Tk()
root.title("Windows Tk probe")
root.geometry("560x420+20+20")
samples = ["فاتورة 12345 غير مؤكد", "Approved موافقة", "مراجعة الفاتورة", "خطأ في السن 26"]
tk.Label(root, text=samples[0], font=("Segoe UI", 16)).pack(pady=4)
e = tk.Entry(root, font=("Segoe UI", 14), justify="right"); e.insert(0, samples[1]); e.pack(fill="x", padx=10)
t = tk.Text(root, height=4, font=("Segoe UI", 14)); t.insert("1.0", samples[2] + "\n" + samples[3]); t.pack(fill="x", padx=10, pady=4)
tv = ttk.Treeview(root, columns=("a", "b"), show="headings", height=4)
tv.heading("a", text="الحالة"); tv.heading("b", text="Invoice")
for i, s in enumerate(samples): tv.insert("", "end", values=(s, 400000 + i))
tv.pack(fill="x", padx=10)
root.update_idletasks(); root.update()
print("mapped", root.winfo_ismapped(), "size", root.winfo_width(), root.winfo_height())
try:
    from PIL import ImageGrab
    img = ImageGrab.grab(bbox=(root.winfo_rootx(), root.winfo_rooty(), root.winfo_rootx()+root.winfo_width(), root.winfo_rooty()+root.winfo_height()))
    img.save("tk_probe_shot_" + ("exe" if smoke else "py") + ".png"); print("screenshot ok", img.size)
except Exception as ex:
    print("screenshot failed", repr(ex))
root.destroy(); print("done")
