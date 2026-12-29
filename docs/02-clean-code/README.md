# M06 · Clean Code & Code Quality

[Quay lại các mốc học tập](../../MILESTONES.md)

## Bài toán

Tính tổng tiền cho đơn hàng. Loại khách 1 được giảm 10%, loại 2 giảm 20%, loại khác giữ nguyên giá. Đơn giá và số lượng là số nguyên, mã loại khách là số nguyên. Hàm cũ trả 0 khi đơn giá hoặc số lượng không dương.

**Clean Code** giúp người đọc hiểu ý định của mã. **Code Quality** còn bao gồm tính đúng đắn, khả năng kiểm thử và bảo trì. Trong bài này, mục tiêu refactoring là giữ hành vi cho miền đầu vào trên và làm rõ quy tắc giảm giá.

## So sánh [trước](before.py) và [sau](after.py)

| Dấu hiệu | Thay đổi | Lý do |
| --- | --- | --- |
| a, b, c khó hiểu | unit_price, quantity, customer_type | Người đọc thấy vai trò của từng tham số. |
| Điều kiện lồng nhau | Trả về sớm khi dữ liệu không dương | Tách trường hợp đặc biệt khỏi phép tính chính. |
| Lặp công thức giảm giá | Tập trung tỷ lệ trong DISCOUNT_RATES | Chỉ cần cập nhật một bảng khi thêm loại khách. |
| Tên hàm cũ thiếu ý nghĩa | Thêm calculate_total và giữ hàm f gọi sang hàm mới | Mã cũ vẫn gọi được bằng tên tham số a, b, c. |

DRY giúp tránh lặp công thức. KISS và YAGNI giúp giữ bài toán ở mức một hàm và một bảng tra khi chưa cần hệ thống quản lý khuyến mãi.

## Kiểm thử

Từ thư mục gốc chạy lệnh sau với Python 3.12.

```powershell
python -m unittest discover -s docs/02-clean-code -p "test_refactoring.py" -v
```

[7 ca kiểm thử](test_refactoring.py) dùng chung kết quả kỳ vọng cho cả hai phiên bản. Ví dụ, đơn giá 100 và số lượng 2 cho tổng lần lượt 180, 160 và 200 với nhóm 1, 2 và 99. Bốn ca còn lại kiểm tra đơn giá hoặc số lượng bằng 0 và âm.

**Giới hạn** — Test xác nhận các ví dụ đã chọn. Việc trả 0 cho số lượng âm có thể che lỗi nhập liệu. Chuyển sang báo lỗi sẽ làm thay đổi hành vi và cần được thống nhất riêng. Đây là bài luyện refactoring, chưa quy định cách làm tròn tiền.

## Bài tự luyện

Viết thêm một test cho loại khách 3 giảm 15%. Dự đoán phiên bản nào sẽ thất bại trước khi thêm quy tắc. Giải thích vì sao đây là thay đổi yêu cầu và nên có commit riêng.

## Đọc thêm

- [PEP 8](https://peps.python.org/pep-0008/)
- [Refactoring](https://refactoring.com/)
- [Python unittest](https://docs.python.org/3.12/library/unittest.html)

## Code Quality Analysis

A before-and-after refactoring analysis was conducted
using Radon 6.0.1.

| Metric | Before | After |
| --- | ---: | ---: |
| Source Lines of Code | 10 | 9 |
| Maximum Cyclomatic Complexity | 5 | 4 |
| Average Cyclomatic Complexity | 5.00 | 2.50 |
| Estimated Cognitive Complexity | 7 | 3 |
| Maintainability Index | 63.35 | 64.07 |
| Halstead Volume | 105.49 | 64.53 |
| Halstead Effort | 345.23 | 193.59 |

All seven regression tests passed.

[Full Code Quality Analysis](metrics/README.md)
