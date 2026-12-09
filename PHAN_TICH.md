# Phân tích lỗi: thống kê thời lượng danh sách phát

## 1. 8:48 là bao nhiêu giây? Thiếu số giây của bài nào? Vòng lặp bắt đầu từ node nào?

8 phút 48 giây = 8 * 60 + 48 = 528 giây.

Tổng thời lượng đúng là 743 giây, nên số giây bị thiếu là:

743 - 528 = 215 giây.

Bài bị bỏ sót là ZM001 - 215.

Nguyên nhân là vòng lặp trong hàm total_seconds bắt đầu từ `playlist.head.next`, tức node thứ hai, nên đã bỏ qua node đầu tiên.

## 2. Dòng khởi tạo current đã sửa; kết quả trên danh sách rỗng

Sửa dòng:

`current = playlist.head.next`

thành:

`current = playlist.head`

Sau khi sửa, nếu danh sách rỗng thì `playlist.head` bằng `None`. Vòng lặp `while current is not None` không chạy lần nào và hàm trả về 0.

Hàm không còn báo lỗi vì không gọi `.next` trên giá trị None.

## 3. Kiểu dữ liệu đang được so sánh trong longest_song; vì sao "95" > "248" là True

Hai giá trị được đem ra so sánh đều thuộc kiểu dữ liệu chuỗi (str), vì kết quả của `split(" - ")` là các chuỗi.

Python so sánh chuỗi theo thứ tự từ điển, tức so sánh từng ký tự từ trái sang phải.

Vì ký tự đầu tiên của "95" là 9, lớn hơn ký tự đầu tiên của "248" là 2, nên `"95" > "248"` trả về True.

## 4. Với "ZM001 - 95", "ZM002 - 1000" mã hiện tại chọn bài nào? Phép so sánh đúng

Mã hiện tại chọn bài `ZM001 - 95` vì khi so sánh chuỗi, `"95" > "1000"` trả về True.

Cần đổi phần thời lượng sang kiểu số nguyên bằng `int()` trước khi so sánh:

`int(current.value.split(" - ")[1]) > int(best.value.split(" - ")[1])`

Khi đó 1000 lớn hơn 95 nên bài được chọn là `ZM002 - 1000`.

## 5. Hai bài cùng số giây: giữ bài nào, vì sao

Mã giữ bài đứng trước vì sử dụng phép so sánh `>` chứ không phải `>=`.

Khi hai bài có thời lượng bằng nhau, điều kiện không đúng nên biến `best` không bị thay đổi.

## 6. Kiểm tra cần thêm để danh sách rỗng trả về None

Thêm điều kiện kiểm tra đầu hàm:

`if playlist.head is None:`
`    return None`

Như vậy, khi danh sách rỗng, hàm trả về None và không xảy ra lỗi khi truy cập `.value` hoặc `.next`.

## 7. Vì sao format_duration(185) ra 3:5; cách sửa

185 giây được chia thành 3 phút và còn dư 5 giây.

Mã cũ dùng `str(rest)` nên số 5 được chuyển thành chuỗi `"5"`, không có số 0 phía trước.

Có thể dùng định dạng `:02d` để phần giây luôn có ít nhất hai chữ số:

`return str(minutes) + ":" + f"{rest:02d}"`

Kết quả sẽ là `3:05`.

## 8. Các hàm có làm đổi danh sách không? Big-O thời gian

Ba hàm không làm thay đổi danh sách phát vì chỉ duyệt các node, đọc giá trị và tính toán, không thêm, xóa hoặc sửa node.

- `total_seconds(playlist)`: O(n) vì phải duyệt qua toàn bộ n bài hát để tính tổng.
- `longest_song(playlist)`: O(n) vì phải duyệt qua toàn bộ n bài hát để tìm bài dài nhất.
- `format_duration(seconds)`: O(1) vì chỉ thực hiện phép chia, phép lấy số dư và định dạng chuỗi.