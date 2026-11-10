---
name: moderated-usability
description: Lập kế hoạch, điều phối và phân tích usability test có người tham gia thật. Dùng khi cần thiết kế kịch bản và pilot, ghi think-aloud, tính SUS hoặc UEQ-S, hoặc xếp mức phát hiện từ ghi chú phiên.
---

# Moderated usability

Xác nhận sản phẩm, một flow, mục tiêu nghiên cứu, người dùng mục tiêu, dữ liệu đang có và phần được yêu cầu. Chủ nghiên cứu điều phối, xác nhận người tham gia và cung cấp bằng chứng thật. Agent có thể chuẩn bị tài liệu, kiểm dữ liệu và hỗ trợ phân tích.

| Việc cần làm | Đọc tiếp | Điểm dừng |
|---|---|---|
| Chuẩn bị kịch bản, pilot hoặc phiên chính thức | [Quy trình điều phối](references/moderation.md) | Có nhiệm vụ trung lập, fixture, tiêu chí hoàn thành, cách can thiệp và phiếu sau phiên. |
| Chấm phiếu hoặc tổng hợp quan sát thật | [Phân tích và thang đo](references/analysis.md) | Có dữ liệu hợp lệ, số phiên làm mẫu số và phát hiện truy về mã phiên. |
| Demo cách dùng skill | [Demo flow](references/demo.md) | Chỉ rõ phần đã chạy thật, phần tập dượt và bằng chứng được phép trình chiếu. |

1. Chuẩn bị nhiệm vụ theo mục tiêu của người dùng, fixture có thể reset và quy tắc hoàn thành. Chốt thang đo trước pilot.
2. Pilot trước khi thu dữ liệu chính thức. Ghi thay đổi kịch bản hoặc fixture và giữ phiên bản đã dùng cho mỗi buổi.
3. Thu bằng chứng từ người thật theo mã phiên. Ghi hành vi, lời nói, điểm dừng, mức trợ giúp và kết quả. Lưu thông tin định danh, đồng ý ghi và recording ở vùng riêng.
4. Đối chiếu phản hồi với danh sách mã phiên chính thức rồi chấm điểm. Dùng [script chấm phiếu](scripts/score_responses.py) cho SUS hoặc UEQ-S theo hợp đồng trong tài liệu phân tích. Tách nhận xét đơn lẻ, vấn đề lặp lại và lỗi tái hiện.
5. Khi thiếu phiên, consent, phiếu hoặc ghi chú, nêu chính xác phần thiếu và giới hạn kết luận. Dữ liệu tự tạo chỉ dùng kiểm script và mang nhãn demo.

Với HW03, chuẩn bị một flow riêng trong nhóm, một pilot và bảy phiên chính thức với người thật ngoài lớp. Thu phiếu sau nhiệm vụ và hỏi mở về độ rõ ràng, khắc phục lỗi, tốc độ và tin cậy.
