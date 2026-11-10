# Phân tích Task 2

## Nguồn và cách đối chiếu

Sinh viên xác nhận đã cấp tài khoản cho bảy người thực hiện luồng và cung cấp video ghi màn hình. Ghép Form 1 và Form 2 theo mã P01 đến P07. Mỗi form có đúng một dòng cho mỗi mã. Cả 7 người xác nhận tham gia và tự khai ngoài lớp. Năm người tự khai ngoài IT hoặc testing, hai người làm trong lĩnh vực này. Form 1 có đủ họ tên và liên hệ cho bảng nộp riêng. P08 là tài khoản dự phòng, không có phiếu trong tập phân tích.

Dùng dữ liệu đơn và lượt sử dụng coupon từ SQLite của môi trường study để kiểm tra kết quả lưu. Hai bảng liên kết qua tài khoản demo. Khi so thứ tự sự kiện, đổi thời gian SQLite từ UTC sang UTC+07:00. File Excel không ghi múi giờ, nên giờ trong form được đọc theo giờ địa phương của study. SQLite lưu tổng và trạng thái đơn, còn lượt dùng mã nằm ở bảng riêng. Dữ liệu này xác minh có đơn và có dùng mã trên cùng tài khoản. Dữ liệu chi tiết sản phẩm, số lượng, thao tác, lời điều phối và việc người tham gia nhận ra thông báo cần quan sát trực tiếp. [Dữ liệu đơn và coupon](../evidence/usability/study-orders.json), [phản hồi SUS theo mã](responses.csv), [video Task 2](https://youtu.be/FxEnlF9xup0).

## Mức bao phủ bằng chứng và consent

| Kiểm tra | Kết quả |
|---|---|
| Ghép dữ liệu | Hai form khớp đủ bảy mã. 70 giá trị trong CSV khớp từng câu của Form 2. |
| Ngoài lớp và lĩnh vực | Bảy người tự khai ngoài lớp. Năm người ngoài IT hoặc testing, hai người trong lĩnh vực. |
| Kinh nghiệm bán hàng, quản lý cửa hàng hoặc đơn | Hai người chưa từng, năm người có ít kinh nghiệm theo Form 1. |
| Lựa chọn ghi | Năm người đồng ý ghi màn hình, bốn người đồng ý ghi giọng nói, ba người đồng ý ghi khuôn mặt. Số phiếu đồng ý không dùng để suy ra số phiên thực tế xuất hiện trong video. |

## Kết quả từng phiên

| Phiên | Đơn demo | Mã đã dùng | Tổng lưu, đồng | Đối chiếu ngân sách | SUS |
|---|---:|---|---:|---|---:|
| [P01](sessions/P01.md) | 2 | VIP100 | 3.900.000 | Trong ngân sách, khớp tổng và mã mục tiêu | 82,5 |
| [P02](sessions/P02.md) | 3 | VIP100 | 3.900.000 | Trong ngân sách, khớp tổng và mã mục tiêu | 42,5 |
| [P03](sessions/P03.md) | 4 | VIP100 | 3.900.000 | Trong ngân sách, khớp tổng và mã mục tiêu | 45,0 |
| [P04](sessions/P04.md) | 5 | SAVE10 | 40.000.000 | Vượt ngân sách | 50,0 |
| [P05](sessions/P05.md) | 6 | SAVE10 | 60.000.000 | Vượt ngân sách | 60,0 |
| [P06](sessions/P06.md) | 7 | SAVE10 | 450.000.000 | Vượt ngân sách | 47,5 |
| [P07](sessions/P07.md) | 8 | VIP100 | 3.900.000 | Trong ngân sách, đơn ghi sau phiếu SUS | 57,5 |

Cả 7 tài khoản có đơn demo ở trạng thái pending. Bốn đơn khớp tổng và mã ưu đãi trong kịch bản cơ sở, ba đơn vượt ngân sách. Với P07, đơn được lưu sau khi nộp SUS. Tỷ lệ hoàn thành đầy đủ theo định nghĩa kịch bản, thời lượng và số phiên hoàn thành độc lập chưa xác định được từ bộ dữ liệu hiện có.

## Tính điểm SUS

Form 2 có 70 giá trị hợp lệ trong khoảng 1 đến 5, đủ 10 câu cho mỗi mã. Với câu lẻ, lấy đáp án trừ 1. Với câu chẵn, lấy 5 trừ đáp án. Cộng 10 phần đóng góp rồi nhân 2,5. Ví dụ P01 có tổng đóng góp 33 và điểm 82,5. [Cách tính gốc của John Brooke](https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf).

| Chỉ số | Kết quả |
|---|---:|
| Số phiếu đủ điều kiện tính | 7 |
| Trung bình | 55,0/100 |
| Trung vị | 50,0/100 |
| Thấp nhất | 42,5/100 |
| Cao nhất | 82,5/100 |

P04 chọn 5 ở cả 10 câu, gồm cả câu thuận và nghịch. Mẫu trả lời này cần lưu ý khi diễn giải. Giữ P04 trong thống kê chính vì phiếu đủ và chưa có căn cứ loại. Nếu tạm bỏ P04 để kiểm tra độ nhạy, trung bình của 6 phiếu là 55,83/100. Điểm SUS phản ánh đánh giá chủ quan của mẫu và không biểu thị phần trăm hoàn thành nhiệm vụ. Kết quả tính được đối chiếu bằng [script chấm SUS](../.agents/skills/moderated-usability/scripts/score_responses.py).

## Phát hiện theo mức ảnh hưởng

| Mã | Mức độ | Bằng chứng và tác động | Phân loại và truy vết |
|---|---|---|---|
| UX-01 | Cao | P04, P05 và P06 có bản ghi dùng SAVE10 với tổng 40.000.000, 60.000.000 và 450.000.000 đồng. Cả ba vượt ngân sách. Ở kịch bản một Keychron Q1 giá 4.000.000 đồng, giảm 10 phần trăm phải còn 3.600.000 đồng. | Lỗi tính phần trăm đã tái hiện ở Task 1 qua GUI-062. Mã backend của study vẫn dùng hệ số `1 - discount_value` với giá trị 10, dẫn đến khoản giảm âm. Tổng 40.000.000 đồng của P04 khớp với triệu chứng trên giá Keychron. Giỏ thực tế của mỗi phiên không có trong dữ liệu đơn. [Issue nhóm #126](https://github.com/tkob-team/eshop-sut/issues/126), [ảnh tái hiện GUI-062](../evidence/screenshots/chrome/GUI-062.png). |
| UX-02 | Trung bình | P01 và P02 chưa chắc hàng đã vào giỏ. P02 tự báo bấm lại nhiều lần. P06 nêu bước thêm giỏ mất thời gian. | Vấn đề phản hồi lặp lại theo phiếu. Lỗi thiếu phản hồi ở thẻ sản phẩm có bằng chứng kỹ thuật riêng. Chưa đủ dữ liệu để gán vị trí hoặc số lần bấm cho cả nhóm phản hồi. [Issue nhóm #162](https://github.com/tkob-team/eshop-sut/issues/162), [ảnh tái hiện GUI-049](../evidence/screenshots/chrome/GUI-049.png). |
| UX-03 | Trung bình | P02 chưa chắc trạng thái vì ít dấu hiệu hiển thị. P03 bày tỏ thiếu tin cậy và tự báo lỗi mã nhưng không nêu mã hoặc thao tác. P06 không biết dựa vào dấu hiệu nào. P01 nêu thông tin Checkout và thông báo thành công là các dấu hiệu có ích. | Vấn đề về khả năng xác nhận kết quả và hiểu cách khôi phục. Chưa đủ bước để quy lỗi của P03 cho SAVE10 hoặc mở lỗi mới. [P02](sessions/P02.md), [P03](sessions/P03.md), [P06](sessions/P06.md). |
| UX-04 | Thấp | P01 cảm thấy nhập và chờ xử lý mã là bước lâu nhất. | Phản hồi đơn lẻ, chưa có đo độ trễ để kết luận lỗi hiệu năng. [P01](sessions/P01.md). |

UX-01 là ưu tiên cao nhất vì tổng sai có thể đi cùng bản ghi đơn. UX-02 và UX-03 giải thích vì sao việc tạo được đơn chưa đủ để kết luận người tham gia dễ theo dõi trạng thái. Lỗi đã có hồ sơ và ảnh kỹ thuật được nối lại theo issue nhóm. Ảnh kỹ thuật lấy từ Task 1, còn tác động trong Task 2 dựa trên hai form và dữ liệu study.

## Giới hạn của bằng chứng

- Mẫu nhỏ với một luồng mua hàng. So sánh các phản hồi theo mã để phát hiện vấn đề trong mẫu, không ngoại suy ra toàn bộ người dùng.
- Kịch bản cơ sở dùng VIP100. Dữ liệu lưu cho thấy ba phiên dùng SAVE10 nhưng không xác định được biến thể đề đã giao cho từng người. Không dùng các phiên này để suy ra tỷ lệ thành công của riêng kịch bản VIP100.
- P04 có bản ghi đơn trước lúc nộp Form 1. Form ghi lựa chọn đồng ý của P04, còn việc người điều phối đã xin đồng ý trước đó cần nguồn riêng. P07 có bản ghi đơn sau Form 2. Các chênh lệch này được giữ trong diễn giải.
- Hồ sơ kỹ thuật có smoke test bằng tài khoản PILOT. Chưa có bằng chứng riêng xác nhận một buổi pilot với người tham gia, việc điều chỉnh sau pilot, thời lượng, mức hỗ trợ và thao tác trực tiếp cho từng phiên. P03 và P07 từ chối ghi màn hình, giọng nói và khuôn mặt theo Form 1.
