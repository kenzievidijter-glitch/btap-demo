#Nhận đầu vào: Đọc một chuỗi hoặc số gồm đúng 4 chữ số. 
# (Mẹo: Nhận dưới dạng chuỗi String sẽ dễ xử lý từng chữ số hơn).
#Biến đổi từng chữ số (Mã hóa bước 1): Tách từng chữ số ra, cộng thêm 7, 
# sau đó lấy phần dư cho 10 (phép tính chia lấy dư %).
#Đổi chỗ (Mã hóa bước 2): * Đổi vị trí của chữ số thứ 1 và chữ số thứ 3.
#Đổi vị trí của chữ số thứ 2 và chữ số thứ 4.
#In kết quả: Ghép 4 chữ số mới lại và in ra. Lưu ý đặc biệt: Nếu chữ số đầu tiên sau khi 
#ghép là số 0 (ví dụ 0189), bạn phải in nguyên số 0 đó ra, không được rút gọn thành 189.
def ma_hoa(chuoi_so):
    result=[]
    for num in chuoi_so:
        num= (int(num)+7)%10
        result.append(num)
    result[0], result[2]= result[2], result[0]
    result[1], result[3]= result[3], result[1]
    a= str(result[0])
    b= str(result[1])
    c= str(result[2])
    d= str(result[3])
    return a+b+c+d

assert ma_hoa("1234")== "0189"
assert ma_hoa("0000")== "7777"

print("All test cases passed!")
