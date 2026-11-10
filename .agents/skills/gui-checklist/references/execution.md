# Thực thi và bằng chứng GUI

## Chạy

- Ghi commit, URL, browser và phiên bản, OS, thiết bị, viewport và fixture. Với cross-platform, kiểm cả web lẫn API từ thiết bị thực trước khi thu ảnh. Tách desktop WebKit khảo sát khỏi Safari phát hành. Ghi build Firefox của Playwright đúng tên nếu dùng.
- Dùng phiên sạch và dữ liệu demo tái lập. Dùng role, label hoặc trạng thái quan sát được làm tín hiệu đợi. Nếu giữ request để quan sát loading, ghi rõ điều đó và thả request gốc. Ghi mọi thay đổi cấu hình như tunnel và ghi cả input giả lập, ví dụ phím Tab qua driver Android.
- Lưu actual trước khi đổi màn hình. Với Failed, chụp đúng trạng thái lỗi, ghi Notes khác kỳ vọng ở đâu và liên kết theo GUI-ID. Với timeout khi tạo fixture, ghi Blocked và chạy lại có kiểm soát. Giữ lần đầu riêng khi xác nhận kết quả cuối.
- Với HW03, giữ ảnh lỗi công khai dùng dữ liệu demo. Lưu riêng ảnh nộp có email sinh viên, URL và môi trường. Thu ảnh form chứa họ tên và MSSV theo đề. Kiểm ảnh trên viewport thật để tránh nội dung bị cắt.

## Đối chiếu

Chạy từ gốc repo HW03 sau khi thu log. Đối với repo khác, trỏ `--root` đến thư mục chứa các đường dẫn ảnh trong JSON. Lệnh chỉ đọc file.

```powershell
python .agents/skills/gui-checklist/scripts/check_evidence.py checklist/c1-checklist.md evidence/execution/chrome.json evidence/execution/firefox.json evidence/execution/android-chrome.json --min-items 41 --min-platforms 3
```

Mỗi log cần `platform`, `browser`, `version`, `os`, `webUrl`, `baseline`, và `results` theo hợp đồng hiện có. Mỗi ca cần `id`, `status`, `actual` cho Passed hoặc Failed, cùng `screenshot` cho Failed. Một ca có actual là mảng rỗng vẫn có thể là quan sát hợp lệ. Script kiểm tập mã, số lượt, ảnh và khác biệt verdict. Việc đủ điều kiện tính điểm của nền tảng, Notes trong Excel, nội dung ảnh và tính thật của lần chạy cần đối chiếu riêng.

Trước khi tạo Issue, tái hiện với fixture rõ, tìm điều kiện trùng và nối Issue sẵn có khi cùng triệu chứng và bước tái hiện. Lỗi mới cần kỳ vọng có nguồn, actual, ảnh, phạm vi ảnh hưởng và môi trường. Khi được phép đăng, đọc lại Issue và ảnh đính kèm. Giữ lỗi tương tự trên nhiều nền tảng dưới cùng một hồ sơ nếu bằng chứng cho thấy cùng điều kiện lỗi.

Nguồn tham khảo thao tác trình duyệt, điều tra lỗi và báo lỗi. [Playwright CLI](https://www.skills.sh/microsoft/playwright-cli/playwright-cli), [Webapp Testing](https://www.skills.sh/anthropics/skills/webapp-testing), [Diagnosing Bugs](https://www.skills.sh/mattpocock/skills/diagnosing-bugs), [Bug Reporting](https://www.skills.sh/mejbaurbahar/software-tester-skills/bug-reporting).
