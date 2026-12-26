# Bài 7 · Structural Patterns · 03–05
Giải nén. Mở PowerShell tại thư mục có README.md. Dùng Python 3.12, không cần cài thư viện. Chạy python -m unittest -v. File tests.txt ghi lại kết quả mẫu.
Mở các file SVG bằng trình duyệt. File DOT là mã nguồn của hình. Trong sơ đồ, mũi tên tam giác rỗng nét liền chỉ kế thừa, nét đứt biểu thị đáp ứng hợp đồng, mũi tên thường biểu thị sử dụng.
Mỗi bài có phần Basic và Advanced. Đọc đề rồi tự viết trước khi xem lời giải sau dòng # Advanced. Test dùng dữ liệu giả, không kết nối mạng.

## 03 · Adapter

![adapter](adapter.svg)
### 1. Nhiệt kế
Xem adapter.svg và SensorAdapter trong adapter.py. Phần mềm gọi celsius(), cảm biến chỉ có fahrenheit(). Adapter chuyển cả tên phương thức lẫn đơn vị bằng (F − 32) × 5/9.
Chạy python -m unittest -v test_adapter.Basic. Kiểm tra điểm đóng băng và số thập phân bằng assertAlmostEqual.
### 2. Framework
[Django 5.2 · Async adapters](https://docs.djangoproject.com/en/5.2/topics/async/)
Ví dụ trong một hàm async, với lookup là hàm đồng bộ đã có

    from asgiref.sync import sync_to_async
    result = await sync_to_async(lookup)(42)

Client cần một callable có thể await. Hàm gốc chạy đồng bộ. sync_to_async tạo cầu nối giữa hai cách gọi. Đối chiếu về mục đích, cách triển khai dùng callable thay vì bắt buộc có lớp adapter tự viết.
### 3. Bài nâng cao
Hai nguồn gửi thông tin khác nhau. Hộp thư trả dict bằng latest(), biểu mẫu trả cặp bằng fetch_pair(). Viết hai adapter có read() trả Ticket(key, title), bỏ khoảng trắng và từ chối trường thiếu, rỗng hoặc sai kiểu. Giữ số 0 đầu mã.
Chạy python -m unittest -v test_adapter.Advanced. Lời giải dùng normalize chung, không đổi dữ liệu gốc. Nếu nguồn đổi tên trường, chỉ sửa adapter tương ứng.

## 04 · Decorator

![decorator](decorator.svg)
### 1. Trang trí văn bản
Xem decorator.svg. Plain và Brackets dùng chung render(text). Brackets gọi lớp bên trong rồi thêm ngoặc vào kết quả. Bọc hai lần tạo [[A]].
Chạy python -m unittest -v test_decorator.Basic.
### 2. Framework
[Django 5.2 · Middleware](https://docs.djangoproject.com/en/5.2/topics/http/middleware/)
Ví dụ một middleware đơn giản

    def mark_response(get_response):
        def middleware(request):
            response = get_response(request)
            response["X-Lab"] = "demo"
            return response
        return middleware

Mỗi lớp có thể gọi lớp trong rồi thêm hành vi. Request đi từ ngoài vào, response quay từ trong ra. Middleware còn có thể kết thúc sớm, vì vậy đây là ví dụ về cơ chế bao bọc tương tự Decorator.
### 3. Bài nâng cao
Viết MaskDigits để thay từng chữ số bằng dấu * và Numbered để thêm #7 vào đầu. Cả hai xử lý đầu vào trước khi gọi lớp bên trong. Làm sao giữ số thứ tự nhưng che chữ số trong nội dung? Đảo thứ tự sẽ ra gì?
Chạy python -m unittest -v test_decorator.Advanced. Đối chiếu test_preserve_number và test_hide_number. Đây là bài biến đổi chuỗi, không phải bộ lọc dữ liệu nhạy cảm hoàn chỉnh.

## 05 · Facade

![facade](facade.svg)
### 1. Rạp phim tại nhà
HomeCinema.watch() giảm đèn trước khi phát phim. Chạy python -m unittest -v test_facade.Basic. Mock ghi lại đúng thứ tự gọi.
### 2. Framework
[Django 5.2 · Sending email](https://docs.djangoproject.com/en/5.2/topics/email/)
Ví dụ gọi API khi đã cấu hình Django

    from django.core.mail import send_mail
    send_mail("Hello", "Demo", "from@example.org", ["to@example.org"])

Django gọi send_mail là một hàm bọc mỏng. Từ góc nhìn client, nó cung cấp lối gọi đơn giản để tạo EmailMessage và gửi qua backend. Nếu cần đính kèm file, dùng API chi tiết của EmailMessage. Ví dụ chỉ để đọc, không chạy và không gửi thư khi test.
### 3. Bài nâng cao
Xem facade.svg. Viết submit(title) kiểm tra tiêu đề, phân tuyến, lưu, thông báo. Tiêu đề trắng phải bị từ chối trước khi gọi bất kỳ dịch vụ nào. Lưu lỗi thì dừng. Nếu gửi thông báo bị timeout, trả mã ticket đã lưu cùng trạng thái chưa rõ kết quả gửi.
Chạy python -m unittest -v test_facade.Advanced. Lời giải trong facade.py. Kiểm tra mock_calls để phát hiện cả thao tác thừa. Bài này không chống trùng giữa nhiều lần submit.

## Ôn tổng quan
Adapter đổi giao diện. Bridge tách hai chiều thay đổi. Composite xử lý cả cây và lá qua cùng giao diện. Decorator thêm hành vi. Facade đơn giản hóa thao tác. Flyweight chia sẻ phần dữ liệu chung. Proxy kiểm soát truy cập.
