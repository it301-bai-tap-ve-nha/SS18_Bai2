# Phân tích và thiết kế: lô thuốc Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô theo hạn dùng | Lựa chọn "1" (str); đọc bản chép list lots | Từng dòng dạng `<mã> \| <tên> \| <hạn>`, hạn sớm trước, cùng hạn xếp theo mã lô tăng dần | Kho trống (Bẫy 4): `Kho trống`. Cùng hạn (Bẫy 3): mã nhỏ đứng trước. 3.001 lô gần xếp xong (Bẫy 5): Insertion sort trên bản chép hoàn tất dưới 1 giây, không sửa lots gốc. |
| 2. Nhập lô mới | Lựa chọn "2" (str); mã lô (str), tên thuốc (str), hạn dùng (str) | `Đã nhập lô <MÃ>` (mã đã bỏ khoảng trắng và viết hoa, thêm vào cuối kho) | Mã rỗng: `Lỗi: Mã lô không được để trống`. Mã trùng/viết thường như l02 trùng L02 (Bẫy 2): `Lỗi: Mã lô đã có: L02`. Tên thuốc rỗng: `Lỗi: Tên thuốc không được để trống`. Ngày sai dạng như 2027-1-10, 10/01/2027, tháng 13, ngày 32, năm 2019, chữ, chuỗi rỗng (Bẫy 1): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`. Lỗi không làm đổi kho. |
| 3. Xuất lô hết hạn trước | Lựa chọn "3" (str); sửa trực tiếp list lots | `Xuất lô <mã> (<tên>, hạn <hạn>)` và xóa lô đó khỏi kho | Kho trống (Bẫy 4): `Lỗi: Kho trống`. Hai lô cùng hạn (Bẫy 3): xuất lô có mã nhỏ hơn trước. |
| 4. Lô đã hết hạn tính đến ngày | Lựa chọn "4" (str); ngày kiểm tra (str) | Từng dòng lô có hạn dùng nhỏ hơn hẳn ngày kiểm tra, xếp tăng dần theo hạn dùng (cùng hạn theo mã) | Ngày sai dạng (Bẫy 1): `Lỗi: Ngày phải có dạng YYYY-MM-DD hợp lệ`. Lô hết hạn đúng ngày kiểm tra (Bẫy 4): chưa tính là hết hạn. Không có lô nào thỏa: `Không có lô hết hạn`. |
| 5. Thoát | Lựa chọn "5" (str) | `Còn <số> lô trong kho. Tạm biệt!` và kết thúc vòng lặp | Nhập lựa chọn khác 1-5 hoặc nhập chữ: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu. |

## 2. Luồng chương trình

```text
Khởi tạo lots = make_lots()
Lặp vô hạn:
    Gọi show_menu()
    Đọc choice = input("Chọn chức năng (1-5): ").strip()
    Xét choice:
        Trường hợp "1":
            Nếu lots rỗng -> in "Kho trống"
            Ngược lại -> gọi show_lots(sort_by_expiry(lots))
        Trường hợp "2":
            Đọc code, drug, date_text
            Trong khối try:
                added_code = add_lot(lots, code, drug, date_text)
                In "Đã nhập lô " + added_code
            Bắt ValueError as error:
                In "Lỗi: " + error
        Trường hợp "3":
            Trong khối try:
                lot = next_to_sell(lots)
                In "Xuất lô <mã> (<tên>, hạn <hạn>)"
            Bắt ValueError as error:
                In "Lỗi: " + error
        Trường hợp "4":
            Đọc today_text
            Trong khối try:
                expired_lots = expired(lots, today_text)
                Nếu expired_lots rỗng -> in "Không có lô hết hạn"
                Ngược lại -> gọi show_lots(expired_lots)
            Bắt ValueError as error:
                In "Lỗi: " + error
        Trường hợp "5":
            In "Còn <len(lots)> lô trong kho. Tạm biệt!"
            Thoát vòng lặp
        Mặc định:
            In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."