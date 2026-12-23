# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Nguyễn Phạm Hoàng Trung**
- **Lớp:**
- **Link repository:**
- **Hệ điều hành (Windows/macOS):**
- **Phiên bản Python (gõ `python --version`):**

## 4.1. Phân tích độ phức tạp


| Hàm      | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                                                                                         |
| --------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| tim_ma    | O(N)                                    | Trường hợp mã bảo hành tìm được ở cuối danh sách hoặc không có thì phải duyệt từ đầu đến cuối                    |
| loc_trung | O(N)                                    | Phải duyệt từng máy trong danh sách xem có bị trùng không để bỏ qua                                                            |
| goi_het   | O(N^2)                                  | Vòng lặp phải chạy n lần đến khi ds_cho hết phần tử. Bên trong còn pop ds_cho ở vị trí đầu tốn n lần nữa gay tốn n*n |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [X]  enqueue
- [X]  dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [X]  size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X]  huy_bao_hanh
- [X]  hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [X]  hoan_tac đẩy thao tác vào _lam_lai
- [X]  lam_lai
- [X]  dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
if len(ma) == 1
```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range

```

### b) Nguyên nhân

Khi tìm chuỗi đối xứng có hai phần tử VD "aa", lần đầu nó chạy thành công do len = 2. Sau đó gọi đệ quy khiến chuỗi sau khi gọi rỗng nên khi gọi tiếp nó báo IndexError. Nên phải chỉnh lại len <= 1
