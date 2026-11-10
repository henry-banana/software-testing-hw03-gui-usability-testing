# CSC13003 HW03 - GUI and Usability Testing

| Thông tin | Giá trị |
|---|---|
| Sinh viên | Tống Dương Thái Hòa |
| MSSV | 23120262 |
| Bài tập | HW03-AI, cá nhân |
| EShop SUT | `85af3ba875c88283615e22cb108f13e2fccaf0e9` |
| Phạm vi GUI | C1 Web mua hàng, màn hình chính Checkout |
| Phạm vi usability | Tìm sản phẩm, thêm giỏ, áp dụng mã giảm giá và đặt đơn demo trên EShop |
| Hạn nộp | Xem link nộp trên Moodle |

## Hồ sơ bài làm

- [Báo cáo chính](23120262_Report.md) ghi thiết kế, quy trình, kết quả và bằng chứng.
- [GUI Checklist](checklist/GUI_Checklist.md) gồm thiết kế chi tiết và [Excel](checklist/GUI_Checklist.xlsx) với kết quả theo nền tảng.
- [Task 2](usability/README.md) có kịch bản, hồ sơ P01 đến P07, điểm SUS, đối chiếu đơn và video.
- [Task 3](cross-platform/README.md) ghi 3 nền tảng, kết quả P3 trên điện thoại thật và đối chiếu theo GUI-ID.
- [Hướng dẫn lưu bằng chứng](evidence/README.md) liên kết ảnh, mục checklist và phiên usability.
- [Nhật ký AI](ai-audit/AI-LOG.md), [AI-02 Audit Report và Critique](<ai-audit/[AI-02] - FIT@HCMUS - AI Audit Report_Vn.md>), [AI-03 Disclosure](<ai-audit/[AI-03] - FIT@HCMUS - AI Disclosure Form_Vn.md>) và [AI-05 Privacy Checklist](<ai-audit/[AI-05] - FIT@HCMUS - AI Privacy Checklist_Vn.md>).

## Test summary

| Chỉ số | Kết quả |
|---|---|
| Số màn hình GUI đã kiểm thử | 4 màn hình và navbar khách |
| Số flow usability đã đánh giá | 1 luồng mua hàng và áp dụng mã giảm giá |
| Số mục GUI thiết kế | 67 |
| Số mục GUI đã chạy, Passed, Failed | 67 mục duy nhất, 31 Passed và 36 Failed trên mỗi nền tảng theo đề |
| Số lượt trên P1, P2 và P3 | 201 lượt, 93 Passed và 108 Failed |
| P3 theo đề | Chrome Android trên POCO X7 Pro, Android 16. 67 mục, 31 Passed và 36 Failed. |
| Khảo sát WebKit Windows | 67 lượt, 31 Passed và 36 Failed |
| Số điều kiện lỗi | 36 trên repo nhóm, gồm 19 Issue C1 và 17 điều kiện trùng Issue đã có |
| Dữ liệu usability | 7 người thực hiện luồng theo xác nhận của sinh viên. Có 7 phiếu hợp lệ và 7 đơn lưu. SUS trung bình 55,0/100. |
| Video demo Agent Skills | [YouTube](https://youtu.be/_hZwG7ia6PY) và [chỉ mục video](Video_Links.md) |

[Test summary theo IA và màn hình](reports/c1-test-summary.md), [Bug index](bugs/bug-reports.md), [Đối chiếu GitHub Issues](evidence/github-issues/README.md), [Git log](git-commit-log.txt).

## Tự đánh giá

| Mục | Tiêu chí | Điểm tối đa | Điểm tự đánh giá | Căn cứ |
|---|---|---:|---:|---|
| 1 | GUI checklist, thực thi và báo lỗi | 30 | 30 | [67 mục, kết quả, 36 điều kiện lỗi](reports/c1-test-summary.md). |
| 2 | Kịch bản usability, 7 buổi và phân tích | 40 | 40 | [7 phiếu SUS, dữ liệu đơn và video](usability/README.md). [Phạm vi bằng chứng pilot](usability/pilot.md). |
| 3 | Cross-browser và cross-platform trên ít nhất 3 nền tảng | 20 | 20 | [201 lượt trên 3 nền tảng](cross-platform/README.md). |
| 4 | Agent Skills | 10 | 10 | Hai skill, kết quả đối chiếu và [video demo](https://youtu.be/_hZwG7ia6PY). |
| | Tổng tự đánh giá | 100 | 100 | Điểm tự đánh giá của sinh viên. |
