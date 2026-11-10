# Kết quả C1 trên Chrome Android

| Trường | Giá trị |
|---|---|
| Browser | Google Chrome Android 156.0.8078.80 |
| Thiết bị | Android 16, POCO X7 Pro (2412DPC0AG), điện thoại thật |
| SUT | 85af3ba875c88283615e22cb108f13e2fccaf0e9 |
| URL | http://localhost:5173 |
| Viewport CSS | 375 x 738 |
| Điều khiển | Codex dùng Playwright 1.65.0 qua CDP, kết nối USB |
| Web và API | ADB reverse cổng 5173 và 3000 |
| Thời gian ICT | 17:11:41 đến 17:13:34 ngày 2026-11-10, UTC+07:00 |
| Passed | 31 |
| Failed | 36 |
| Blocked sau chạy lại | 0 |

GUI-015 timeout khi bấm Sign In trong fixture của lượt đầu. Ca được chạy lại trên cùng điện thoại và Passed. Hai lần thử được lưu trong [JSON](android-chrome.json).

| Mã | Kết quả | Actual | Notes | Ảnh Failed | Bug hoặc Issue |
|---|---|---|---|---|---|
| GUI-001 | Failed | ["Danh sách sản phẩm", "Hiển thị 5 sản phẩm"] | Trang chủ có hai tiêu đề h1 khi catalog đã tải | [Ảnh](../screenshots/android-chrome/GUI-001.png) | IA01-001 / [#228](https://github.com/tkob-team/eshop-sut/issues/228) |
| GUI-002 | Passed | ["iPhone 15 Pro Max"] |  |  |  |
| GUI-003 | Failed | [] | Giỏ hàng có sản phẩm nhưng thiếu tiêu đề h1 | [Ảnh](../screenshots/android-chrome/GUI-003.png) | IA01-002 / [#229](https://github.com/tkob-team/eshop-sut/issues/229) |
| GUI-004 | Failed | [] | Checkout có sản phẩm nhưng thiếu tiêu đề h1 | [Ảnh](../screenshots/android-chrome/GUI-004.png) | IA01-003 / [#230](https://github.com/tkob-team/eshop-sut/issues/230) |
| GUI-005 | Failed | ["30,000,000 VND", "28,000,000 VND", "45,000,000 VND", "6,000,000 VND", "4,000,000 VND"] | Các thẻ hiển thị VND thay cho ký hiệu đồng. | [Ảnh](../screenshots/android-chrome/GUI-005.png) | Fork #170 |
| GUI-006 | Passed | 30,000,000 ₫ |  |  |  |
| GUI-007 | Passed | ["30,000,000 ₫", "30,000,000 ₫"] |  |  |  |
| GUI-008 | Passed | Tổng thanh toán: 30,000,000 ₫ |  |  |  |
| GUI-009 | Passed | rgb(37, 99, 235) |  |  |  |
| GUI-010 | Failed | rgb(22, 163, 74) | Chi tiết sản phẩm dùng màu xanh lá cho nút Thêm vào giỏ hàng | [Ảnh](../screenshots/android-chrome/GUI-010.png) | IA01-004 / [#231](https://github.com/tkob-team/eshop-sut/issues/231) |
| GUI-011 | Passed | ["rgba(0, 0, 0, 0)", "rgb(239, 68, 68)"] |  |  |  |
| GUI-012 | Failed | rgb(22, 163, 74) | Checkout dùng màu xanh lá cho nút Xác Nhận Thanh Toán | [Ảnh](../screenshots/android-chrome/GUI-012.png) | IA01-005 / [#232](https://github.com/tkob-team/eshop-sut/issues/232) |
| GUI-013 | Failed | rgb(249, 115, 22) | Checkout dùng màu cam cho nút Áp dụng khi ô mã có dữ liệu | [Ảnh](../screenshots/android-chrome/GUI-013.png) | IA01-006 / [#233](https://github.com/tkob-team/eshop-sut/issues/233) |
| GUI-014 | Passed | Tìm |  |  |  |
| GUI-015 | Passed | ["Áp dụng", "Xác Nhận Thanh Toán"] |  |  |  |
| GUI-016 | Passed | {"type": "number", "value": "1"} |  |  |  |
| GUI-017 | Failed | {"value": "0", "feedback": "Đã thêm", "rows": ["iPhone 15 Pro Max30,000,000 ₫00 ₫Xóa"]} | Chi tiết sản phẩm thêm dòng có số lượng 0 vào giỏ | [Ảnh](../screenshots/android-chrome/GUI-017.png) | IA02-001 / [#234](https://github.com/tkob-team/eshop-sut/issues/234) |
| GUI-018 | Failed | {"value": "-1", "feedback": "Đã thêm", "rows": ["iPhone 15 Pro Max30,000,000 ₫-1-30,000,000 ₫Xóa"]} | Chi tiết sản phẩm thêm số lượng âm làm tổng giỏ âm | [Ảnh](../screenshots/android-chrome/GUI-018.png) | IA02-002 / [#235](https://github.com/tkob-team/eshop-sut/issues/235) |
| GUI-019 | Failed | {"value": "1.5", "feedback": "Đã thêm", "rows": ["iPhone 15 Pro Max30,000,000 ₫130,000,000 ₫Xóa"]} | Chi tiết sản phẩm nhận số lượng 1.5 rồi tự đổi thành 1 trong giỏ | [Ảnh](../screenshots/android-chrome/GUI-019.png) | IA02-003 / [#236](https://github.com/tkob-team/eshop-sut/issues/236) |
| GUI-020 | Failed | {"value": "", "feedback": "Đã thêm", "rows": ["iPhone 15 Pro Max30,000,000 ₫NaNNaN ₫Xóa"]} | Chi tiết sản phẩm thêm số lượng rỗng và giỏ hiển thị NaN | [Ảnh](../screenshots/android-chrome/GUI-020.png) | IA02-004 / [#237](https://github.com/tkob-team/eshop-sut/issues/237) |
| GUI-021 | Failed | {"editable": true, "before": "30000000", "after": "1"} | Ô tổng cho nhập 1 thay cho tổng mặc định 30.000.000 đồng. | [Ảnh](../screenshots/android-chrome/GUI-021.png) | Fork #13 |
| GUI-022 | Failed | {"text": ["Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa"], "errorY": 499.69232177734375, "buttonY": 427.69232177734375} | Checkout đặt lỗi mã không tồn tại bên dưới nút Áp dụng | [Ảnh](../screenshots/android-chrome/GUI-022.png) | IA02-005 / [#238](https://github.com/tkob-team/eshop-sut/issues/238) |
| GUI-023 | Passed | {"disabled": true} |  |  |  |
| GUI-024 | Passed | {"disabled": true} |  |  |  |
| GUI-025 | Passed | {"enabled": true} |  |  |  |
| GUI-026 | Failed | - spinbutton: "1" | Ô số lượng ở Chi tiết sản phẩm thiếu tên truy cập | [Ảnh](../screenshots/android-chrome/GUI-026.png) | IA02-006 / [#239](https://github.com/tkob-team/eshop-sut/issues/239) |
| GUI-027 | Passed | - textbox "Nhập mã giảm giá..." |  |  |  |
| GUI-028 | Passed | http://localhost:5173/cart |  |  |  |
| GUI-029 | Passed | /login |  |  |  |
| GUI-030 | Passed | /register |  |  |  |
| GUI-031 | Failed | {"current": null, "classes": "hover:underline"} | Link Giỏ hàng không có trạng thái đang chọn. | [Ảnh](../screenshots/android-chrome/GUI-031.png) | Fork #169 |
| GUI-032 | Failed | Giỏ hàng | Link Giỏ hàng thiếu badge khi có một sản phẩm. | [Ảnh](../screenshots/android-chrome/GUI-032.png) | Fork #166 |
| GUI-033 | Failed | {"navigation": []} | Chi tiết sản phẩm không có breadcrumb khi mở sản phẩm seed | [Ảnh](../screenshots/android-chrome/GUI-033.png) | IA03-001 / [#240](https://github.com/tkob-team/eshop-sut/issues/240) |
| GUI-034 | Failed | {"navigation": []} | Giỏ hàng thiếu đường dẫn breadcrumb. | [Ảnh](../screenshots/android-chrome/GUI-034.png) | Fork #168 |
| GUI-035 | Failed | {"navigation": []} | Checkout không có breadcrumb khi giỏ đã có sản phẩm | [Ảnh](../screenshots/android-chrome/GUI-035.png) | IA03-002 / [#241](https://github.com/tkob-team/eshop-sut/issues/241) |
| GUI-036 | Passed | http://localhost:5173/ |  |  |  |
| GUI-037 | Failed | {"label": " Mua tiếp", "href": "/"} | Link về Trang chủ ghi Mua tiếp thay cho Tiếp tục mua sắm. | [Ảnh](../screenshots/android-chrome/GUI-037.png) | Fork #174 |
| GUI-038 | Passed | {"url": "http://localhost:5173/login", "message": "Bạn cần đăng nhập để thanh toán!"} |  |  |  |
| GUI-039 | Failed | {"url": "http://localhost:5173/checkout", "payVisible": true} | Khách truy cập trực tiếp Checkout và thấy nút xác nhận | [Ảnh](../screenshots/android-chrome/GUI-039.png) | IA03-003 / [#242](https://github.com/tkob-team/eshop-sut/issues/242) |
| GUI-040 | Failed | [{"product": "iPhone 15 Pro Max", "alt": ""}, {"product": "Samsung Galaxy S24 Ultra", "alt": ""}, {"product": "MacBook Pro M3", "alt": ""}, {"product": "Tai nghe AirPods Pro 2", "alt": ""}, {"product": "Bàn phím cơ Keychron Q1", "alt": ""}] | Cả năm ảnh sản phẩm có alt rỗng. | [Ảnh](../screenshots/android-chrome/GUI-040.png) | Fork #171 |
| GUI-041 | Passed | iPhone 15 Pro Max |  |  |  |
| GUI-042 | Failed | Danh sách sản phẩm Tìm Kết quả tìm kiếm cho: HW03NOITEM2026 | Trang chủ không báo không có kết quả khi tìm chuỗi không khớp | [Ảnh](../screenshots/android-chrome/GUI-042.png) | IA04-001 / [#243](https://github.com/tkob-team/eshop-sut/issues/243) |
| GUI-043 | Failed | Danh sách sản phẩm Tìm | Trang chủ thiếu trạng thái tải khi request catalog đang chờ | [Ảnh](../screenshots/android-chrome/GUI-043.png) | IA04-002 / [#244](https://github.com/tkob-team/eshop-sut/issues/244) |
| GUI-044 | Passed | ["iPhone 15 Pro Max"] |  |  |  |
| GUI-045 | Failed | {"rendered": ["HW03"], "body": "Danh sách sản phẩm\nTìm\nKết quả tìm kiếm cho: HW03"} | Trang chủ render thẻ HTML trong vùng hiển thị từ khóa tìm kiếm | [Ảnh](../screenshots/android-chrome/GUI-045.png) | IA04-003 / [#245](https://github.com/tkob-team/eshop-sut/issues/245) |
| GUI-046 | Passed | {"title": "iPhone 15 Pro Max", "img": "https://placehold.co/300x300/png?text=iPhone+15", "body": "iPhone 15 Pro Max\n\n30,000,000 ₫\n\nĐiện thoại cao cấp của Apple\n\nSố lượng:\nThêm vào giỏ hàng"} |  |  |  |
| GUI-047 | Failed | [] | Chi tiết iPhone 15 Pro Max không hiển thị danh mục sản phẩm | [Ảnh](../screenshots/android-chrome/GUI-047.png) | IA04-004 / [#246](https://github.com/tkob-team/eshop-sut/issues/246) |
| GUI-048 | Failed | {"feedback": "Thêm vào giỏ hàng", "rows": []} | Một lần bấm không đổi phản hồi và giỏ vẫn trống. | [Ảnh](../screenshots/android-chrome/GUI-048.png) | Fork #161 |
| GUI-049 | Failed | {"before": "Giỏ hàng\nĐăng nhập\nĐăng ký", "after": "Giỏ hàng\nĐăng nhập\nĐăng ký", "notices": []} | Navbar và thông báo không đổi sau khi thêm từ Trang chủ. | [Ảnh](../screenshots/android-chrome/GUI-049.png) | Fork #162 |
| GUI-050 | Failed | ["Sản phẩm", "Giá", "Số lượng", "Thành tiền", "Thao tác"] | Cột đơn giá ghi Giá thay cho Đơn giá. | [Ảnh](../screenshots/android-chrome/GUI-050.png) | Fork #172 |
| GUI-051 | Failed | ["Xóa"] | Dòng sản phẩm chỉ có nút Xóa, thiếu nút tăng và giảm. | [Ảnh](../screenshots/android-chrome/GUI-051.png) | Fork #164 |
| GUI-052 | Failed | {"rows": ["iPhone 15 Pro Max30,000,000 ₫130,000,000 ₫Xóa", "iPhone 15 Pro Max30,000,000 ₫130,000,000 ₫Xóa"], "quantities": ["1", "1"]} | Thêm cùng sản phẩm tạo hai dòng số lượng 1. | [Ảnh](../screenshots/android-chrome/GUI-052.png) | Fork #163 |
| GUI-053 | Failed | Giỏ Hàng Sản phẩm	Giá	Số lượng	Thành tiền	Thao tác iPhone 15 Pro Max	30,000,000 ₫	1	30,000,000 ₫	Xóa Tổng tạm tính: 30,000,000 ₫  Mua tiếp Tiến hành thanh toán | Dòng tổng ghi Tổng tạm tính thay cho Tổng cộng. | [Ảnh](../screenshots/android-chrome/GUI-053.png) | Fork #175 |
| GUI-054 | Failed | {"custom": 0, "rows": 0} | Bấm Xóa làm mất dòng ngay, không hiện dialog. | [Ảnh](../screenshots/android-chrome/GUI-054.png) | Fork #165 |
| GUI-055 | Passed | ["Giỏ hàng của bạn đang trống"] |  |  |  |
| GUI-056 | Failed | {"matches": 0} | Giỏ trống có thông báo chữ nhưng thiếu minh họa. | [Ảnh](../screenshots/android-chrome/GUI-056.png) | Fork #167 |
| GUI-057 | Passed | ["iPhone 15 Pro Max x 1 - 30,000,000 ₫"] |  |  |  |
| GUI-058 | Passed | Tổng thanh toán: 30,000,000 ₫ |  |  |  |
| GUI-059 | Passed | Xác Nhận Đơn Hàng Sản phẩm: iPhone 15 Pro Max x 1 - 30,000,000 ₫ Tổng tiền thanh toán (VND): Mã Giảm Giá Áp dụng  Mã giảm giá không tồn tại hoặc đã bị vô hiệu hóa  Tổng thanh toán: 30,000,000 ₫ Xác Nhận Thanh Toán |  |  |  |
| GUI-060 | Passed | Xác Nhận Đơn Hàng Sản phẩm: iPhone 15 Pro Max x 1 - 30,000,000 ₫ Tổng tiền thanh toán (VND): Mã Giảm Giá Áp dụng  Mã giảm giá đã hết hạn  Tổng thanh toán: 30,000,000 ₫ Xác Nhận Thanh Toán |  |  |  |
| GUI-061 | Passed | Xác Nhận Đơn Hàng Sản phẩm: iPhone 15 Pro Max x 1 - 30,000,000 ₫ Tổng tiền thanh toán (VND): Mã Giảm Giá Áp dụng   Áp dụng thành công! Giảm 50,000 ₫  Tiết kiệm: 50,000 ₫  Thành tiền: 29,950,000 ₫  Tổng thanh toán: 29,950,000 ₫ Xác Nhận Thanh Toán |  |  |  |
| GUI-062 | Failed | Xác Nhận Đơn Hàng Sản phẩm: iPhone 15 Pro Max x 1 - 30,000,000 ₫ Tổng tiền thanh toán (VND): Mã Giảm Giá Áp dụng   Áp dụng thành công! Giảm 10%  Tiết kiệm: -270,000,000 ₫  Thành tiền: 300,000,000 ₫  Tổng thanh toán: 300,000,000 ₫ Xác Nhận Thanh Toán | SAVE10 báo khoản giảm âm và tổng 300.000.000 đồng. | [Ảnh](../screenshots/android-chrome/GUI-062.png) | Fork #126 |
| GUI-063 | Passed | Xác Nhận Đơn Hàng Sản phẩm: iPhone 15 Pro Max x 1 - 30,000,000 ₫ Tổng tiền thanh toán (VND): Mã Giảm Giá Áp dụng Tổng thanh toán: 30,000,000 ₫ Xác Nhận Thanh Toán |  |  |  |
| GUI-064 | Passed | {"visible": true, "button": ["Đang xử lý..."]} |  |  |  |
| GUI-065 | Passed | {"status": 200, "message": ["Thanh toán thành công!"]} |  |  |  |
| GUI-066 | Failed | {"status": 200, "rows": 1, "body": "Giỏ Hàng\nSản phẩm\tGiá\tSố lượng\tThành tiền\tThao tác\niPhone 15 Pro Max\t30,000,000 ₫\t1\t30,000,000 ₫\tXóa\nTổng tạm tính: 30,000,000 ₫\n Mua tiếp\nTiến hành thanh toán"} | Sau HTTP 200, Giỏ hàng vẫn có một dòng. | [Ảnh](../screenshots/android-chrome/GUI-066.png) | Fork #12 |
| GUI-067 | Passed | {"status": 200, "url": "http://localhost:5173/"} |  |  |  |
