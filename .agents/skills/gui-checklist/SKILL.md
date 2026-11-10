---
name: gui-checklist
description: Thiết kế hoặc review GUI checklist theo đặc tả, thực thi Playwright trên các nền tảng đã chốt và đối chiếu kết quả với ảnh lỗi. Dùng khi cần thiết kế IA-01 đến IA-04, chạy lại ca GUI hoặc so sánh kết quả cross-browser.
---

# GUI checklist

Chốt màn hình, trạng thái người dùng, nguồn kỳ vọng, commit SUT và nền tảng được phép dùng. Hỏi phần còn thiếu khi nó có thể đổi phạm vi hoặc verdict. Một yêu cầu thiết kế chỉ tạo ca ở trạng thái Not Run. Một yêu cầu đối chiếu có thể dùng log thật đã tồn tại.

| Việc cần làm | Đọc tiếp | Điểm dừng |
|---|---|---|
| Thiết kế hoặc rà bản nháp AI | [Thiết kế checklist](references/design.md) | Mỗi ca có kỳ vọng quan sát được, nguồn, fixture và mã ổn định. |
| Chạy, chạy lại hoặc đối chiếu nền tảng | [Thực thi và bằng chứng](references/execution.md) | Có kết quả theo GUI-ID, lỗi môi trường được tách riêng, mọi Failed có Notes và ảnh. |
| Demo skill trên một màn hình trọn vẹn | [Demo Checkout](references/demo.md) | Thấy từ yêu cầu và fixture đến kết quả, ảnh, Issue và phần người dùng rà soát. |

1. Thiết kế theo trạng thái và hành vi quan sát được. Chốt kỳ vọng trước khi xem kết quả thực tế. Giữ bản nháp AI và lưu thay đổi theo GUI-ID.
2. Trước khi chạy cả bộ, xác minh ít nhất một fixture và một đường lưu bằng chứng. Chạy đúng môi trường đã ghi, đợi trạng thái cần quan sát và ghi actual từ lần chạy thật.
3. Phân loại Passed, Failed và Blocked. Đối chiếu lại các lỗi fixture hoặc công cụ trước khi kết luận về SUT. Khi chạy lại, lưu cả lần đầu và kết quả dùng để tổng hợp.
4. So khớp mã checklist, Excel, log, ảnh và Issue. Khi dùng hợp đồng JSON của EShop, chạy [trình kiểm tra bằng chứng](scripts/check_evidence.py). Rà Notes và nhận diện trong ảnh riêng bằng mắt sau khi script báo đủ cấu trúc.

Với HW03, giữ hơn 40 mục cho toàn bộ phạm vi đã chọn, bao phủ bốn IA và dùng cùng tập mã cho các nền tảng. Ghi nền tảng khảo sát riêng khỏi ba nền tảng tính theo đề.
