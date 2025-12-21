import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
# ========== CẤU HÌNH HIỂN THỊ THÔNG BÁO KHỞI ĐỘNG ==========
SHOW_STARTUP_INFO = True  # Đặt False để tắt thông báo

APP_INFO = {
    "name": "SMBShareTool v1.0.0",
    "description": "Tạo SMB Share nâng cao",
    "features": [
        "Quét user/group có sẵn",
        "Nhiều loại quyền NTFS",
        "Xác nhận trước khi tạo",
        "icacls integration"
    ],
    "author": "ThanhRòm"
}

def show_startup_info(parent=None):
    """
    Hiển thị hộp thoại giới thiệu ứng dụng khi khởi động.
    Nếu có parent, dialog sẽ căn giữa trên parent.
    """
    if not SHOW_STARTUP_INFO:
        return
    
    msg = f"📁 {APP_INFO['name']}\n\n"
    msg += f"📝 {APP_INFO['description']}\n\n"
    msg += "✨ Tính năng:\n"
    for f in APP_INFO['features']:
        msg += f"  • {f}\n"
    msg += f"\n👤 Tác giả: {APP_INFO['author']}"
    
    if parent:
        dialog = tk.Toplevel(parent)
        dialog.title("Giới thiệu ứng dụng")
        dialog.transient(parent)
        dialog.grab_set()
        dialog.resizable(False, False)
        
        frame = ttk.Frame(dialog, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frame, text=msg, justify=tk.LEFT, font=("Segoe UI", 10)).pack(pady=10)
        ttk.Button(frame, text="OK", command=dialog.destroy, width=15).pack(pady=10)
        
        dialog.update_idletasks()
        x = parent.winfo_x() + (parent.winfo_width() // 2) - (dialog.winfo_width() // 2)
        y = parent.winfo_y() + (parent.winfo_height() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        dialog.wait_window()
    else:
        messagebox.showinfo("Giới thiệu ứng dụng", msg)
# ============================================================

# =========================
# Hàm quét user và group hiện có
# =========================
def scan_users_groups():
    try:
        users = subprocess.check_output(
            ["powershell", "Get-LocalUser | Select-Object -ExpandProperty Name"],
            shell=True
        ).decode().split()
        groups = subprocess.check_output(
            ["powershell", "Get-LocalGroup | Select-Object -ExpandProperty Name"],
            shell=True
        ).decode().split()
        return users, groups
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không quét được user/group: {e}")
        return [], []

# =========================
# Hàm tạo share SMB
# =========================
def create_share(name, path, access, perm):
    # Quyền share: FullAccess hoặc ReadAccess
    if perm in ["FullControl", "Modify", "Write"]:
        permission = "FullAccess"
    else:
        permission = "ReadAccess"

    cmd = [
        "powershell",
        "-Command",
        f'New-SmbShare -Name "{name}" -Path "{path}" -{permission} "{access}" -Force'
    ]
    subprocess.run(cmd, shell=True)

# =========================
# Hàm chỉnh NTFS quyền bằng icacls
# =========================
def set_ntfs_permission(path, access, perm):
    # Map quyền chi tiết sang icacls
    perm_map = {
        "FullControl": "F",
        "Modify": "M",
        "Read": "R",
        "Write": "W",
        "ReadExecute": "RX",
        "ListFolder": "L"
    }
    code = perm_map.get(perm, "R")
    cmd = f'icacls "{path}" /grant "{access}:(OI)(CI){code}" /T'
    subprocess.run(cmd, shell=True)

# =========================
# Hàm hiển thị tóm tắt trước khi thực thi
# =========================
def summarize_and_apply():
    path = entry_path.get()
    name = entry_name.get()
    if var_hidden.get() and not name.endswith("$"):
        name += "$"
    access = combo_access.get()
    perm = combo_perm.get()

    summary = f"""
Bạn sắp tạo share với cấu hình sau:

- Share name: {name}
- Thư mục: {path}
- Group/User: {access}
- Quyền: {perm}

Điều này sẽ tạo SMB share và cấp NTFS permission tương ứng.
"""
    if messagebox.askyesno("Xác nhận", summary + "\nBạn có muốn tiếp tục?"):
        try:
            create_share(name, path, access, perm)
            set_ntfs_permission(path, access, perm)
            messagebox.showinfo("Thành công", f"Đã tạo share {name} cho {access} với quyền {perm}")
        except Exception as e:
            messagebox.showerror("Lỗi", str(e))

# =========================
# Hàm chọn thư mục
# =========================
def browse_folder():
    folder = filedialog.askdirectory()
    if folder:
        entry_path.delete(0, tk.END)
        entry_path.insert(0, folder)

# =========================
# Tạo giao diện Tkinter
# =========================
root = tk.Tk()
root.title("Cấu hình Share SMB nâng cao")

# Quét user/group
users, groups = scan_users_groups()
all_accounts = users + groups if users or groups else ["Everyone"]

# Chọn thư mục
tk.Label(root, text="Thư mục/ổ muốn share:").grid(row=0, column=0, sticky="w")
entry_path = tk.Entry(root, width=40)
entry_path.grid(row=0, column=1)
tk.Button(root, text="Chọn...", command=browse_folder).grid(row=0, column=2)

# Tên share
tk.Label(root, text="Tên share:").grid(row=1, column=0, sticky="w")
entry_name = tk.Entry(root, width=20)
entry_name.grid(row=1, column=1)

var_hidden = tk.BooleanVar()
tk.Checkbutton(root, text="Ẩn share (thêm $)", variable=var_hidden).grid(row=1, column=2)

# Chọn user/group
tk.Label(root, text="Người dùng/nhóm:").grid(row=2, column=0, sticky="w")
combo_access = ttk.Combobox(root, values=all_accounts, width=20)
combo_access.set("Everyone")
combo_access.grid(row=2, column=1)

# Chọn quyền
tk.Label(root, text="Quyền:").grid(row=3, column=0, sticky="w")
combo_perm = ttk.Combobox(root, values=["FullControl","Modify","Read","Write","ReadExecute","ListFolder"], width=20)
combo_perm.set("Read")
combo_perm.grid(row=3, column=1)

# Nút tạo share
tk.Button(root, text="Tạo Share", command=summarize_and_apply).grid(row=4, column=1, pady=10)

# Hiển thị thông báo khởi động sau khi UI tải xong
root.after(100, lambda: show_startup_info(root))

root.mainloop()
