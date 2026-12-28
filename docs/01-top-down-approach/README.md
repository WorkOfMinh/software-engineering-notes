# M01 · Top-down Approach và XMind

**Mục tiêu học** — Từ một yêu cầu chung, chia nhỏ chức năng đến khi có thể viết tiêu chí kiểm tra. Ví dụ giả định là thư viện trường học.

## 1. Ba khái niệm

- **Top-down** bắt đầu từ kết quả người dùng cần, rồi đi dần vào chi tiết.
- **Functional decomposition** chia một chức năng lớn thành các trách nhiệm nhỏ hơn. Mỗi nhánh trả lời câu hỏi “Việc này gồm những việc gì?”.
- **Stepwise refinement** làm rõ từng bước trừu tượng cho đến khi đủ cụ thể để triển khai. Ví dụ, “kiểm tra hạn mức” được làm rõ thành “cho mượn nếu số bản đang mượn nhỏ hơn 3”.

**Bottom-up** bắt đầu từ những phần đã có. Nếu có sẵn danh mục sách, danh sách thẻ và sổ mượn, ta xem cách kết hợp chúng để phục vụ người đọc. Có thể dùng cả hai hướng. Phân rã từ trên xuống giúp thấy yêu cầu, đối chiếu từ dưới lên giúp phát hiện dữ liệu thiếu.

## 2. Bài toán mượn một bản sách

Thủ thư muốn cho một bạn đọc mượn đúng một bản sách. Theo quy định giả định, thẻ phải còn hiệu lực, bạn đọc được giữ tối đa 3 bản cùng lúc và bản sách phải còn sẵn. Bài này chỉ xét một thủ thư thao tác tại một thời điểm. Đặt trước, trả sách và tiền phạt nằm ngoài phạm vi.

![Phân rã chức năng cho mượn sách](examples/borrow.png)

[Tải sơ đồ XMind](examples/borrow.xmind) · [Bản Markdown dự phòng](examples/borrow.md)

Chỉ chấp nhận khi xác định được bạn đọc, thẻ còn hiệu lực, bạn đọc đang giữ dưới 3 bản và bản sách yêu cầu tồn tại, còn sẵn. Nếu một điều kiện không đạt, thông báo lý do và giữ nguyên sổ mượn cùng trạng thái sách.

Đường nối thể hiện quan hệ cha–con. Các nhánh cùng cấp không quy định thứ tự thực thi. Khi cần thể hiện trình tự, hãy viết một kịch bản riêng.

## 3. Từ nhánh đến điều kiện kiểm tra

| Tình huống | Dữ liệu ban đầu | Kết quả mong đợi |
|---|---|---|
| Mượn bản thứ 3 | Thẻ hợp lệ, đang giữ 2 bản, sách còn | Ghi đúng một lượt, số bản tăng lên 3, bản vừa mượn không còn sẵn |
| Mượn bản thứ 4 | Thẻ hợp lệ, đang giữ 3 bản, sách còn | Từ chối vì hết hạn mức, giữ nguyên sổ mượn và kho |
| Không xác định được bạn đọc | Mã bạn đọc không tồn tại | Từ chối, giữ nguyên dữ liệu |
| Không tìm thấy bản sách | Mã bản sách không tồn tại | Báo sai mã, giữ nguyên dữ liệu |
| Thẻ hết hạn | Đang giữ 0 bản, sách còn | Từ chối vì thẻ hết hạn, dữ liệu giữ nguyên |
| Hết bản | Thẻ hợp lệ, đang giữ 1 bản, bản yêu cầu đã cho mượn | Báo bản không còn sẵn, dữ liệu giữ nguyên |

**Vì sao kiểm tra nhỏ hơn 3?** Nếu đang giữ 2 bản, thêm một bản sẽ đạt mức tối đa. Nếu dùng điều kiện nhỏ hơn hoặc bằng 3 trước khi ghi, người đang giữ 3 bản sẽ mượn được bản thứ 4.

## 4. Thực hành XMind trên Windows

1. Tạo sơ đồ mới với mục tiêu “Cho mượn một bản sách”.
2. Chọn nút trung tâm, nhấn Tab để tạo chủ đề con. Nhấn Enter khi đang chọn nhánh để thêm nhánh cùng cấp.
3. Ghi chức năng bằng động từ và đối tượng. Nếu thấy “Python” đứng cạnh “Kiểm tra thẻ”, hãy chuyển lựa chọn công nghệ về ghi chú triển khai.
4. Dừng phân rã khi có thể nêu đầu vào, kết quả và cách kiểm tra. Số tầng có thể khác nhau giữa các nhánh.

## 5. Bài tự làm

Thay đổi yêu cầu để giáo viên được mượn 5 bản, học sinh vẫn được mượn 3 bản. Sửa một bản sao sơ đồ và viết bốn ca kiểm tra tại giới hạn của cả hai nhóm. Nhánh nào giữ nguyên? Nếu không biết loại thẻ, cần hỏi thêm điều gì?

## Đọc thêm

- [Cornell University — Stepwise refinement](https://www.cs.cornell.edu/courses/JavaAndDS/stepwise/stepwise.html)
- [XMind — Add Topic Button](https://xmind.com/user-guide/add-topic-button)
