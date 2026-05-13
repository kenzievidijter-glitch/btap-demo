#Đầu vào (Input)
#Chương trình nhận vào 3 số nguyên đại diện cho Ngày, Tháng và Năm.
#Các yêu cầu xử lý và Đầu ra (Output)
#Bước 1: Kiểm tra tính hợp lệ của ngày. Bạn phải kiểm 
# tra xem ngày được nhập có thực sự tồn tại trên lịch hay không 
# (ví dụ: tháng 2 không thể có ngày 30, hoặc tháng 4 không thể có ngày 31).
#Bước 2: Xử lý kết quả kiểm tra. Nếu ngày KHÔNG hợp lệ: 
# Chương trình in ra đúng chuỗi ký tự Invalid Date.
#Nếu ngày hợp lệ: Chương trình phải tính toán ra ngày tiếp theo (ngày của hôm sau) 
# và in kết quả ra theo định dạng D/M/Y (Ngày/Tháng/Năm).

def is_leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    return False

# Hàm lấy số ngày tối đa của tháng
def get_days_in_month(month, year):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        if is_leap_year(year):
            return 29
        else:
            return 28
    else:
        return 0 

#Phần xử lý chính
def main():
    try:
        day, month, year = map(int, input().split())
    except ValueError:
        # Xử lý trường hợp nhập linh tinh không phải số
        print("Invalid Date")
        return

    # KIỂM TRA HỢP LỆ (Bước 3)
    max_days = get_days_in_month(month, year)
    if year < 1 or month < 1 or month > 12 or day < 1 or day > max_days:
        print("Invalid Date")
        return # Dừng chương trình luôn

    # TÍNH NGÀY TIẾP THEO (Bước 4)
    day += 1 
    if day > max_days: # Tràn ngày
        day = 1
        month += 1
        if month > 12: # Tràn tháng -> Sang năm mới
            month = 1
            year += 1
    print(f"{day}/{month}/{year}")

if __name__ == "__main__":
    main()