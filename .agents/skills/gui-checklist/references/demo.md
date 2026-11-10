# Demo skill GUI trên Checkout

Prompt thử trong repo HW03.

> Dùng $gui-checklist để đối chiếu toàn bộ mục có màn hình Checkout với kết quả Chrome, Firefox và Chrome Android đã lưu. Chỉ đọc dữ liệu. Giải thích một ca Passed và một ca Failed cùng ảnh, kỳ vọng và Issue.

1. Mở `SKILL.md`, chọn nhánh đối chiếu. Mở FR-22 và checklist Checkout. Giải thích vì sao GUI-022 kiểm vị trí lỗi, và fixture cần giỏ có hàng cùng tài khoản demo.
2. Chạy lệnh bên dưới. Giải thích số mục của toàn màn hình, ba nền tảng và khác biệt verdict nếu có.
3. Mở actual của GUI-023 và GUI-022. Cho thấy nút Áp dụng bị vô hiệu khi ô mã rỗng và ảnh phản hồi coupon sai nằm dưới nút. Đối chiếu bằng chứng GUI-022 với IA02-005 trên [repo nhóm #238](https://github.com/tkob-team/eshop-sut/issues/238). Chỉ ảnh công khai dùng trong video.
4. Nếu ghi demo thực thi, dùng SUT demo đúng commit, mở Checkout từ trạng thái sạch, thực hiện lại các bước trên màn hình và ghi kết quả mới vào vùng demo riêng. Nếu dùng log có sẵn, nói rõ đây là đối chiếu lần chạy đã lưu. Hiện phần sinh viên đã xác minh và điểm cần kiểm thêm.

```powershell
python .agents/skills/gui-checklist/scripts/check_evidence.py checklist/c1-checklist.md evidence/execution/chrome.json evidence/execution/firefox.json evidence/execution/android-chrome.json --screen Checkout --min-platforms 3
```
