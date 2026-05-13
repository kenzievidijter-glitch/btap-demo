#Nhận đầu vào: Đọc dữ liệu từ hai dòng riêng biệt. 
# Mỗi dòng chứa một danh sách các số nguyên.
#Tìm phần tử chung: So sánh hai danh sách này để tìm ra những số nào 
# xuất hiện ở cả hai danh sách.
#Loại bỏ trùng lặp: Đảm bảo rằng trong danh sách kết quả, mỗi số 
# chung chỉ được liệt kê một lần duy nhất (ngay cả khi nó xuất hiện nhiều lần 
# ở cả hai danh sách ban đầu).
#In kết quả: Xuất ra màn hình một danh sách (list) mới chứa các phần tử chung đã được lọc 
# trùng đó.
def tim_phan_tu_chung(list1, list2):
    set1= set(list1)
    set2= set(list2)
    set3= []
    for i in set1:
        if i in set2:
            set3.append(i)
    return set3

assert tim_phan_tu_chung([1, 2, 3, 4], [3, 4, 5, 6]) == [3, 4]
assert tim_phan_tu_chung([1, 1, 2, 3], [2, 2, 3, 4]) == [2, 3]
assert tim_phan_tu_chung([1, 2, 3], [4, 5, 6]) == []

print("All test cases passed!")
