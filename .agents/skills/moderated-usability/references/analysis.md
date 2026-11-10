# Phân tích và thang đo

## Chấm phiếu

Hợp đồng CSV dùng đúng bốn cột `session_id,scale,item_id,response`. Dùng một thang cho cả tập. Mã item là số thứ tự trên phiếu chuẩn, nhận cả `1` và `Q01`. Mỗi cặp mã phiên và câu hỏi có một câu trả lời nguyên. Lưu bản gốc riêng trước khi chuẩn hóa sang định dạng này.

- **SUS** có 10 mục, từ 1 đến 5 theo mức đồng ý. Với mục lẻ lấy đáp án trừ 1. Với mục chẵn lấy 5 trừ đáp án. Nhân tổng đóng góp với 2,5 để ra điểm từ 0 đến 100. Báo điểm từng phiên, trung bình nhóm và số phiếu hợp lệ. Diễn giải theo thang SUS. [Bài gốc của John Brooke](https://hci-studies.org/methods-and-measures/downloads/SUS_Brooke1996.pdf).
- **UEQ-S** dùng 8 mục từ 1 đến 7, chuẩn hóa để 1 là đầu tiêu cực và 7 là đầu tích cực. Nếu phiếu đảo cực hoặc xáo thứ tự, giữ dữ liệu gốc và ghi bảng ánh xạ về thứ tự và hướng chuẩn trước khi chấm. Script trừ 4, rồi lấy trung bình mục 1 đến 4 cho pragmatic, mục 5 đến 8 cho hedonic. Báo riêng hai chiều. [Bài gốc UEQ-S](https://d-nb.info/1353313050/34), [công cụ chính thức UEQ](https://www.ueq-online.org/).

```powershell
python .agents/skills/moderated-usability/scripts/score_responses.py usability/responses.csv --expected-sessions 7
```

Script từ chối tập trống, thiếu mục, câu trùng, điểm ngoài khoảng, trộn thang và sai số lượng đã yêu cầu. Chạy sau khi đối chiếu đúng bảy mã phiên thật, không gộp pilot. Với dữ liệu chưa đủ, nêu số phiên có phiếu và phần thiếu. Nếu tính tạm từ các phiếu đầy đủ hiện có, ghi rõ mẫu số và trạng thái tạm. Thang tự thiết kế dùng cách chấm đã công bố trước khi thu.

## Tổng hợp quan sát

| Mã | Trạng thái nhiệm vụ | Điểm vướng và bằng chứng | Số phiên ảnh hưởng | Mức | Phân loại |
|---|---|---|---|---|---|
| UX-01 | Độc lập, có trợ giúp hoặc chưa hoàn thành | Mã phiên, mốc quan sát, trạng thái UI | Số phiên duy nhất trên số phiên có cơ hội gặp | Blocker, Major hoặc Minor | Lỗi tái hiện, vấn đề lặp lại hoặc ghi nhận đơn lẻ |

Mỗi phát hiện bắt đầu bằng quan sát. Tách câu nói của người tham gia khỏi suy luận của nhóm. Gộp theo điểm vướng và điều kiện xảy ra. Ưu tiên Blocker khi không thể đạt mục tiêu, Major khi phải dùng đường vòng hoặc cần trợ giúp đáng kể, Minor khi vẫn hoàn thành nhưng có ma sát. Giữ mẫu số thực, các trường hợp ngược và giới hạn của mẫu nhỏ. Tái hiện bằng thao tác và bằng chứng UI trước khi chuyển sang bug.
