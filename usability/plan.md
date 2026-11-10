# Kế hoạch usability và kịch bản

| Trường | Nội dung |
|---|---|
| Người điều phối và ngày | Tống Dương Thái Hòa. Dữ liệu hai form và study ghi ngày 10/11/2026. |
| SUT | EShop web, baseline `85af3ba875c88283615e22cb108f13e2fccaf0e9`. Phiên bản study dùng cùng catalog và luồng mua hàng, với API cùng origin và giới hạn các thao tác ngoài phiên. |
| Flow | Tìm sản phẩm, chọn đúng một chiếc, dùng mã giảm giá và hoàn tất đơn demo. Hồ sơ này chỉ phân tích luồng mua hàng. |
| Người dùng mục tiêu | Người từng mua hoặc có nhu cầu mua hàng trực tuyến, ngoài lớp CSC13003. Tuyển 7 người thật cho phiên chính thức và một người chạy pilot trước. |
| Mục tiêu | Quan sát khả năng tìm đúng món, xác nhận số lượng và giá, hiểu phản hồi mã giảm giá và nhận biết trạng thái đặt đơn. |
| Điểm bắt đầu và fixture | Mỗi phiên dùng một tài khoản demo riêng. Mở trang bằng cửa sổ riêng tư, đăng nhập trước khi bắt đầu tính giờ và mở Trang chủ với giỏ trống. Đưa mã giảm giá cùng nhiệm vụ. |
| Thiết bị và reset | Ưu tiên Chrome trên máy tính. Ghi thiết bị và browser thật. Đóng cửa sổ riêng tư sau mỗi phiên. Dùng tài khoản tiếp theo và xác nhận giỏ trống. |
| Thời lượng | Dự kiến 10 đến 15 phút mỗi phiên theo quy trình. Bộ dữ liệu hiện có không đủ để tổng hợp thời lượng thực tế theo phiên. |
| Phiên bản | V1 dùng làm kịch bản cơ sở. Luồng VIP100 đã chạy thử kỹ thuật. |

## Kịch bản đọc cho người tham gia

> Bạn muốn mua một chiếc bàn phím cơ Keychron Q1 làm quà. Bạn có tối đa 3.950.000 đồng và một mã ưu đãi là VIP100. Hãy đặt một chiếc trên EShop trong ngân sách và dừng khi bạn thấy website xác nhận đơn. Đây là cửa hàng mô phỏng. Trong lúc làm, bạn hãy nói ra điều mình đang tìm, mình mong đợi gì và điều gì khiến bạn phân vân.

## Ghi chú cho người điều phối

1. Giới thiệu đang đánh giá website và hỏi riêng về đồng ý ghi màn hình và ghi âm. Dùng tài khoản đã cấp, giấu mật khẩu khi ghi. Chỉ chia sẻ thông tin demo.
2. Sau khi vào Trang chủ, đọc nguyên kịch bản và bắt đầu bấm giờ. Ghi thời điểm, màn hình, lời nói, thao tác lặp, phản hồi của UI và mức trợ giúp.
3. Nếu im lặng hoặc đứng yên lâu, hỏi trung lập như "Bạn đang nghĩ gì ở bước này?". Nếu sau khoảng 90 giây vẫn kẹt ở cùng bước, hỏi họ muốn tiếp tục thế nào. Khi họ cần trợ giúp cụ thể để tiếp tục, ghi lời trợ giúp và đánh dấu có hỗ trợ.
4. Kết thúc khi người tham gia nhận ra xác nhận đơn, nói dừng hoặc hết mốc 8 phút cho nhiệm vụ. Thu SUS ngay sau thao tác, rồi hỏi mở và xác nhận đã ghi đúng quan sát.
5. Ghi theo mã phiên và dùng [phiếu sau phiên](instruments.md). Ghi pilot tại [pilot.md](pilot.md) và lưu riêng thông tin xác minh có che số theo đề.

## Tiêu chí nội bộ

| Kết quả | Cách xác định |
|---|---|
| Hoàn thành độc lập | Đặt đúng một Keychron Q1, mã VIP100 được áp dụng, tổng 3.900.000 đồng và nhận ra thông báo xác nhận mà không cần chỉ đường. |
| Hoàn thành có trợ giúp | Đạt đúng kết quả sau khi người điều phối chỉ vị trí hoặc nói cụ thể bước tiếp theo. |
| Chưa hoàn thành | Sai sản phẩm, số lượng, tổng vượt ngân sách, chưa thấy xác nhận hoặc bỏ cuộc. Ghi trạng thái cuối và lý do quan sát được. |

Giá và kết quả chuẩn ở đây dùng để đối chiếu nội bộ. Hồ sơ dùng mã P01 đến P07. Phản hồi phiếu và kết quả lưu được trình bày tách riêng. Thời lượng và hỗ trợ theo phiên được ghi nhận khi có nguồn trực tiếp.

## Đối chiếu sau thu thập

Dữ liệu lưu cho thấy bốn tài khoản dùng VIP100 và ba tài khoản dùng SAVE10. Kịch bản này mô tả đề cơ sở. Bản ghi đơn cho biết mã dùng theo tài khoản. Biến thể đề thực tế không được suy ra từ mã cuối. [Phân tích thực tế](analysis.md).
