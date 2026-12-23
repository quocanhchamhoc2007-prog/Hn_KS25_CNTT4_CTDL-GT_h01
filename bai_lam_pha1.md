# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên: Phạm Quốc Anh**
- **Lớp: CNTT4**
- **Link repository: HN_KS25-CNTT4_CTDL-GT_H01**
- **Hệ điều hành (Windows/macOS): Window 11**
- **Phiên bản Python (gõ `python --version`): Python 3.14.4**

## 4.1. Phân tích độ phức tạp


| Hàm         | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                            |
| ------------ | --------------------------------------- | ----------------------------------------------------------------------------- |
| tim_don_giat | O(n)                                    | trường hợp xấu nhất là đơn ở cuối danh sách hoặc không có đơn |
| loc_trung    | O(n)                                    | vì phải duyệt toàn bộ mảng                                              |
| goi_het      | O(1)                                    | vì chỉ gọi lần lượt ở đầu danh sách                                 |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X]  huy_nhan
- [X]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

mã (rar)

### b) Tên lỗi Python báo

```text
lỗi kiểu dữ liệu
```

### b) Nguyên nhân

nho nhập kiểu dữ liệu str
