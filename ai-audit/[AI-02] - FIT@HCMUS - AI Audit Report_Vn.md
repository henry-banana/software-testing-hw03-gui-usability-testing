**Khoa Công nghệ Thông tin (FIT) – Trường Đại học Khoa học Tự nhiên (HCMUS)**

**CS423 / CSC13003 – Kiểm chứng Phần mềm (AI-augmented · 2026)**

**CHÍNH SÁCH AI · BIỂU MẪU — 2026 v1.0**

# AI Audit Report — Mẫu 5 mục cho mỗi Artifact

*Phụ lục bắt buộc đính kèm cho mọi bài tập có dùng AI (HW#01–HW#06, Seminar).*

*Tài liệu được biên soạn lại từ Med Kharbach, PhD (2026) — Mẫu Chính sách Sử dụng AI cho Giáo dục Đại học. Giấy phép CC BY-NC-SA 4.0. Phiên bản này được FIT@HCMUS điều chỉnh cho môn CS423 / CSC15003 Kiểm chứng Phần mềm.*

## 1. Thông tin Sinh viên

| Mục                              | Giá trị              |
|----------------------------------|----------------------|
| Họ tên sinh viên (in hoa):       | TỐNG DƯƠNG THÁI HÒA |
| MSSV:                            | 23120262 |
| Lớp / Khoá:                      | Software Testing - CQ2023/3 |
| Mã bài tập (ví dụ HW#00, HW#02): | HW03-AI |
| Ngày làm bài:                    | 10/11/2026 |
| Công cụ AI đã dùng:              | OpenAI Codex |
| Công cụ AI đã dùng:              | [x] Có [ ] Không |

## 2. Hướng dẫn (đọc trước khi điền)

- Thêm 1 hàng cho mỗi artifact AI sinh (test case, script, checklist, OpenAPI spec, JMeter plan…).

- Dán nguyên văn prompt — KHÔNG paraphrase.

- Dán nguyên văn output AI (hoặc kèm screenshot có chú thích trong báo cáo).

- Gắn nhãn: VALID / INVALID / INCOMPLETE.

- Lý do phải dẫn chiếu slide, mục ISTQB, hoặc RFC kỹ thuật.

- Hiển thị bản sửa với phần thay đổi được tô sáng.

- Hàng mẫu in nghiêng — thay trước khi nộp.

## 3. Bảng Audit — 1 hàng / artifact

<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 21%" />
<col style="width: 10%" />
<col style="width: 23%" />
<col style="width: 22%" />
</colgroup>
<thead>
<tr class="header">
<th>(1) Prompt + Công cụ</th>
<th>(2) Output AI</th>
<th>(3) Verdict</th>
<th>(4) Lý do (ISTQB)</th>
<th>(5) Bản SV sửa</th>
</tr>
</thead>
<tbody>
<tr class="odd">
<td>Artifact #1. Gợi ý thiết kế C1<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---đọc-đề-và-chuẩn-bị-repo-hw03">Đọc đề và chuẩn bị repo HW03</a></td>
<td>Tách fixture và oracle theo màn hình. <a href="../checklist/c1-checklist.md">Thiết kế</a>.</td>
<td>INCOMPLETE</td>
<td>Đề HW03 mục 6 yêu cầu bốn IA. Gợi ý ban đầu gộp cùng tiêu chí trên nhiều màn hình.</td>
<td>Tách fixture và oracle theo màn hình.</td>
</tr>
<tr class="even">
<td>Artifact #2. Câu chữ và nguồn 67 mục<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---đính-chính-nguồn-các-mục-task-1">Đính chính nguồn các mục Task 1</a></td>
<td>Ghi nhận 67 mục do sinh viên viết, 53 mục mở rộng so với gợi ý, 14 mục triển khai gợi ý. <a href="../checklist/GUI_Checklist.xlsx">Workbook</a>.</td>
<td>INCOMPLETE</td>
<td>Mục 6 yêu cầu phân biệt đóng góp của sinh viên với gợi ý AI. Cột Origin cũ dễ hiểu nhầm tác giả.</td>
<td>Ghi nhận 67 mục do sinh viên viết, 53 mục mở rộng so với gợi ý, 14 mục triển khai gợi ý.</td>
</tr>
<tr class="odd">
<td>Artifact #3. Runner GUI C1<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---thực-thi-c1">Thực thi C1</a></td>
<td>Dùng vị trí trong form và chạy lại ca Checkout. <a href="../evidence/execution/chrome.md">Log Chrome</a>.</td>
<td>INCOMPLETE</td>
<td>Fixture đăng nhập phải chạy trước khi đánh giá FR-08. Locator cũ giả định input kiểu password.</td>
<td>Dùng vị trí trong form và chạy lại ca Checkout.</td>
</tr>
<tr class="even">
<td>Artifact #4. Thống kê Chrome và Firefox<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---thực-thi-c1">Thực thi C1</a></td>
<td>Giữ hai tập kết quả khớp. <a href="../evidence/execution/chrome.json">Log Chrome</a> và <a href="../evidence/execution/firefox.json">Firefox</a>.</td>
<td>VALID</td>
<td>Đối chiếu 67 GUI-ID duy nhất ở hai lượt, mỗi lượt 31 Passed và 36 Failed.</td>
<td>Giữ hai tập kết quả khớp.</td>
</tr>
<tr class="odd">
<td>Artifact #5. Thực thi Chrome Android<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---thực-thi-task-3-trên-chrome-android">Thực thi Task 3 trên Chrome Android</a></td>
<td>Giữ dữ liệu gốc và đối chiếu lần chạy lại Passed trên cùng thiết bị. <a href="../evidence/execution/android-chrome.json">Log Android</a>.</td>
<td>INCOMPLETE</td>
<td>Mục 6 Task 3 yêu cầu môi trường thật. Lượt đầu GUI-015 timeout ở fixture, chưa có actual kiểm tra focus.</td>
<td>Giữ dữ liệu gốc và đối chiếu lần chạy lại Passed trên cùng thiết bị.</td>
</tr>
<tr class="even">
<td>Artifact #6. Truy vết lỗi trên repo nhóm<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---đổi-nơi-theo-dõi-github-issues">Đổi nơi theo dõi GitHub Issues</a></td>
<td>Dùng Issue nhóm làm đầu mối. <a href="../evidence/github-issues/README.md">Bằng chứng Issue</a>.</td>
<td>VALID</td>
<td>Đối chiếu điều kiện tái hiện, yêu cầu, Issue và ảnh. Kết quả có 19 Issue mới và 17 điều kiện đã có.</td>
<td>Dùng Issue nhóm làm đầu mối.</td>
</tr>
<tr class="odd">
<td>Artifact #7. Tính điểm SUS<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---tổng-hợp-bằng-chứng-task-2">Tổng hợp bằng chứng Task 2</a></td>
<td>Giữ P04 trong tập chính, công bố độ nhạy. <a href="../usability/analysis.md">Điểm và phương pháp</a>.</td>
<td>VALID</td>
<td>Brooke quy định đảo chiều câu chẵn và nhân 2,5. Đối chiếu 70 giá trị, không điền suy đoán dữ liệu thiếu.</td>
<td>Giữ P04 trong tập chính, công bố độ nhạy.</td>
</tr>
<tr class="even">
<td>Artifact #8. Đối chiếu đơn P07<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---tổng-hợp-bằng-chứng-task-2">Tổng hợp bằng chứng Task 2</a></td>
<td>Đọc lại theo xác nhận sinh viên, lưu đơn #8 và tách thời điểm phản hồi SUS. <a href="../evidence/usability/study-orders.json">Dữ liệu</a>.</td>
<td>INCOMPLETE</td>
<td>Một ảnh chụp SQLite trước khi có đơn không đại diện kết quả cuối của phiên.</td>
<td>Đọc lại theo xác nhận sinh viên, lưu đơn #8 và tách thời điểm phản hồi SUS.</td>
</tr>
<tr class="odd">
<td>Artifact #9. Skill và script chấm<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---tổng-hợp-bằng-chứng-task-2">Tổng hợp bằng chứng Task 2</a></td>
<td>Giữ hai skill và script kiểm. <a href="../.agents/skills/moderated-usability/SKILL.md">Skill usability</a>.</td>
<td>VALID</td>
<td>Script kiểm số phiên, giá trị và số câu, rồi khớp với điểm tính lại từ CSV.</td>
<td>Giữ hai skill và script kiểm.</td>
</tr>
<tr class="even">
<td>Artifact #10. Báo cáo tổng hợp<br />OpenAI Codex, 10/11/2026, UTC+07:00<br /><a href="AI-LOG.md#2026-11-10---hoàn-thiện-hồ-sơ-hw03">Hoàn thiện hồ sơ HW03</a></td>
<td>Mở rộng phương pháp, kết quả, đối chiếu và giữ giới hạn của bằng chứng. <a href="../23120262_Report.md">Báo cáo</a>.</td>
<td>INCOMPLETE</td>
<td>Đề yêu cầu truy vết, giới hạn và công khai phần AI. Bản trước thiếu bảng đối chiếu và tự đánh giá.</td>
<td>Mở rộng phương pháp, kết quả, đối chiếu và giữ giới hạn của bằng chứng.</td>
</tr>
</tbody>
</table>

## 4. Tổng kết Độ chính xác AI

Tổng hợp verdict từ Mục 3 và điền vào bảng dưới.

| Chỉ số                             | Số lượng | Tỉ lệ |
|------------------------------------|----------|-------|
| Tổng artifact AI sinh đã audit | 10 | 100% |
| VALID (đúng, dùng nguyên) | 4 | 40% |
| INVALID (sai; loại bỏ) | 0 | 0% |
| INCOMPLETE (chấp nhận sau khi sửa) | 6 | 60% |

## 5. Kết luận — Khi nào nên / không nên dùng AI?

Viết 80–150 chữ mô tả pattern quan sát được. AI mạnh ở đâu? AI sai ở đâu? Khuyến nghị của bạn cho việc dùng AI trong loại công việc này?

AI hỗ trợ chuyển yêu cầu thành bảng truy vết, tạo runner và tổng hợp số liệu. Các lỗi thường gặp là gom nhiều tiêu chí vào một dòng, giả định cấu trúc DOM và kết luận từ ảnh chụp dữ liệu quá sớm. Các kết quả được dùng sau khi so expected với nguồn, chạy lại fixture lỗi và kiểm tra lại log cùng ảnh. Tôi dùng AI để mở rộng khả năng đối chiếu, còn phạm vi, dữ liệu phiên và kết luận dựa trên bằng chứng thực tế. Các phiên kỹ thuật và phiên có người tham gia được ghi riêng.

## 6. Mandatory Disclosure (dán nguyên văn)

> *"\[Test case / script / dataset / báo cáo\] này được sinh phiên bản đầu bởi \[tên công cụ AI\]; tôi đã rà soát và chỉnh sửa \[phần X\], bổ sung \[edge case Y, Z\]; \[phần W\] do tôi tự viết. AI Audit Report chi tiết đính kèm ở Phụ lục A. Tôi cam đoan không dùng AI để sinh bất kỳ artifact nào thuộc danh mục bị cấm."*

I use AI tools for the following tasks. OpenAI Codex hỗ trợ phân tích yêu cầu, biên tập các mục GUI do sinh viên viết, viết runner, đối chiếu kết quả, chấm SUS, biên soạn skill và trình bày báo cáo. Sinh viên viết checklist, tổ chức bảy phiên, cung cấp phản hồi và video, xác nhận phạm vi và kết quả đối chiếu. Ảnh thử nghiệm và bản ghi đơn đến từ thực thi thật. Hồ sơ AI-02 và nhật ký tương tác ghi rõ phần công cụ hỗ trợ.

## Chữ ký

| Họ tên sinh viên (in hoa): | TỐNG DƯƠNG THÁI HÒA |
|----------------------------|----------------------------------------|
| MSSV:                      | 23120262 |
| Lớp / Khoá:                | Software Testing - CQ2023/3 |
| Môn học:                   | CS423 / CSC13003 – Kiểm chứng Phần mềm |
| Giảng viên:                | Lam Quang Vu, Tran Duy Hoang, Tran Thi Bich Hanh, Truong Phuoc Loc và Ho Tuan Thanh |
| Ngày:                      | 10/11/2026 |
| Chữ ký:                    |                                        |

## AI Critique

Trong HW03, gợi ý đầu của AI gom các tiêu chí giao diện theo nhóm lớn. Một dòng về điều hướng bao trùm nhiều màn hình, nên người chạy khó biết phải kiểm breadcrumb ở đâu và khi nào. Tôi tách tiêu chí theo màn hình, trạng thái và điều kiện quan sát, rồi ghi lý do cho 53 mục mở rộng. Một lỗi khác xuất hiện trong runner. Locator mặc định tìm ô mật khẩu theo kiểu password, trong khi fixture trên baseline dùng trường text. Timeout đầu tiên phản ánh cách thiết lập phép thử. Kết quả chỉ được chốt sau khi sửa locator và chạy lại cùng tiêu chí. Ở Task 2, lần đọc SQLite đầu tiên chưa thấy đơn P07. Sau khi tôi báo đã có đơn, AI đọc lại và tìm được bản ghi có VIP100. Thời điểm đọc ảnh hưởng đến kết luận về dữ liệu đang thay đổi. Tôi cũng đối chiếu xem một đơn được lưu có đủ để kết luận hoàn thành nhiệm vụ hay không. SQLite chỉ cho thấy tổng tiền và trạng thái, còn sản phẩm, số lượng và phản ứng của người dùng cần nguồn khác. Qua các ví dụ này, nguyên tắc tôi dùng là xác định oracle, nguồn và phạm vi trước khi giao việc cho AI. Khi hai nguồn khác nhau, tôi giữ cả điều kiện và thời điểm đối chiếu để giải thích kết quả.

## Tham khảo

- Kharbach, M. (2026). AI Use Policy Templates for Higher Education. CC BY-NC-SA 4.0.

- ISTQB Foundation Level Syllabus (latest version).

- Hardman, P. (2025). A Post-AI Learning Taxonomy.

- Fuster Rabella, M. (2025). OECD Education Working Paper No. 338.

- Perkins, M., Roe, J., & Furze, L. (2025). AI Assessment Scale.

- Anthropic (2025). Building reliable AI test agents — engineering blog.

- DeepEval & Promptfoo documentation — testing frameworks for LLM systems.
