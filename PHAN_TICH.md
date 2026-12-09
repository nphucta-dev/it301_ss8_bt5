# Bài 5: Phân tích lỗi thống kê thời lượng Zing MP3

## 1. Nguyên nhân sai tổng thời lượng
8:48 = 8 × 60 + 48 = 528 giây. So với 743 giây, thiếu 215 giây của ZM001. Vòng lặp bắt đầu từ `playlist.head.next`, tức node thứ hai, nên bỏ sót node đầu.

## 2. Sửa total_seconds
Thay `current = playlist.head.next` bằng `current = playlist.head`. Khi danh sách rỗng, current là None, vòng lặp không chạy và hàm trả về 0, không phát sinh lỗi.

## 3. Kiểu dữ liệu so sánh
Hai giá trị lấy từ split là chuỗi (str). Python so sánh chuỗi theo thứ tự từ điển, ký tự đầu tiên '9' lớn hơn '2', nên `"95" > "248"` là True.

## 4. Sửa phép so sánh
Với ZM001 - 95 và ZM002 - 1000, mã cũ chọn ZM001 vì chuỗi "95" lớn hơn "1000". Phép so sánh đúng là:

```python
if int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1]):
    best = current
```

## 5. Hai bài có cùng thời lượng
Giữ bài đứng trước vì chỉ cập nhật best khi thời lượng mới lớn hơn nghiêm ngặt (dấu >), không cập nhật khi bằng nhau.

## 6. Danh sách rỗng
Kiểm tra trước khi truy cập head.next hoặc head.value:

```python
if playlist.head is None:
    return None
```

## 7. Định dạng thời lượng
185 // 60 = 3 và 185 % 60 = 5. Hàm str(5) không tự thêm số 0 nên kết quả là 3:5. Dùng `f"{minutes}:{rest:02d}"` để nhận 3:05.

## 8. Độ phức tạp
Ba hàm không thay đổi node, giá trị hoặc liên kết của danh sách phát. total_seconds và longest_song đều duyệt tối đa n node, có thời gian O(n) và bộ nhớ phụ O(1) nếu coi độ dài chuỗi mỗi bài là hữu hạn cố định. format_duration có thời gian và bộ nhớ O(1) theo mô hình số nguyên kích thước cố định.
