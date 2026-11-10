# Nhật ký sử dụng AI HW03

Nhật ký ghi công cụ, thời điểm, yêu cầu và kết quả có thể truy xuất theo từng hoạt động.

## 2026-11-10 - Đọc đề và chuẩn bị repo HW03

Công cụ: Codex. Thời gian ghi nhận trong phiên: 02:19 đến 02:25, UTC+07:00.

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Xem yêu cầu bài tập [hw03](hw03/) và lên list toàn bộ cần làm và setup cái [software-testing-hw03-gui-usability-testing](hw03/software-testing-hw03-gui-usability-testing/) . Có thể tham khảo từ bên hw02 cũ. liệt kê những cái cần làm đi
```

### Output

- Danh sách công việc trong tài liệu làm việc, [README](../README.md) và [báo cáo](../23120262_Report.md).
- Hướng dẫn môi trường trong tài liệu làm việc và [script khởi chạy backend](https://github.com/henry-banana/software-testing-hw03-gui-usability-testing/blob/7d7c453/scripts/start-backend.ps1).
- [Mẫu Excel](../checklist/GUI_Checklist.xlsx), mẫu ghi nhận usability trong tài liệu làm việc và [hướng dẫn lưu bằng chứng](../evidence/README.md).
- Kết quả smoke test HTTP của Codex: API trả 5 sản phẩm, web trả HTTP 200 và checksum SQLite gốc khớp.



## 2026-11-10 - Lập kế hoạch chi tiết

Công cụ: Codex. Cùng phiên làm việc ngày 2026-11-10, UTC+07:00, trước mốc bắt đầu thực thi 02:32.

### Prompt

> M hãy làm toàn bộ và viết thật chi tiết, có thể xem format chuẩn từ hw02 á, làm hết trừ task 2 vì t sẽ cần chuẩn bị cái này. Dùng playwright á. Những cái issues m post lên cần chuẩn issues quy chuẩn nha. Liệt kê toàn bộ step by step m sẽ làm để hoàn thành t mới giao xem chuẩn chưa.

### Output

Phản hồi kế hoạch gồm 16 bước, lần lượt chốt phạm vi và fixture, thiết kế và chạy checklist, chạy lại trên các nền tảng, kiểm trùng và đăng Issue, rồi bàn giao skills, demo, audit, PDF và Git log. Kế hoạch đề xuất Checkout và tạm chọn các màn hỗ trợ trước khi có phân nhóm. Bản kế hoạch gốc nằm trong phản hồi chat của phiên. Xem danh sách việc trong tài liệu làm việc.

## 2026-11-10 - Thực thi C1

Công cụ: Codex. Bắt đầu ghi nhận thực thi lúc 02:32, UTC+07:00. Thời điểm từng lượt nằm trong log thực thi.

### Prompt và dữ liệu điều phối

> Làm hết đi, phải chuẩn và viết thật chi tiết, lấy hw02 làm quy chuẩn. Còn màn hình thì xem cái chia như sau:

Tin nhắn kèm phân bổ C1 Mua hàng, C2 Tài khoản, C3 Admin, các flow U1 đến U4 và lưu ý kiểm trùng BUG-15 đến BUG-29 trên fork. Sinh viên cung cấp email để gắn trên ảnh nộp và xác nhận chưa có môi trường cho nền tảng thứ ba. Dữ liệu định danh trong ảnh được lưu trong bộ riêng.

### Output

- [Bản nháp và chỉ dẫn](https://github.com/henry-banana/software-testing-hw03-gui-usability-testing/blob/7d7c453/ai-audit/c1-first-draft.md), [checklist chi tiết](../checklist/c1-checklist.md), [Excel](../checklist/GUI_Checklist.xlsx).
- [Runner](https://github.com/henry-banana/software-testing-hw03-gui-usability-testing/blob/7d7c453/tests/playwright/run-c1.mjs), [kết quả theo nền tảng](../evidence/README.md), [test summary](../reports/c1-test-summary.md).
- [Danh mục bug](../bugs/bug-reports.md), [ảnh và link Issue](../evidence/github-issues/README.md).
- [Báo cáo chính](../23120262_Report.md), bản nháp AI Audit Report và AI Critique lưu ngoài repo, [Agent Skill GUI](../.agents/skills/gui-checklist/SKILL.md).

Codex hỗ trợ runner, thực thi và đối chiếu bằng chứng. Phân loại nguồn checklist hiện tại được đính chính ở mục cuối nhật ký.


## 2026-11-10 - Chuẩn hóa cấu trúc và tạo file điền HW03

Công cụ Codex. Thời gian đọc và chỉnh tài liệu khoảng 16:06 đến 16:10, UTC+07:00.

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) Xem yêu cầu bài tập [hw03](hw03/) và lên list toàn bộ cần làm và setup cái [software-testing-hw03-gui-usability-testing](hw03/software-testing-hw03-gui-usability-testing/) . Có thể tham khảo từ bên hw02 cũ. liệt kê những cái cần làm đi. Việc đầu tiên là setup chuẩn lại cấu trúc chuẩn, add những file trống sẵn để khi làm tasks chỉ việc điền thôi. Lấy cấu trúc từ hw2, và 3 link này [https://github.com/tranquocvy/eshop-sut-HW03/tree/main/hw03](https://github.com/tranquocvy/eshop-sut-HW03/tree/main/hw03) [https://github.com/vhthawng/software-testing-hw03](https://github.com/vhthawng/software-testing-hw03) [https://github.com/vinh-code/HW03-Software-Testing/tree/main](https://github.com/vinh-code/HW03-Software-Testing/tree/main)
```

