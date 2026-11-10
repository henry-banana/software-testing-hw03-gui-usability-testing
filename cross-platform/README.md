# Task 3 - Cross-browser và cross-platform

| Mã | Browser | OS và thiết bị | Đã chạy | Passed | Failed | Blocked |
|---|---|---|---:|---:|---:|---:|
| P1 | Google Chrome 157.0.8103.38 | Windows 10.0.26300 | 67 | 31 | 36 | 0 |
| P2 | Firefox 159.0, build của Playwright | Windows 10.0.26300 | 67 | 31 | 36 | 0 |
| P3 | Google Chrome Android 156.0.8078.80 | Android 16, POCO X7 Pro (2412DPC0AG) | 67 | 31 | 36 | 0 |
| X1 | WebKit 27.2, khảo sát bổ sung | Windows 10.0.26300 | 67 | 31 | 36 | 0 |

P1 đến P3 có 201 lượt thực thi hợp lệ, gồm 93 Passed và 108 Failed. Kết quả X1 được thống kê riêng.

## Lượt P3

| Trường | Giá trị |
|---|---|
| SUT và URL | Commit `85af3ba875c88283615e22cb108f13e2fccaf0e9`, `http://localhost:5173` |
| Dữ liệu và viewport | 5 sản phẩm seed, tài khoản demo, context riêng cho từng ca. Viewport CSS 375 x 738, locale en-US. |
| Thực thi | 17:11:41 đến 17:13:34 ngày 2026-11-10, UTC+07:00. Điện thoại vật lý do sinh viên kết nối USB. Codex chạy Playwright qua Chrome DevTools Protocol và ADB reverse cho web 5173, API 3000. |
| Kết quả theo mã | [Báo cáo](../evidence/execution/android-chrome.md), [JSON gốc và lần chạy lại](../evidence/execution/android-chrome.json), [Excel](../checklist/GUI_Checklist.xlsx). |
| Ảnh lỗi công khai | [36 ảnh theo GUI-ID](../evidence/screenshots/android-chrome/). |
| Ảnh nộp riêng | `hw03/.local/submission-evidence/android-chrome/` chứa 36 ảnh Failed có email sinh viên, ảnh xác nhận Checkout và ảnh form có họ tên, MSSV. |

## Đối chiếu P1, P2 và P3

- Kết quả Passed hoặc Failed khớp ở cả 67 GUI-ID. Cả 36 điều kiện Failed trên P3 đã có mục trong [bug index](../bugs/bug-reports.md).
- GUI-022 có chênh lệch vị trí giữa hai viewport. Hộp lỗi nằm dưới nút Áp dụng 72 CSS px trên Android và 50 CSS px trên Chrome Windows. Cả hai Failed cùng tiêu chí FR-22. [Ảnh P3](../evidence/screenshots/android-chrome/GUI-022.png), [bug IA02-005](../bugs/IA02-005.md).
- GUI-015 bị timeout ở fixture đăng nhập trong lượt đầu. Kết quả chạy lại là Passed, focus đi qua nút Áp dụng rồi nút Xác Nhận Thanh Toán. Ca Tab trên Android dùng đầu vào bàn phím qua Playwright. [Dữ liệu chạy lại](../evidence/execution/android-chrome.json).


## Điều kiện kiểm soát và cách đọc bằng chứng

1. Mỗi nền tảng dùng cùng commit, dữ liệu seed và mã kiểm. Giỏ và trạng thái đăng nhập được dựng theo fixture trước mỗi ca.
2. Chỉ các kết quả cuối với expected và actual hợp lệ đi vào số liệu chính. Riêng GUI-015 trên P3 giữ cả lượt timeout và lượt chạy lại để truy vết.
3. So sánh tập mã Passed và Failed giữa ba nền tảng. Đối chiếu tiếp thông báo, vị trí hoặc trạng thái khi khác kích thước viewport. Lỗi lặp lại theo mã được liên kết tới cùng Issue.
4. Bộ ảnh công khai lưu một ảnh trên mỗi mục Failed và nền tảng. Bộ Moodle lấy ảnh có email của từng môi trường chính và ảnh xác nhận có họ tên, MSSV từ vùng riêng.
5. WebKit Windows là lần khảo sát bổ sung. Kết luận đồng nhất chỉ áp dụng với ba môi trường chính và bộ checklist đã thực thi.
