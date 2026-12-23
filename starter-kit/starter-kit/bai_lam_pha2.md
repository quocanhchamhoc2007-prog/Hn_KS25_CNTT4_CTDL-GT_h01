# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:Phạm Quốc Anh**
- **Lớp: CNtt4**
- **Link repository: HN_KS25-CNTT4_CTDL-GT_H01 **
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Gemini **
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://share.gemini.google/Vp462owMrbfS**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

2 passed, 1 warning in 0.25s


## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
```


| Trường hợp                                                        | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| -------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                     | đúng                      |                    |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng       | đúng                      |                    |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | đúng                      |                    |
| TH4. Mã đơn giặt không có trong hàng                          | đúng                      |                    |

### b) Độ phức tạp của roi_hang


| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                                                                                  |
| ------------------------------------------------------------------- | ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | O(n)                         | Trong trường hợp xấu nhất (node nằm ở cuối hàng hoặc không tồn tại), thuật toán phải duyệt tuần tự từ`head` đến hết toàn bộ \$n\$ node.                    |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần thực hiện một số lượng cố định các phép gán con trỏ (`prev.next = curr.next`, cập nhật `tail` nếu cần) và giảm `_size`, không phụ thuộc vào \$n\$. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sa0

**Không giảm**, độ phức tạp của cả `roi_hang` vẫn là O(n) Vì danh sách liên kết đôi vẫn phải duyệt tuần tự tối đa \$n\$ node để tìm node có giá trị `value` (O(n), còn bước gỡ node khi đã tìm thấy vốn dĩ đã là O(1) nên không làm thay đổi tổng độ phức tạp \$O(n) + O(1) = O(n)\$.
