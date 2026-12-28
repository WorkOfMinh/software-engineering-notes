# Unit Testing & Continuous Integration

[Learning Milestones](../../MILESTONES.md) · [Roadmap](../../ROADMAP.md)

## 1. Unit Testing Fundamentals

Unit Testing là kỹ thuật kiểm thử các đơn vị phần mềm
nhỏ có thể được kiểm tra độc lập.

Một đơn vị có thể là hàm, phương thức, class hoặc một
nhóm thành phần nhỏ có trách nhiệm liên quan.

### Mục tiêu

- Phát hiện lỗi sớm.
- Kiểm tra logic nghiệp vụ.
- Hỗ trợ refactoring.
- Ngăn ngừa regression.
- Cung cấp tài liệu hành vi có thể thực thi.

## 2. Testing Levels and Types

### Testing Levels

| Level | Phạm vi |
| --- | --- |
| Unit Testing | Một đơn vị phần mềm |
| Integration Testing | Tương tác giữa các thành phần |
| System Testing | Toàn bộ hệ thống |
| Acceptance Testing | Mức độ đáp ứng yêu cầu người dùng |

### Testing Types

| Type | Mục đích |
| --- | --- |
| Functional Testing | Kiểm tra chức năng |
| Non-functional Testing | Kiểm tra thuộc tính chất lượng |
| Regression Testing | Phát hiện lỗi phát sinh sau thay đổi |
| Smoke Testing | Kiểm tra nhanh chức năng thiết yếu |
| Negative Testing | Kiểm tra dữ liệu hoặc thao tác không hợp lệ |

## 3. Testing Pyramid

Testing Pyramid là mô hình định hướng phân bổ
các cấp độ kiểm thử tự động.

- Unit Tests có số lượng lớn và tốc độ thực thi nhanh.
- Integration Tests kiểm tra sự phối hợp giữa các thành phần.
- End-to-End Tests xác minh các luồng nghiệp vụ hoàn chỉnh.

Tỷ lệ phân bổ thực tế phụ thuộc vào kiến trúc và rủi ro
của từng hệ thống.

## 4. Arrange – Act – Assert

AAA là cách tổ chức một Unit Test thành ba giai đoạn.

| Stage | Trách nhiệm |
| --- | --- |
| Arrange | Chuẩn bị dữ liệu và dependency |
| Act | Thực hiện hành vi cần kiểm tra |
| Assert | Đối chiếu kết quả thực tế với kỳ vọng |

```python
def test_valid_password(self):
    password = "Abcdef12"

    result = is_valid(password)

    self.assertIs(result, True)
```

## 5. Test Fixtures

Test Fixture là dữ liệu, đối tượng và điều kiện môi trường
cần thiết để thực thi test.

| Method | Execution |
| --- | --- |
| setUp | Trước mỗi test |
| tearDown | Sau mỗi test |
| setUpClass | Trước các test trong class |
| tearDownClass | Sau các test trong class |

Fixture hỗ trợ tái sử dụng dữ liệu chuẩn bị và duy trì
sự độc lập giữa các test.

## 6. Test Case Design

### Equivalence Partitioning

Chia dữ liệu đầu vào thành các nhóm có hành vi xử lý
tương đương và lựa chọn dữ liệu đại diện.

### Boundary Value Analysis

Kiểm tra các giá trị tại biên và lân cận biên.

Ví dụ mật khẩu yêu cầu tối thiểu tám ký tự.

| Length | Expected |
| ---: | --- |
| 7 | Invalid |
| 8 | Valid if other rules are satisfied |
| 9 | Valid if other rules are satisfied |

### Negative Testing

Kiểm tra cách chương trình phản ứng với dữ liệu
không hợp lệ hoặc thao tác không được phép.

## 7. Test Doubles

Test Double là đối tượng thay thế dependency thực
trong quá trình kiểm thử.

| Type | Mục đích |
| --- | --- |
| Dummy | Cung cấp tham số không được sử dụng |
| Stub | Trả về dữ liệu được thiết lập trước |
| Fake | Cung cấp implementation đơn giản hóa |
| Spy | Ghi nhận các tương tác |
| Mock | Xác minh các tương tác được kỳ vọng |

