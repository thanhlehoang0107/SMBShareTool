# SMBShareTool - Công cụ tạo SMB Share

<u>Version:</u> 1.0.0  
<u>Author:</u> ThanhRòm  
<u>Release Date:</u> 2025-12-16

## 📋**GIỚI THIỆU**

SMBShareTool là ứng dụng GUI giúp tạo SMB Share và cấu hình quyền NTFS một cách trực quan trên Windows. Tự động quét user/group có sẵn trên hệ thống và tích hợp **icacls** để cấp quyền NTFS.

## ✨**TÍNH NĂNG**

### <u>Tính năng chính:</u>

- 👥 **Quét user/group** - Tự động liệt kê user và group có sẵn
- 🔒 **Nhiều loại quyền NTFS** - FullControl, Modify, Read, Write, ReadExecute, ListFolder
- ✅ **Xác nhận trước khi tạo** - Hiển thị tóm tắt cấu hình
- ⚙️ **Tích hợp icacls** - Cấp quyền NTFS tự động
- 🔐 **Hidden Share** - Hỗ trợ tạo share ẩn (thêm $)

## 📚**HƯỚNG DẪN**

### <u>Yêu cầu hệ thống</u>

- **Python:** 3.7 trở lên
- **Hệ điều hành:** Windows (bắt buộc)
- **Quyền:** Administrator

### <u>Thư viện sử dụng</u>

- **tkinter:** GUI framework (có sẵn trong Python)
- **subprocess:** Chạy lệnh PowerShell và icacls

### <u>Cài đặt</u>

Không cần cài đặt thêm thư viện.

### <u>Chạy ứng dụng</u>

```bash
# Chạy với quyền Administrator
python main.py
```

> ⚠️ **Quan trọng:** Cần chạy với quyền Administrator để tạo share và cấp quyền NTFS.

### <u>Sử dụng</u>

1. Chọn thư mục muốn share
2. Nhập tên share
3. Tick "Ẩn share" nếu muốn thêm $ vào cuối tên
4. Chọn user/group được phép truy cập
5. Chọn quyền (FullControl, Modify, Read...)
6. Xem tóm tắt và nhấn "Tạo Share"

## **KIẾN TRÚC**

```
SMBShareTool/
├── main.py          # File chính chứa toàn bộ logic
└── README.md        # Tài liệu này
```

### <u>Các hàm chính</u>

| Hàm | Mô tả |
|-----|-------|
| `scan_users_groups()` | Quét user/group từ PowerShell |
| `create_share()` | Tạo SMB share bằng New-SmbShare |
| `set_ntfs_permission()` | Cấp quyền NTFS bằng icacls |
| `summarize_and_apply()` | Hiển thị tóm tắt và thực thi |

## **LỊCH SỬ PHÁT TRIỂN**

### **Version 1.0.0** - Initial Release by ThanhRòm (2025-12-16)

<details>
  <summary>INITIAL</summary>

- Giao diện Tkinter đơn giản
- Quét user/group có sẵn từ PowerShell
- Nhiều loại quyền NTFS chi tiết
- Xác nhận trước khi tạo share
- Tích hợp icacls để cấp quyền
</details>

## **LƯU Ý QUAN TRỌNG**

⚠️ **Chỉ hoạt động trên Windows**

⚠️ **Cần quyền Administrator** để:
- Tạo SMB Share (New-SmbShare)
- Cấp quyền NTFS (icacls)

## **BẢN QUYỀN**

© 2025 ThanhRòm.

Phần mềm được phát triển cho mục đích học tập và hỗ trợ công việc cá nhân.

## **LIÊN HỆ**

*Made with ❤️ by ThanhRòm*
- GitHub: [thanhlehoang0107](https://github.com/thanhlehoang0107)
- Email: thanh.lehoang0107@gmail.com
