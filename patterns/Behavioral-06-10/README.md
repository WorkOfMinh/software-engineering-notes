# Bài 8 · Behavioral Patterns
Python 3.12, chỉ dùng thư viện chuẩn. Giải nén rồi mở PowerShell tại thư mục chứa README.md. Chạy python -m unittest -v. Mở SVG bằng trình duyệt. DOT là mã nguồn sơ đồ. tests.txt lưu kết quả kiểm thử. Tất cả ví dụ framework là tài liệu đọc, không cần cài framework.
 
Cách tự học: đọc đề ở mục 3, mở test trước, thử viết lời giải ở bản sao. Sau đó so sánh với phần sau dòng # Advanced. Trong test, m là bí danh của module bài học.

## 06 · Strategy — Chọn cách tính phí

### 1. Hình, code và kiểm thử cơ bản

![Strategy](strategy.svg)

Shipping nhận một hàm rate. Cùng 2 kg có giá 10 theo standard và 20 theo express. Đổi rate mà không sửa quote.

[Đọc lý thuyết](https://refactoring.guru/design-patterns/strategy) · [Code](strategy.py) · [Test](test_strategy.py)

    python -m unittest -v test_strategy.Basic

### 2. [Django REST Framework · Parsers](https://www.django-rest-framework.org/api-guide/parsers/)

Khi đọc request.data, framework dùng Content-Type để chọn parser. JSONParser và FormParser triển khai các cách phân tích dữ liệu. Phần chọn parser thuộc cơ chế điều phối. Mỗi parser đóng vai trò chiến lược.

### 3. Bài nâng cao

Viết Router nhận một callable. Với WiFi, chính sách từ khóa trả IT, còn chính sách luôn trả Billing phải ghi đè được kết quả ấy. Đầu vào trắng phải bị từ chối trước khi gọi policy.

    python -m unittest -v test_strategy.Advanced

**Đối chiếu lời giải.** test_invalid dùng Mock để kiểm tra chính sách chưa được gọi. Với thuật toán ngắn, truyền hàm đủ để thể hiện Strategy.

## 07 · State — Đổi hành vi khi đổi trạng thái

### 1. Hình, code và kiểm thử cơ bản

![State](state.svg)

Lamp chuyển lời gọi press cho đối tượng trạng thái. Off chuyển sang On, On chuyển sang Off.

[Đọc lý thuyết](https://refactoring.guru/design-patterns/state) · [Code](state.py) · [Test](test_state.py)

    python -m unittest -v test_state.Basic

### 2. [Qt · State Machine](https://doc.qt.io/qt-6/qtstatemachine-cpp-guide.html)

QStateMachine quản lý trạng thái và chuyển tiếp. QState có thể đặt thuộc tính khi được kích hoạt. Đây là ví dụ máy trạng thái trong framework. Trong ví dụ GoF, chính object trạng thái nhận ủy quyền xử lý hành vi.

### 3. Bài nâng cao

Cài đặt vòng đời Open → Assigned → Closed → Open. Không cho phép đóng trực tiếp khi đang Open. Kiểm tra cả ngoại lệ và trạng thái sau lỗi.

    python -m unittest -v test_state.Advanced

**Đối chiếu lời giải.** Phase mặc định từ chối thao tác. Mỗi lớp con chỉ mở thao tác hợp lệ. Nếu chỉ cần lưu một nhãn trạng thái thì enum có thể đơn giản hơn.

## 08 · Observer — Thông báo cho người đăng ký

### 1. Hình, code và kiểm thử cơ bản

![Observer](observer.svg)

Bulletin lưu các callback. Đăng ký hai người nhận rồi hủy một người. Lần phát tiếp theo chỉ đến người còn đăng ký.

[Đọc lý thuyết](https://refactoring.guru/design-patterns/observer) · [Code](observer.py) · [Test](test_observer.py)

    python -m unittest -v test_observer.Basic

### 2. [Django · Signals](https://docs.djangoproject.com/en/5.2/topics/signals/)

Receiver đăng ký với signal, chẳng hạn post_save. send_robust cho phép thu thập ngoại lệ của receiver. Cân nhắc gọi trực tiếp khi nhất thiết phải kiểm soát thứ tự của từng bước.

### 3. Bài nâng cao

Xây dựng TicketFeed. Đăng ký lặp không gây gửi lặp. Khi người nhận đầu tiên lỗi, những người sau vẫn nhận thông báo. Thay đổi đăng ký chỉ có hiệu lực từ lần phát sau.

    python -m unittest -v test_observer.Advanced

**Đối chiếu lời giải.** Duyệt tuple chụp danh sách lúc bắt đầu. Trả danh sách lỗi về cho nơi gọi. Đây là cơ chế đồng bộ trong bộ nhớ, không đảm bảo chuyển phát sau khi tiến trình dừng.

## 09 · Command — Biến thao tác thành đối tượng

### 1. Hình, code và kiểm thử cơ bản

![Command](command.svg)

Tạo SwitchOn(lamp) chưa bật đèn. Hàm press nhận lệnh rồi gọi execute. Lamp là đối tượng nhận tác động.

[Đọc lý thuyết](https://refactoring.guru/design-patterns/command) · [Code](command.py) · [Test](test_command.py)

    python -m unittest -v test_command.Basic

### 2. [Django · Management commands](https://docs.djangoproject.com/en/5.2/howto/custom-management-commands/)

Lớp Command kế thừa BaseCommand và định nghĩa handle. Django tìm lệnh và gọi nó qua cơ chế quản lý. Lệnh Django không mặc định có undo.

### 3. Bài nâng cao

Viết Assign và History. Đổi người phụ trách từ A sang B rồi C. Undo hai lần phải trở lại B rồi A. Không thêm lệnh thất bại vào lịch sử. Từ chối undo nếu lịch sử rỗng.

    python -m unittest -v test_command.Advanced

**Đối chiếu lời giải.** Lưu người phụ trách cũ khi thực thi. Chỉ thêm lệnh sau khi thành công. Ví dụ giả định một lịch sử cục bộ, không có chỉnh sửa đồng thời. Undo không tự đảo ngược hành động đã diễn ra bên ngoài.

## 10 · Chain of Responsibility — Chuyển tiếp đến nơi có thể xử lý

### 1. Hình, code và kiểm thử cơ bản

![Chain of Responsibility](chain.svg)

Khoản hoàn tiền dương đến 50 do Clerk xử lý, trên 50 đến 500 chuyển Manager. Các trường hợp khác trả Manual.

[Đọc lý thuyết](https://refactoring.guru/design-patterns/chain-of-responsibility) · [Code](chain.py) · [Test](test_chain.py)

    python -m unittest -v test_chain.Basic

### 2. [Django · Authentication backends](https://docs.djangoproject.com/en/5.2/topics/auth/customizing/)

Django thử các backend theo thứ tự và dừng ở lần thành công đầu tiên. PermissionDenied có thể dừng hẳn chuỗi. Đây là ví dụ về hành vi điều phối của chuỗi ngay cả khi framework giữ danh sách backend.

### 3. Bài nâng cao

Xếp các handler theo thứ tự trống → khẩn → WiFi → thủ công. URGENT wifi phải tới Duty. Kiểm tra handler kế tiếp không nhận yêu cầu đã xử lý.

    python -m unittest -v test_chain.Advanced

**Đối chiếu lời giải.** Mỗi Handler giữ successor. test_stop dùng mock chứng minh dừng thật sự. Đối sánh chuỗi con là quy tắc minh họa, không đủ phân loại ngôn ngữ thực tế.
