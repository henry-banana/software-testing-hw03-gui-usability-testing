# Test summary C1

## Phạm vi

Checkout là màn hình chính. Tổng cộng kiểm 4 màn hình web và 1 thành phần navbar khách. Login chỉ dùng để thiết lập fixture. Task 2 không nằm trong số liệu C1.

## Theo nền tảng

| Mã | Browser thực tế | OS | Mục | Passed | Failed | Blocked |
|---|---|---|---:|---:|---:|---:|
| P1 | Google Chrome 157.0.8103.38 | Windows 10.0.26300 | 67 | 31 | 36 | 0 |
| P2 | Firefox 159.0 do Playwright cung cấp | Windows 10.0.26300 | 67 | 31 | 36 | 0 |
| P3 | Google Chrome Android 156.0.8078.80 | Android 16, POCO X7 Pro (2412DPC0AG) | 67 | 31 | 36 | 0 |
| X1 | WebKit 27.2 do Playwright cung cấp, khảo sát thêm | Windows 10.0.26300 | 67 | 31 | 36 | 0 |

P1, P2 và P3 cộng 201 lượt hợp lệ, 93 Passed và 108 Failed. X1 có 67 lượt khảo sát và được thống kê riêng. Cả bốn lượt ghi nhận cùng tập GUI-ID Passed và Failed. [Đối chiếu Task 3](../cross-platform/README.md).

## Theo IA

Các số trong hai bảng dưới áp dụng cho mỗi lượt P1, P2, P3 và X1.

| IA | Mục | Passed | Failed |
|---|---:|---:|---:|
| IA-01 | 15 | 8 | 7 |
| IA-02 | 12 | 5 | 7 |
| IA-03 | 12 | 5 | 7 |
| IA-04 | 28 | 13 | 15 |
| Tổng | 67 | 31 | 36 |

## Theo màn hình

| Màn hình hoặc vùng | Mục | Passed | Failed |
|---|---:|---:|---:|
| Trang chủ | 10 | 3 | 7 |
| Chi tiết sản phẩm | 14 | 5 | 9 |
| Giỏ hàng | 14 | 5 | 9 |
| Checkout | 24 | 15 | 9 |
| Navbar khách | 5 | 3 | 2 |

## Đối chiếu lỗi

36 điều kiện Failed được đối chiếu với 36 hồ sơ hoặc Issue. 19 Issue C1 được đăng vào repo nhóm tkob-team/eshop-sut theo mẫu [HW03-C1][FR-xx], với ảnh đã kiểm tra trên trang Issue. 17 điều kiện trùng dẫn về Issue đã có trên cùng repo. Những ảnh theo browser của cùng một lỗi được gắn cùng GUI-ID và không làm tăng số lỗi duy nhất.

[Excel](../checklist/GUI_Checklist.xlsx), [Kết quả theo browser](../evidence/README.md), [Bug index](../bugs/bug-reports.md), [Bằng chứng GitHub](../evidence/github-issues/README.md).


## Quy tắc tính kết quả

- 67 là số GUI-ID duy nhất của thiết kế. 201 là số cặp GUI-ID và nền tảng trong ba môi trường chính.
- 36 điều kiện lỗi được tính theo GUI-ID. 108 là tổng lượt Failed của ba môi trường, không cộng thành 108 lỗi riêng.
- Fixture timeout được giữ trong log điều tra. P3 dùng verdict sau khi chạy lại GUI-015 và có 0 Blocked ở bảng cuối.
- Workbook theo dõi 67 mục do sinh viên viết với AI hỗ trợ câu chữ. 53 mục mở rộng phạm vi so với gợi ý đầu, 14 mục triển khai các gợi ý đã có. [Lý do theo mã](../checklist/c1-checklist.md).
