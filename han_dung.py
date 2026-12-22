"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity: hết hạn trước, xuất trước."""


def make_lots():
    """Có sẵn. Dữ liệu mẫu: list các lô [mã lô, tên thuốc, hạn dùng YYYY-MM-DD] theo thứ tự nhập kho."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"], ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"], ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    """Ngày dạng YYYY-MM-DD, năm 2020-2040, tháng 01-12, ngày 01-31; trả chuỗi đã bỏ khoảng trắng; sai thì ValueError."""
    # Bỏ khoảng trắng hai đầu và kiểm tra cấu trúc YYYY-MM-DD.
    cleaned_date = text.strip() if isinstance(text, str) else ""
    if len(cleaned_date) != 10 or cleaned_date[4] != "-" or cleaned_date[7] != "-":
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    year_text = cleaned_date[0:4]
    month_text = cleaned_date[5:7]
    day_text = cleaned_date[8:10]
    if not (year_text.isascii() and year_text.isdigit()
            and month_text.isascii() and month_text.isdigit()
            and day_text.isascii() and day_text.isdigit()):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    year = int(year_text)
    month = int(month_text)
    day = int(day_text)
    # Kiểm tra miền giá trị hợp lệ của năm, tháng và ngày.
    if not (2020 <= year <= 2040 and 1 <= month <= 12 and 1 <= day <= 31):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")
    return cleaned_date


def add_lot(lots, code, drug, date_text):
    """Nhập lô mới vào cuối; mã lô viết hoa, không trùng; trả mã lô."""
    # Chuẩn hóa mã lô và kiểm tra không rỗng, không trùng.
    lot_code = code.strip().upper()
    if not lot_code:
        raise ValueError("Mã lô không được để trống")
    for lot in lots:
        if lot[0].strip().upper() == lot_code:
            raise ValueError(f"Mã lô đã có: {lot_code}")
    # Chuẩn hóa tên thuốc và kiểm tra ngày hết hạn trước khi thêm vào kho.
    drug_name = drug.strip()
    if not drug_name:
        raise ValueError("Tên thuốc không được để trống")
    expiry_date = check_date(date_text)
    lots.append([lot_code, drug_name, expiry_date])
    return lot_code


def sort_by_expiry(lots):
    """List MỚI các lô xếp hạn dùng tăng dần, cùng hạn thì theo mã lô; Insertion sort, không sửa lots."""
    # Tạo bản chép độc lập để không làm thay đổi danh sách gốc trong kho.
    copied_lots = [lot[:] for lot in lots]
    # Insertion sort theo khóa (hạn dùng, mã lô).
    for index in range(1, len(copied_lots)):
        current_lot = copied_lots[index]
        current_key = (current_lot[2], current_lot[0])
        position = index - 1
        while position >= 0 and (copied_lots[position][2], copied_lots[position][0]) > current_key:
            copied_lots[position + 1] = copied_lots[position]
            position -= 1
        copied_lots[position + 1] = current_lot
    return copied_lots


def next_to_sell(lots):
    """Lấy ra lô có hạn dùng sớm nhất (cùng hạn: mã nhỏ hơn) để bán trước; trả lô đó."""
    if not lots:
        raise ValueError("Kho trống")
    # Tìm vị trí lô có (hạn dùng, mã lô) nhỏ nhất rồi lấy ra khỏi kho.
    earliest_index = 0
    for index in range(1, len(lots)):
        current_key = (lots[index][2], lots[index][0])
        earliest_key = (lots[earliest_index][2], lots[earliest_index][0])
        if current_key < earliest_key:
            earliest_index = index
    return lots.pop(earliest_index)


def expired(lots, today_text):
    """Các lô có hạn dùng TRƯỚC ngày today, xếp theo hạn dùng."""
    today = check_date(today_text)
    # Chỉ lấy lô có hạn dùng sớm hơn hẳn ngày kiểm tra (bằng ngày chưa tính hết hạn).
    expired_lots = [lot[:] for lot in lots if lot[2] < today]
    return sort_by_expiry(expired_lots)