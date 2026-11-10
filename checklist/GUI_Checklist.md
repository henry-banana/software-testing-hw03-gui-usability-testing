# GUI Checklist C1

| Hiện vật | Nội dung |
|---|---|
| [GUI_Checklist.xlsx](GUI_Checklist.xlsx) | Workbook chính. Tab Checklist chứa thiết kế, tab Execution chứa kết quả theo nền tảng. |
| [c1-checklist.md](c1-checklist.md) | Thiết kế Markdown, fixture, nguồn và 67 mục kiểm. |
| [Test summary](../reports/c1-test-summary.md) | Kết quả theo nền tảng, IA và màn hình. |
| [Bằng chứng thực thi](../evidence/README.md) | Log, ảnh Failed và đối chiếu Issues. |

Trong tab Checklist, Origin ghi Student added cho 67 mục do sinh viên viết với AI hỗ trợ câu chữ. Cột Why AI missed the item ghi lý do cho 53 mục mở rộng so với bản nháp. Các mục triển khai gợi ý đã có để trống cột này.

## Cách đọc workbook

- Tab Checklist có 67 GUI-ID. Mỗi dòng ghi màn hình, IA, nguồn yêu cầu, fixture, thao tác và kỳ vọng. Dòng có lý do ở cột cuối là mục mở rộng so với gợi ý ban đầu.
- Tab Execution có 268 dòng kết quả, gồm 201 lượt chính thức P1 đến P3 và 67 lượt khảo sát X1. Mỗi dòng ghi actual, verdict và nền tảng. 144 dòng Failed có Notes, ảnh và mã Issue, gồm 108 dòng trên ba nền tảng chính.
- Cột Failed screenshot dùng đường dẫn dưới `evidence/screenshots/`. Dòng Platform screenshot dùng đường dẫn dưới thư mục `submission-evidence/` của gói Moodle. Mã P1, P2 và P3 lần lượt trỏ tới Chrome Windows, Firefox Windows và Chrome Android.
