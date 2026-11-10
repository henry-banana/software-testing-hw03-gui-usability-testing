# Bộ công cụ cho mỗi phiên

## Thứ tự

1. Đọc lời dẫn, ghi sự đồng ý và giao nhiệm vụ theo [kịch bản](plan.md).
2. Khi nhiệm vụ kết thúc, thu phiếu SUS ngay trước khi hỏi sâu. Phiếu dùng mã phiên, không cần tên hoặc email.
3. Hỏi mở dựa trên thao tác thật. Ghi câu trả lời cùng mã phiên và mốc quan sát.

## Nội dung để đưa vào form

Tên phiếu là **Trải nghiệm sau phiên EShop**. Câu đầu là mã phiên do người điều phối cấp. Dùng lựa chọn `PILOT`, `P01` đến `P07`. Dữ liệu PILOT dùng để rà công cụ, tách khỏi tập chính thức.

Lời dẫn cho người tham gia.

> Dựa vào trải nghiệm vừa rồi trên EShop, hãy chọn mức độ đồng ý cho từng câu. Mức 1 là hoàn toàn không đồng ý, mức 2 là không đồng ý, mức 3 là trung lập, mức 4 là đồng ý và mức 5 là hoàn toàn đồng ý.

Dùng một lưới trắc nghiệm gồm 10 hàng, cột 1 đến 5, bắt buộc trả lời từng hàng. Tắt xáo thứ tự và cho phép nhiều hàng chọn cùng một mức. Nếu làm từng câu, dùng thang tuyến tính 1 đến 5 theo cùng thứ tự.

| Mã | Nhận định |
|---|---|
| Q01 | Tôi nghĩ mình muốn dùng hệ thống này thường xuyên. |
| Q02 | Tôi thấy hệ thống phức tạp hơn mức cần thiết. |
| Q03 | Tôi thấy hệ thống dễ sử dụng. |
| Q04 | Tôi nghĩ mình cần người có chuyên môn kỹ thuật hỗ trợ mới dùng được hệ thống. |
| Q05 | Tôi thấy các chức năng trong hệ thống phối hợp tốt với nhau. |
| Q06 | Tôi thấy hệ thống có quá nhiều điểm thiếu nhất quán. |
| Q07 | Tôi nghĩ phần lớn mọi người sẽ học cách dùng hệ thống này rất nhanh. |
| Q08 | Tôi thấy thao tác trên hệ thống rất rườm rà. |
| Q09 | Tôi cảm thấy rất tự tin khi dùng hệ thống. |
| Q10 | Tôi phải học nhiều thứ trước khi có thể bắt đầu dùng hệ thống. |

Các câu là bản chuyển ngữ làm việc, giữ thứ tự và chiều thuận nghịch của SUS gốc. Kiểm tra cách hiểu trong pilot. [John Brooke, SUS](https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf).

## Câu hỏi mở sau SUS

| Chủ đề | Câu hỏi |
|---|---|
| Độ rõ ràng | Ở bước nào bạn phân vân nhất về việc cần làm tiếp? Bạn mong thấy thông tin gì lúc đó? |
| Khắc phục lỗi | Nếu có thao tác không như mong đợi, bạn nhận ra bằng cách nào và đã thử làm gì? |
| Tốc độ | Bước nào mất nhiều thời gian hoặc công sức nhất với bạn? Vì sao? |
| Mức độ tin cậy | Lúc nhìn tổng tiền và xác nhận đơn, điều gì khiến bạn yên tâm hoặc còn nghi ngờ? |

Nếu cho người tham gia điền các câu mở trong form, đặt chúng sau lưới SUS. Giữ nguyên phản hồi gốc. Khi phân tích, nhập mỗi đáp án thành một dòng trong [responses.csv](responses.csv) với mã phiên, thang SUS, mã câu và số điểm. Bộ dữ liệu thực tế có đủ phiếu P01 đến P07. Phân tích dùng phản hồi mở của Form 2 và tách chúng khỏi ghi nhận trực tiếp.

## Phiếu dùng trong lần thu thập

Form 2 gồm mã phiên, 10 câu SUS theo thứ tự gốc và 4 câu mở về độ rõ ràng, xử lý lỗi, tốc độ và tin cậy. Form 1 ghi lựa chọn đồng ý riêng cho màn hình, giọng nói và khuôn mặt. [Kết quả tính điểm và lưu ý diễn giải](analysis.md).
