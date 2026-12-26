# Software Engineering Notes

Ghi chú và bài thực hành trong quá trình học. Các tình huống ticket là ví dụ giả định.

## Hướng dẫn review

- [Phân tích yêu cầu, Clean Code và SOLID](notes.md)
- [01–02 · Singleton, Factory Method](patterns/Creational-01-02/)
- [03–05 · Adapter, Decorator, Facade](patterns/Structural-03-05/)
- [06–10 · Strategy, State, Observer, Command, Chain of Responsibility](patterns/Behavioral-06-10/)

Mỗi nhóm có README mô tả ba đầu ra cho từng mẫu thiết kế.

1. Tình huống, sơ đồ SVG, mã Python và kiểm thử Basic.
2. Ví dụ từ framework để đối chiếu. Các đoạn này chưa được chạy trên SDK tương ứng.
3. Bài tập mở rộng, lời giải và kiểm thử Advanced.

## Kiểm thử

Từ thư mục gốc, dùng Python 3.12 và thư viện chuẩn. Chạy từng nhóm riêng để unittest tìm đủ 50 test.

```powershell
python -m unittest discover -s patterns/Creational-01-02 -v
python -m unittest discover -s patterns/Structural-03-05 -v
python -m unittest discover -s patterns/Behavioral-06-10 -v
```

Để xem một bài, mở [Command](patterns/Behavioral-06-10/command.py) và [test_command.py](patterns/Behavioral-06-10/test_command.py). Thử dự đoán kết quả sau hai lần Undo trước khi đọc test_lifo.

## Phạm vi

Tài liệu và ví dụ được biên soạn với sự hỗ trợ của AI. Kết quả test phản ánh hành vi của mã ví dụ. Phần tự thực hành có thể bổ sung bằng các commit riêng.

Chủ đề tiếp theo dự kiến là Information Architecture và User Flow.