### Output

- Tài liệu làm việc về cấu trúc và nguồn, checklist công việc, hướng dẫn chạy SUT và danh mục gói nộp.
- [Hồ sơ Task 2](../usability/README.md), [kết quả P3](../cross-platform/README.md), mẫu bug trong tài liệu làm việc và [phần giải thích các mục bổ sung](../checklist/c1-checklist.md).
- Dùng workbook hiện có ở thư mục gốc. Các lượt C1 trước đó được giữ làm bằng chứng của giai đoạn thực thi.

- Smoke test theo SETUP trả HTTP 200 cho web và API. API có 5 sản phẩm seed. SQLite gốc khớp từng byte.

## 2026-11-10 - Tách tài liệu làm việc khỏi repo bài nộp

Công cụ Codex. Thời gian bắt đầu rà repo khoảng 16:15, UTC+07:00.

### Prompt

```text
Dời những cái không có nộp ra ngoài, gồm: D:\Workspace\Study\courses-fit-hcmus\2026-2027\csc13003-testing\hw03\software-testing-hw03-gui-usability-testing\SETUP.md
D:\Workspace\Study\courses-fit-hcmus\2026-2027\csc13003-testing\hw03\software-testing-hw03-gui-usability-testing\STRUCTURE.md
D:\Workspace\Study\courses-fit-hcmus\2026-2027\csc13003-testing\hw03\software-testing-hw03-gui-usability-testing\SUBMISSION.md
D:\Workspace\Study\courses-fit-hcmus\2026-2027\csc13003-testing\hw03\software-testing-hw03-gui-usability-testing\TASKS.md

2 cái này nó là nằm trong 3 cái template kia, nữa sẽ điền giống hw2 vậy, chỉ điền chỗ cần điền thôi!
D:\Workspace\Study\courses-fit-hcmus\2026-2027\csc13003-testing\hw03\software-testing-hw03-gui-usability-testing\ai-audit\AI-Audit-Report.md
D:\Workspace\Study\courses-fit-hcmus\2026-2027\csc13003-testing\hw03\software-testing-hw03-gui-usability-testing\ai-audit\AI-Critique.md

Mấy file checklist có folder riêng không hay để đại bên ngoài
```

### Output

- Chuyển bốn tài liệu hướng dẫn và hai bản nháp AI sang vùng làm việc ngoài repo bài nộp.
- Gom [chỉ mục, thiết kế C1 và Excel](../checklist/GUI_Checklist.md) vào thư mục checklist.
- Giữ ba mẫu của môn và dành phần trống cho AI Critique trong AI-02 để sinh viên điền sau.

## 2026-11-10 - Đính chính nguồn các mục Task 1

Công cụ Codex. Ghi nhận lúc 16:29, UTC+07:00.

### Prompt

> Mấy cái đó t viết đó nhưng đã nhờ ai chỉnh câu từ nên nó bị nhầm lẫn vào. Xóa và update giúp

### Output

