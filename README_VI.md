<div align="center">

# ◈ HashSignCheck
### 🔐 Tính toàn vẹn tệp  ·  🛡️ Kiểm tra chữ ký số  ·  ✨ Xử lý cục bộ

[![Windows](https://img.shields.io/badge/platform-Windows%2010%2F11-0078D6?style=for-the-badge&logo=windows)](https://www.microsoft.com/windows)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Build](https://img.shields.io/github/actions/workflow/status/YOUR-GITHUB-USERNAME/HashSignCheck/build-windows.yml?branch=main&style=for-the-badge&logo=githubactions&label=Windows%20Build)](https://github.com/YOUR-GITHUB-USERNAME/HashSignCheck/actions/workflows/build-windows.yml)
[![License](https://img.shields.io/badge/license-Personal%20Use%20%26%20Support-8B5CF6?style=for-the-badge)](LICENSE)

**Bộ công cụ Windows giúp kiểm tra mã hash và chữ ký số Authenticode trong một giao diện hiện đại.**

[🚀 Tải xuống](#-tải-xuống) · [✨ Tính năng](#-tính-năng) · [🧰 Build](#-biên-dịch-từ-mã-nguồn) · [📜 Giấy phép](#-giấy-phép)

</div>

---

## 🌟 Giới thiệu

HashSignCheck giúp bạn trả lời hai câu hỏi:

- **🔎 Tệp này có giống hệt bản gốc mà mình mong đợi không?**
- **🛡️ Windows có nhận diện chữ ký số Authenticode đáng tin cậy của tệp không?**

Ứng dụng tính toán và so sánh mã hash, đọc thông tin chứng chỉ, đồng thời xuất báo cáo JSON. Nội dung tệp được xử lý ngay trên thiết bị; HashSignCheck **không tải tệp của bạn lên máy chủ**.

> [!IMPORTANT]
> Hash khớp chỉ chứng minh hai nội dung có cùng mã hash, không chứng minh tệp an toàn. Chữ ký hợp lệ có nghĩa Windows chấp nhận chữ ký theo cấu hình tin cậy hiện tại, không phải kết quả quét mã độc. Tệp không có chữ ký không đồng nghĩa với tệp độc hại.

## ✨ Tính năng

| Tính năng | Mô tả |
|---|---|
| 🔐 **10 thuật toán hash** | MD5, SHA-1, SHA-224, SHA-256, SHA-384, SHA-512, SHA3-256, SHA3-512, BLAKE2b, BLAKE2s |
| ⚡ **Tính hash một lượt đọc** | Tính các hash đã chọn bằng cách đọc tệp theo từng khối |
| 📊 **Thanh tiến trình** | Theo dõi tiến trình mà không làm treo giao diện |
| 🧪 **So sánh hash** | So sánh mã đã tính với mã bạn cung cấp |
| 📋 **Sao chép nhanh** | Sao chép một mã hoặc toàn bộ danh sách hash |
| 💾 **Báo cáo JSON** | Xuất thông tin tệp, hash và kết quả chữ ký số |
| 🛡️ **Kiểm tra Authenticode** | Đọc trạng thái chữ ký và thông tin chứng chỉ trên Windows |
| 📜 **Chi tiết chứng chỉ** | Người ký, đơn vị cấp, thumbprint, số sê-ri, thời hạn, dấu thời gian |
| 🌐 **7 ngôn ngữ** | English, Tiếng Việt, Español, Français, Deutsch, 日本語, 简体中文 |
| 🎨 **Giao diện Dark Mode** | Tông xanh đậm, màu trạng thái rõ ràng, emoji và icon riêng |
| 📴 **Xử lý cục bộ** | Tính hash không cần Internet và không tải dữ liệu tệp lên mạng |

### 🧬 Các thuật toán được hỗ trợ

MD5 · SHA-1 · SHA-224 · SHA-256 · SHA-384 · SHA-512 · SHA3-256 · SHA3-512 · BLAKE2b · BLAKE2s

> 💡 **Khuyến nghị:** Ưu tiên SHA-256, SHA-384, SHA-512, SHA3 hoặc BLAKE2 cho các tác vụ xác minh bảo mật hiện đại. MD5 và SHA-1 chỉ nên dùng cho tương thích hoặc kiểm tra tệp cũ.

## 🌐 Ngôn ngữ

- 🇺🇸 English — mặc định
- 🇻🇳 Tiếng Việt
- 🇪🇸 Español
- 🇫🇷 Français
- 🇩🇪 Deutsch
- 🇯🇵 日本語
- 🇨🇳 简体中文

Có thể đổi ngôn ngữ trực tiếp trong giao diện. Một số thông báo ít phổ biến ở các bản dịch bổ sung có thể hiển thị bằng tiếng Anh.

## 🚀 Tải xuống
> 🏷️ Trước khi publish, hãy thay `YOUR-GITHUB-USERNAME` trong badge và đường dẫn Release bằng username hoặc organization GitHub của bạn.


### 🪟 Windows EXE

Tải bản mới nhất tại trang [GitHub Releases](https://github.com/YOUR-GITHUB-USERNAME/HashSignCheck/releases/latest).

Nếu chưa có bản Release:

1. Mở tab **Actions** trên repository.
2. Chọn workflow **🪟 Build Windows EXE**.
3. Mở một lượt chạy thành công.
4. Tải artifact `HashSignCheck-Windows-*`.
5. Giải nén và chạy `HashSignCheck.exe`.

> ⚠️ Nếu EXE chưa có chứng thư ký mã thương mại, Windows SmartScreen có thể hiển thị cảnh báo. Chỉ chạy bản build mà bạn tin tưởng và nên kiểm tra mã nguồn trước khi sử dụng.

## 🧰 Biên dịch từ mã nguồn

### Yêu cầu

- Windows 10 hoặc Windows 11 để tạo EXE và kiểm tra Authenticode.
- Python 3.10 trở lên.
- Internet chỉ cần khi cài PyInstaller; lúc tính hash, ứng dụng có thể hoạt động ngoại tuyến.

### ⚡ Build nhanh

1. Cài Python và bật **Add Python to PATH**.
2. Tải hoặc clone repository.
3. Chạy `build_windows.bat`.
4. Lấy tệp tại `dist\HashSignCheck.exe`.

### 🛠️ Build thủ công

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements-build.txt
python -m PyInstaller --clean --noconfirm --onefile --windowed --name HashSignCheck --icon assets\hashsigncheck.ico src\hashsigncheck.py
```

### ▶️ Chạy mã nguồn

```powershell
python src/hashsigncheck.py
```

### 🧪 Chạy kiểm thử

```powershell
python -m unittest discover -s tests -v
```

## 🤖 GitHub Actions

- 🪟 **Build Windows EXE:** tự kiểm thử và tạo EXE khi push, tạo pull request hoặc chạy thủ công. File được đính kèm dưới dạng artifact.
- 🚀 **Build and publish release:** tạo EXE và đính kèm vào GitHub Release khi push tag, ví dụ `v1.0.0`.

## 🔒 Quyền riêng tư & bảo mật

- 📍 Hash được tính cục bộ trên thiết bị.
- 🚫 Không có mã phân tích hành vi hoặc theo dõi người dùng.
- ☁️ Không gửi nội dung tệp lên máy chủ.
- 🪟 Kết quả Authenticode do Windows PowerShell cung cấp và phụ thuộc kho chứng chỉ, chính sách, cấu hình hệ thống. Windows có thể truy vấn chứng chỉ hoặc trạng thái thu hồi theo cài đặt máy.
- 🧠 Hash và chữ ký số là tín hiệu hữu ích, không phải kết luận bảo mật toàn diện.

## 💖 Ủng hộ dự án

Mọi sự ủng hộ đều đáng quý và hoàn toàn tự nguyện!

- ⭐ Star repository để nhiều người biết đến dự án.
- 🐛 Báo lỗi kèm các bước tái hiện rõ ràng.
- 💡 Đề xuất tính năng.
- 🤝 Đóng góp mã nguồn qua pull request.
- ☕ Ủng hộ hoặc tài trợ tự nguyện nếu maintainer có bật các hình thức này.

**Bạn không cần quyên góp hay trả phí để dùng ứng dụng chính thức cho mục đích cá nhân được cho phép.** Không giả mạo dự án, xóa ghi nhận tác giả hoặc phát tán bản không chính thức như thể đó là sản phẩm của mình.

## 🤝 Đóng góp

Hoan nghênh báo lỗi, cải thiện tài liệu, bản dịch và mã nguồn. Vui lòng đọc [CONTRIBUTING.md](CONTRIBUTING.md) trước khi gửi pull request.

## 📜 Giấy phép

HashSignCheck sử dụng **Personal Use & Community Support License (PUCSL) v1.0**. Giấy phép cho phép sử dụng cá nhân, phi thương mại và chỉnh sửa riêng tư; đồng thời khuyến khích sự ủng hộ tự nguyện từ cộng đồng.

Không cho phép tự ý phân phối lại, bán, cấp phép lại, khai thác thương mại, đạo văn hoặc nhận vơ dự án là của mình. Xem đầy đủ tại [LICENSE](LICENSE).

> ⚖️ Đây là giấy phép tùy chỉnh dạng source-available, không phải giấy phép mã nguồn mở được OSI phê duyệt. Nếu cần quyền sử dụng thương mại hoặc phân phối lại, hãy xin phép maintainer bằng văn bản.

---

<div align="center">

### ◈ HashSignCheck — Kiểm chứng tệp bằng bằng chứng. 🔐

**Cảm ơn bạn đã sử dụng và ủng hộ dự án!** 💙

</div>