```python
from unittest.mock import Mock

def test_deliver_once(self):
    deliver = Mock()

    Reminder(deliver).send("Dune")

    deliver.assert_called_once_with("Return Dune")
```

## 8. Code Coverage

Code Coverage đo mức độ mã nguồn được thực thi
trong quá trình kiểm thử.

| Type | Đối tượng đo |
| --- | --- |
| Statement Coverage | Câu lệnh |
| Branch Coverage | Hướng rẽ |
| Condition Coverage | Điều kiện con |
| Function Coverage | Hàm |
| Path Coverage | Đường thực thi |

Coverage cao không đảm bảo mọi yêu cầu nghiệp vụ
đều được kiểm tra chính xác.

### Practical Results

- Initial coverage of 95%.
- Final coverage of 100%.
- Unit tests increased from 67 to 78.

[Coverage Analysis](coverage/README.md)

## 9. Test-Driven Development

TDD là phương pháp sử dụng test để định hướng
quá trình phát triển phần mềm.

| Stage | Hoạt động |
| --- | --- |
| Red | Viết test thất bại vì thiếu hành vi |
| Green | Triển khai giải pháp đủ để test thành công |
| Refactor | Cải thiện thiết kế và giữ nguyên hành vi |

Các kỹ thuật đã thực hành gồm Fake It, Triangulation
và Obvious Implementation.

### Practical Exercise

Password Validator được phát triển thông qua
các vòng lặp kiểm thử tăng dần.

- Six functional requirements.
- Ten initial unit tests.
- Boundary and negative testing.
- Incremental implementation.
- Guard clauses and refactoring.

[TDD Practical Exercise](tdd/README.md)

## 10. Testing Best Practices

### FIRST Principles

| Principle | Meaning |
| --- | --- |
| Fast | Test chạy nhanh |
| Independent | Test độc lập |
| Repeatable | Kết quả có thể lặp lại |
| Self-Validating | Tự xác định thành công hoặc thất bại |
| Timely | Viết test đúng thời điểm |

### Common Anti-patterns

| Anti-pattern | Vấn đề |
| --- | --- |
| Flaky Tests | Kết quả thiếu ổn định |
| Shared State | Test phụ thuộc dữ liệu chung |
| Over-Mocking | Kiểm tra Mock thay vì logic nghiệp vụ |
| Fragile Tests | Dễ hỏng khi refactor |
| Missing Assertions | Không xác minh kết quả |
| Implementation Coupling | Phụ thuộc chi tiết triển khai |
| Coverage Obsession | Chỉ tập trung vào tỷ lệ coverage |

### False Positive and False Negative

- False Positive xảy ra khi test báo lỗi dù hành vi đúng.
- False Negative xảy ra khi test bỏ sót lỗi.

## 11. Mutation Testing

Mutation Testing đánh giá khả năng phát hiện lỗi
của bộ kiểm thử thông qua các thay đổi có chủ đích
trong mã nguồn.

| Term | Definition |
| --- | --- |
| Mutant | Implementation bị thay đổi |
| Killed | Test phát hiện thay đổi |
| Survived | Test không phát hiện thay đổi |
| Equivalent | Thay đổi không làm khác hành vi quan sát được |

### Practical Results

| Metric | Before | After |
| --- | ---: | ---: |
| Unit tests | 10 | 12 |
| Code coverage | 100% | 100% |
| Mutation score | 60% | 100% |

The experiment used five manually selected mutants.

[Mutation Testing Experiment](mutation-testing/README.md)

## 12. Continuous Integration

Continuous Integration tự động kiểm tra các thay đổi
mã nguồn được tích hợp vào repository.

GitHub Actions được sử dụng để chạy các test suites
và kiểm tra ngưỡng coverage tối thiểu.

### Workflow Configuration

- Python 3.12
- Six test suites
- Branch coverage enabled
- Minimum combined coverage threshold of 95%

[GitHub Actions Workflow](../../.github/workflows/tests.yml)

## References

- [Python unittest](https://docs.python.org/3.12/library/unittest.html)
- [Coverage.py](https://coverage.readthedocs.io/en/latest/)
- [Martin Fowler — TDD](https://martinfowler.com/bliki/TestDrivenDevelopment.html)
- [Microsoft — Unit Testing Best Practices](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices)
- [PIT — Mutation Testing](https://pitest.org/quickstart/basic_concepts/)
