#Nhận đầu vào (Input): Bạn cần tiếp nhận 2 phần thông tin:
#Một dictionary trong đó các khóa (key) là chuỗi văn bản (ví dụ: tên món hàng) và 
# các giá trị (value) là số nguyên (ví dụ: số lượng, giá tiền).
#Một số nguyên k được nhập ở ngay dòng tiếp theo. Đây sẽ là "ngưỡng" để bạn lọc dữ liệu.
#Lọc dữ liệu: Bạn phải kiểm tra từng cặp key-value trong dictionary ban đầu. 
# Bạn chỉ được phép lấy những cặp nào có phần giá trị (value) lớn hơn hẳn số k (value > k).
#Tạo và In kết quả (Output): Đưa tất cả các cặp thỏa mãn điều kiện ở bước 2 vào một 
# dictionary hoàn toàn mới, sau đó in dictionary mới này ra màn hình
def new_dict(input_dict, k):
    result={}
    for key, values in input_dict.items():
        if values>k:
            result[key]= values
    return result

input_dict= eval(input())
k= int(input())
print(new_dict(input_dict, k))
