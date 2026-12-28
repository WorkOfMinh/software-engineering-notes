# M03 · SOLID Principles

Mở [ví dụ trước](solid_before.py), [ví dụ sau](solid_after.py) và [10 unit test](test_solid.py) cạnh nhau. Mỗi chữ cái là một bài độc lập. Một số ví dụ cố ý đổi giao diện để minh họa cách thiết kế lại.

## S · Single Responsibility Principle

Gom những phần thay đổi vì cùng một lý do. Quy chế chấm điểm và ngôn ngữ hiển thị do hai nhóm quyết định. Trong Grade, đổi ngưỡng đạt và đổi chữ “Đạt” đều sửa cùng lớp. Sau khi tách, passed quyết định kết quả còn label diễn đạt kết quả đó. TestSRP kiểm tra điểm biên và đối chiếu chuỗi với bản cũ.

**Thử nghĩ** — Nếu cần hiển thị thêm tiếng Anh, có cần sửa ngưỡng điểm không?

## O · Open/Closed Principle

Chọn phần có khả năng thay đổi để có thể bổ sung hành vi mà giữ ổn định phần sử dụng nó. Bản cũ xét từng loại thẻ trong may_borrow. Bản mới nhận một hàm chính sách. Ví dụ may_borrow(2, limit(3)) cho phép mượn. Khi tạm ngừng cho mượn, truyền hàm luôn trả False. TestOCP kiểm tra cả chính sách cũ và chính sách mới.

**Đánh đổi** — Nếu chỉ thay đổi con số 3 hoặc 5, một bảng hạn mức thường đã đủ. Ví dụ dùng hàm để minh họa trường hợp quy tắc thay đổi cả cách xét.

## L · Liskov Substitution Principle

Khi bên gọi dựa vào một cam kết, mọi kiểu thay thế phải giữ cam kết đó. Trong bản cũ, tài khoản cho phép rút 1 khi có 10. LockedAccount từ chối mọi lần rút nên phá vỡ cam kết. Bản mới chỉ cho hai tài khoản chia sẻ khả năng đọc số dư. Chức năng rút tiền thuộc CurrentAccount.

TestLSP có một test mong đợi lỗi từ bản cũ để tái hiện vấn đề. Test còn lại kiểm tra cả hai kiểu đều đọc được số dư và thao tác đọc không làm thay đổi số dư.

## I · Interface Segregation Principle

Thiết kế giao diện theo nhu cầu bên sử dụng. Hàm in biên nhận chỉ cần print_page. Nếu buộc máy in thường cung cấp scan, nó sẽ phải khai báo một thao tác vô nghĩa. Tách Printer và Scanner cho phép thiết bị đa năng hỗ trợ cả hai, còn máy in đơn giản chỉ cần một. TestISP dùng cả hai loại thiết bị.

**Phân biệt với L** — L hỏi việc thay đối tượng có làm sai hành vi không. I hỏi bên gọi bị buộc phụ thuộc vào thao tác thừa nào.

## D · Dependency Inversion Principle

Logic cấp cao dựa vào một hợp đồng nhỏ để gửi nội dung. Reminder quyết định lời nhắc, còn nơi khởi tạo chọn cách gửi. Bản cũ gọi print trực tiếp. Bản mới nhận một callable qua hàm khởi tạo. TestDIP dùng danh sách và Mock để xác minh nội dung và số lần gọi mà không cần dịch vụ ngoài.

Truyền đối tượng phụ thuộc từ ngoài vào là Dependency Injection. DIP là nguyên tắc định hướng phụ thuộc. Nếu lớp vẫn yêu cầu một dịch vụ cụ thể với giao diện riêng của nhà cung cấp, chỉ truyền dịch vụ qua constructor chưa chắc giải quyết được vấn đề.

## Chạy từ thư mục gốc

```powershell
python -m unittest discover -s docs/03-solid-principles -p "test_solid.py" -v
```

10 test minh họa hành vi cụ thể. Việc đánh giá cấu trúc thiết kế vẫn cần đọc code. Các ví dụ giả định số bản sách không âm và điểm đã hợp lệ.

## Bài tự làm

Thử cho phép một loại thẻ mới mượn tối đa 7 bản. Viết test cho 6 và 7 bản đang mượn. Sau đó tạo một cách gửi lời nhắc chỉ ghi vào danh sách. Chỉ ra phần nào thay đổi và phần nào được giữ nguyên.

## Đọc thêm

- [Robert C. Martin — Solid Relevance](https://blog.cleancoder.com/uncle-bob/2020/10/18/Solid-Relevance.html)
