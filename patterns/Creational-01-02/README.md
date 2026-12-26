# Creational Patterns · Bài 1 và 2

Giải nén, mở PowerShell tại thư mục chứa README.md. Python 3.12, chỉ dùng thư viện chuẩn.
Mở SVG bằng trình duyệt. Đọc đề bài trước khi xem phần nâng cao trong mã nguồn.

## 1. Singleton

### Output 1 · Hai quầy dùng chung một bảng gọi số
![singleton](singleton.svg)

Mở singleton.svg và đọc Display trong singleton.py. Python gọi __new__ để tạo hoặc trả về đối tượng. Nếu khai báo __init__, Python có thể gọi lại nó mỗi lần gọi Display(), nên đừng đặt thao tác xóa nội dung ở đó. Ví dụ cơ bản chỉ dùng một luồng.

Chạy python -m unittest -v test_singleton.Basic
Đọc test_identity để thấy assertIs so sánh danh tính đối tượng. test_shared_message kiểm tra hành vi và khôi phục dữ liệu cũ sau test.

### Output 2 · .NET Dependency Injection
Ví dụ đăng ký trong ứng dụng đã có IServiceCollection services và lớp CounterService.

    services.AddSingleton<CounterService>();

Hai lần lấy cùng dịch vụ từ cùng container dùng chung instance. Đối chiếu với Display tự giữ instance. Hai container độc lập có thể có hai instance. Cả hai cách đều cần bảo vệ các thao tác đồng thời trên dữ liệu dùng chung.
[Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/service-lifetimes)

### Output 3 · Bài tập nâng cao
Tạo TicketCounter để 8 luồng lấy 1.000 số liên tiếp, không trùng. Gọi constructor nhiều lần vẫn giữ bộ đếm. Thử viết trước khi xem lời giải trong singleton.py.
Chạy python -m unittest -v test_singleton.Advanced
Một khóa bảo vệ khởi tạo. Khóa thứ hai bảo vệ thao tác tăng và đọc. Thử giải thích tại sao chỉ khóa khởi tạo vẫn chưa đủ. Test chạy đồng thời giúp phát hiện lỗi nhưng không chứng minh mọi lịch chạy đều đúng. Bộ đếm chỉ có hiệu lực trong một tiến trình, mất khi khởi động lại.

## 2. Factory Method

### Output 1 · Công ty vận tải
![factory](factory.svg)

Mở factory.svg. Đọc Logistics.dispatch trong factory_method.py rồi lần theo create_vehicle. Mũi tên tam giác rỗng nét liền biểu diễn kế thừa, nét đứt biểu diễn thực thi hợp đồng. Trong Python các lớp đáp ứng Protocol nhờ có đúng phương thức.
Chạy python -m unittest -v test_factory_method.Basic
Hai test kiểm tra cùng thao tác dispatch cho đường bộ và đường biển.

### Output 2 · .NET ADO.NET
Ví dụ C# khi đã có một DbProviderFactory tên factory.

    using var connection = factory.CreateConnection()
        ?? throw new InvalidOperationException();

DbProviderFactory là Creator. CreateConnection là phương thức virtual. DbConnection là kiểu sản phẩm cơ sở. Provider cụ thể quyết định lớp kết nối trả về. Xét riêng phương thức này, vì toàn bộ factory còn tạo được nhiều loại sản phẩm khác.
[Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/api/system.data.common.dbproviderfactory.createconnection?view=net-9.0)

### Output 3 · Bài tập nâng cao
Viết ExportJob xuất id và title ở dạng JSON hoặc CSV. Chuẩn hóa khoảng trắng và từ chối trường trống tại một nơi. Giữ được Unicode, dấu phẩy, dấu nháy và xuống dòng trong tiêu đề CSV. Bổ sung dạng text mà không sửa export().
Chạy python -m unittest -v test_factory_method.Advanced
Đối chiếu ExportJob, JsonJob, CsvJob trong factory_method.py và TextJob trong test_extension. Các test đọc lại kết quả bằng bộ phân tích CSV và JSON để kiểm tra nội dung.

## Tự đánh giá
1. Nếu hai quầy chạy trên hai máy riêng biệt, Display có còn dùng chung không?
2. Nếu thay đổi cách kiểm tra id, cần sửa bao nhiêu lớp?
3. Nếu đã có sẵn một Writer và chỉ cần truyền nó vào, có cần tạo một lớp Job mới?

Đáp án gợi ý. 1. Không, cần một nguồn dữ liệu chung. 2. Một lớp ExportJob. 3. Có thể truyền Writer vào trực tiếp để đơn giản hóa.

Chạy toàn bộ bằng python -m unittest -v. Các đoạn .NET minh họa API, không có dự án C# kèm theo.
