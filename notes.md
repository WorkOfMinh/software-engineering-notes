# Ghi chú nền tảng

## Top-down Approach và XMind

Bắt đầu bằng mục tiêu, chia thành nhóm chức năng, rồi đặt điều kiện kiểm tra cho từng thao tác. Trong XMind, dùng mục tiêu làm chủ đề trung tâm. Ví dụ với một hệ thống hỗ trợ nội bộ, có thể phân rã như sau.

- Tiếp nhận yêu cầu
  - Nhận từ email hoặc biểu mẫu
  - Kiểm tra tiêu đề và mã phiếu
- Điều phối
  - Phân loại
  - Giao người phụ trách
- Theo dõi
  - Xem trạng thái
  - Đóng hoặc mở lại

## Requirement Engineering

**User story** — Là điều phối viên, tôi muốn hoàn tác lần giao việc gần nhất để sửa nhanh khi chọn nhầm người.

**Use case** — Điều phối viên chọn phiếu và nhấn Hoàn tác. Hệ thống khôi phục người phụ trách trước đó. Nếu lịch sử trống, hệ thống báo lỗi và giữ nguyên dữ liệu.

**Acceptance criteria**

- Khi phiếu chuyển từ A sang B rồi C, một lần hoàn tác đưa về B.
- Hoàn tác thêm lần nữa đưa về A.
- Lệnh giao việc không hợp lệ không được thêm vào lịch sử.

INVEST là sáu tiêu chí rà soát user story. Kiểm tra câu chuyện có độc lập, có thể thương lượng, tạo giá trị, ước lượng được, đủ nhỏ và kiểm thử được hay không. Ví dụ trên còn cần làm rõ lịch sử có phải tồn tại sau khi khởi động lại hay không.

## Clean Code và Unit Testing

Đặt tên theo hành vi như assign và undo. Tách việc kiểm tra đầu vào khỏi xử lý nghiệp vụ khi mỗi phần có thể thay đổi độc lập. Mỗi test nên thể hiện rõ dữ liệu ban đầu, thao tác và kết quả kỳ vọng (Arrange, Act, Assert).

[Ví dụ kiểm thử Command](patterns/Behavioral-06-10/test_command.py) kiểm tra cả luồng thành công và lịch sử trống.

## SOLID

| Nguyên tắc | Câu hỏi khi review | Ví dụ |
|---|---|---|
| Single Responsibility | Điều gì khiến lớp phải thay đổi? | Tách cách ghi CSV khỏi quy tắc xác thực phiếu. |
| Open/Closed | Có thể mở rộng hành vi mà giữ nguyên logic ổn định không? | Thêm TextJob mà giữ nguyên ExportJob.export. |
| Liskov Substitution | Thay một triển khai có còn giữ cam kết với bên gọi không? | Mọi nguồn hợp lệ đều trả Ticket khi gọi read. |
| Interface Segregation | Bên dùng có phải phụ thuộc vào thao tác thừa không? | Nguồn chỉ đọc chỉ cần read, không cần delete. |
| Dependency Inversion | Logic cấp cao phụ thuộc vào hợp đồng hay chi tiết cụ thể? | Router nhận hàm phân loại thay vì tự khởi tạo một dịch vụ cụ thể. |

## Đọc thêm

- [Design patterns — Refactoring Guru](https://refactoring.guru/design-patterns/catalog)
- [unittest — Python](https://docs.python.org/3.12/library/unittest.html)
