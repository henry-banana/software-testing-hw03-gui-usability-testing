# Thiết kế checklist

1. Lập bảng màn hình, trạng thái bắt đầu và nguồn. Với EShop, IA-01 là chuẩn giao diện, IA-02 là biểu mẫu, IA-03 là điều hướng và IA-04 là phản hồi hoặc trạng thái. Đối chiếu các FR giao diện và FR nghiệp vụ liên quan. Khi thêm tiêu chí accessibility, ghi rõ tiêu chuẩn và phân biệt với yêu cầu SUT.
2. Tạo bản nháp AI theo từng IA. Với mỗi dòng, xác định một kết quả có thể quyết định độc lập. Nếu nhiều màn hình hoặc trạng thái có hành vi khác, tách theo kỳ vọng cần quan sát. Ghi dữ liệu và thao tác đủ để một người khác tạo lại.
3. Rà theo nhóm trạng thái và tìm phần AI bỏ sót. Kiểm tra giá trị rỗng, sai, biên, trạng thái tải, chuyển trang bằng URL trực tiếp, trạng thái sau thao tác và khả năng dùng bàn phím ở nơi áp dụng. Giữ ca có căn cứ và lý do kiểm riêng. Với tính năng chưa có yêu cầu, ghi gợi ý exploratory hoặc lý do loại khỏi phạm vi.
4. Ghi từng quyết định giữ, sửa, bỏ hoặc thêm. Mục thêm cần lý do cụ thể AI bỏ sót. Gắn người thực hiện và nguồn xác nhận thực tế. Trạng thái review của sinh viên chỉ được ghi sau khi có xác nhận của họ.

| Mã | IA | Màn hình | Nguồn | Fixture | Thao tác | Mong đợi |
|---|---|---|---|---|---|---|
| GUI-EX-01 | IA-02 | Checkout | FR-22 | Đã đăng nhập và giỏ có hàng | Nhập coupon không tồn tại rồi bấm Áp dụng | Lỗi xuất hiện phía trên nút Áp dụng. |

Điểm dừng là mỗi kỳ vọng có một cách kiểm, mỗi fixture có đường tái tạo, và tập mã ổn định đủ ngưỡng của đề. Bước nhập liệu hay vị trí file theo quy ước repo. Trình kiểm tra đi kèm đọc bảng trong mục `## Checklist`, với GUI-ID ở cột 1 và màn hình ở cột 3.

Nguồn tham khảo cách lấy hành vi quan sát được và kiểm tiêu chí giao diện. [Browser UAT Analyst](https://www.skills.sh/microsoft/cat-agent-skills/browser-uat-analyst), [Web Design Guidelines](https://www.skills.sh/vercel-labs/agent-skills/web-design-guidelines).