Theo xác nhận của sinh viên, sinh viên viết 67 mục trong checklist hiện tại và dùng AI hỗ trợ chỉnh câu chữ. Trong đó, 53 mục bổ sung độ phủ so với bản nháp AI và có lý do theo từng GUI-ID. 14 mục còn lại triển khai các gợi ý đã có trong bản nháp. Đính chính này áp dụng cho cột Origin của checklist hiện tại. Bản nháp và nhật ký thực thi vẫn ghi lại các bước AI đã tham gia, gồm runner Playwright, đối chiếu kết quả và hồ sơ lỗi. [Thiết kế C1](../checklist/c1-checklist.md), [Báo cáo Task 1](../23120262_Report.md#2-task-1---gui-checklist).

## 2026-11-10 - Thực thi Task 3 trên Chrome Android

Công cụ Codex, Playwright và ADB. Thời gian thực thi 17:11:41 đến 17:13:34 ngày 2026-11-10, UTC+07:00.

### Prompt

> kết nối dth rồi đó, làm p3 mau đi

### Output

- Sinh viên kết nối điện thoại POCO X7 Pro. Codex dùng ADB reverse cho web và API rồi chạy cùng 67 GUI-ID trên Chrome Android qua CDP.
- Lần thử đầu gặp lỗi kết nối khi Vite lắng nghe loopback IPv6. Đổi Vite sang loopback IPv4 cho ADB reverse. GUI-015 timeout ở fixture đăng nhập trong lượt toàn bộ, sau đó Passed khi chạy lại trên cùng thiết bị.
- [Log theo mục](../evidence/execution/android-chrome.md), [JSON](../evidence/execution/android-chrome.json), [ảnh Failed](../evidence/screenshots/android-chrome/), [Excel](../checklist/GUI_Checklist.xlsx) và [đối chiếu nền tảng](../cross-platform/README.md).
- Tập 36 GUI-ID Failed khớp P1 và P2. Sinh viên đối chiếu bằng chứng và xác nhận trước khi nộp.

## 2026-11-10 - Đổi nơi theo dõi GitHub Issues

Công cụ Codex và GitHub CLI. Thời gian ghi nhận trong metadata Issue, múi giờ đối chiếu UTC+07:00.

### Prompt

> Ê đổi chỗ rise issues, t quên là làm nhóm thì cần đặt issues vào [https://github.com/tkob-team/eshop-sut](https://github.com/tkob-team/eshop-sut), format là [HWxx-Cxx][FR-xx], có thể xem mấy bạn khác làm sao.

### Output

Đã đối chiếu các Issue nhóm, tạo 19 bản ghi C1 theo tiền tố [HW03-C1][FR-xx], xác minh ảnh hiển thị và đóng bản gốc kèm đường dẫn. 17 điều kiện đã có Issue trên repo nhóm tiếp tục tham chiếu bản hiện có. [Danh mục](../bugs/bug-reports.md), [bằng chứng](../evidence/github-issues/README.md).

## 2026-11-10 - Tổng hợp bằng chứng Task 2

Công cụ Codex, Python và SQLite. Phân tích ngày 2026-11-10, UTC+07:00.

### Prompt

```text
[@mattpocock-skills](plugin://mattpocock-skills@mattpocock) context cũ của [@Setup cấu trúc bài tập HW03 (3)](thread://01a1c5c3-d0b3-7032-995b-f4c1592e855f?hostId=local) , làm task 2 đầy đủ với [https://youtu.be/FxEnlF9xup0](https://youtu.be/FxEnlF9xup0) và các [HW03 - Form 1\_ Phiếu đồng ý tham gia đánh giá khả năng sử dụng (Câu trả lời).xlsx](<hw03/software-testing-hw03-gui-usability-testing/evidence/HW03 - Form 1_ Phiếu đồng ý tham gia đánh giá khả năng sử dụng (Câu trả lời).xlsx>) [HW03 - Form 2\_ Bảng hỏi sau khi sử dụng hệ thống (SUS) (Câu trả lời).xlsx](<hw03/software-testing-hw03-gui-usability-testing/evidence/HW03 - Form 2_ Bảng hỏi sau khi sử dụng hệ thống (SUS) (Câu trả lời).xlsx>)&#x20;
Và những gì đã kiểm chứng.
```

Sinh viên xác nhận P07 đã có đơn và yêu cầu bỏ mốc thời gian của video.

### Output

- Đối chiếu hai form theo mã, kiểm tra 70 câu trả lời, chấm SUS và rà dấu hiệu chọn cùng một mức ở P04.
- Kiểm tra SQLite ở chế độ chỉ đọc. Lượt kiểm lại sau xác nhận của sinh viên ghi nhận đơn P07. Phân biệt bản ghi đơn, phản hồi tự báo và kết quả cần quan sát.
- [Hồ sơ Task 2](../usability/README.md), [phân tích](../usability/analysis.md), [dữ liệu đã bỏ định danh trực tiếp](../evidence/usability/study-orders.json) và [báo cáo chính](../23120262_Report.md).

Sinh viên cung cấp video và hai form, còn Codex tổng hợp và đối chiếu kết quả. Phần xác nhận và chỉnh sửa của sinh viên sẽ được điền theo mẫu AI.


## 2026-11-10 - Hoàn thiện hồ sơ HW03

Công cụ OpenAI Codex. Ghi nhận khoảng 23:04, UTC+07:00.

### Prompt

> Ủa hoàn thành 100/100 đi chứ, giờ chờ t up video demo cái dùng skills nữa thôi, cái này cứ được flag ở đó t add vào sau mà? Dò lại toàn bộ và xóa đi những cái chỗ như cần review hay mấy cái draft không được nộp bài. Phần ai-audit này thì điền fill vào giống hw2 thôi, không thay đổi những gì cố định. Viết report chi tiết lại giống hw2 vậy, và cả những doc khác nữa, cái nào chi tiết thì cần phải viết thật kỹ.

Sinh viên xác nhận bảy người đã dùng bảy tài khoản và cung cấp video ghi màn hình để người chấm đối chiếu.

### Output

- [Báo cáo chính](../23120262_Report.md) và [điểm tự đánh giá](../README.md#tự-đánh-giá) được trình bày theo yêu cầu, kết quả, đối chiếu và phạm vi diễn giải.
- [Hồ sơ Task 2](../usability/README.md) dẫn video, 70 phản hồi và dữ liệu SQLite. Smoke test kỹ thuật được tách khỏi bảy phiên chính thức.
- Ba mẫu AI được điền theo cấu trúc môn. Codex hỗ trợ viết và biên tập phần AI Critique. [Phần AI trong báo cáo](../23120262_Report.md#phụ-lục-ai).
- [Video Task 4](../Video_Links.md) có một vị trí bổ sung URL. Mẫu công việc được tách ra khỏi hồ sơ nộp.


## 2026-11-10 - Rà bản Markdown trước PDF

Công cụ OpenAI Codex, Python và GitHub CLI. Ghi nhận khoảng 23:13, UTC+07:00.

### Prompt

> Làm hết toàn bộ đi, tới đoạn pdf thì t duyệt.

### Output

- Đối chiếu workbook với log, Notes, ảnh và Issue của 67 mục trên bốn lượt, gồm ba môi trường chính và lượt WebKit khảo sát. GitHub trả 36 Issue đều có ảnh trong nội dung.
- Đối chiếu 70 giá trị SUS từ Form 2 với CSV, chạy lại script chấm, và đọc các lựa chọn ghi trong Form 1 theo mã.
- [Báo cáo chính](../23120262_Report.md) giải thích cách xác nhận Failed, nguồn dữ liệu theo từng phiên và cách xếp mức ảnh hưởng. [AI-02](<[AI-02] - FIT@HCMUS - AI Audit Report_Vn.md>) phân biệt đầu ra ban đầu với phần chỉnh sửa.

## 2026-11-10 - Xác nhận chữ ký và xuất PDF

Công cụ OpenAI Codex và PyMuPDF. Ghi nhận khoảng 23:22, UTC+07:00.

### Prompt

> Cái chữ ký ở mấy file kia thì lấy lại như bên hw02 vậy đi, xong rồi thì xuất pdf lại toàn bộ, cập nhật git log và chờ t update video demo rồi mới zip

### Output

- Dùng lại đúng ảnh chữ ký đã có trong ba biểu mẫu HW02 theo yêu cầu của sinh viên.
- Xuất [báo cáo chính](../23120262_Report.pdf) và bản PDF của AI-02, AI-03, AI-05. Đối chiếu chữ ký trong từng ô, số trang và link Task 2.

## 2026-11-10 - Gắn video demo và hoàn thiện gói nộp

Công cụ OpenAI Codex, Git và Python. Ghi nhận khoảng 23:38, UTC+07:00.

### Prompt

> Add link này vào và hoàn thiện bài nộp [https://youtu.be/\_hZwG7ia6PY](https://youtu.be/_hZwG7ia6PY)

### Output

- Gắn [video demo Agent Skills](https://youtu.be/_hZwG7ia6PY) trong README và [Video Links](../Video_Links.md).
- Cập nhật Git log, kiểm danh mục file và đóng gói hồ sơ Moodle theo điểm tự chấm đã ghi.
- Giảm dung lượng bốn PDF bằng cách chỉ nhúng ký tự được dùng. Đối chiếu lại nội dung, liên kết và ảnh render của đủ 15 trang.
