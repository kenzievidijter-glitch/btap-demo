#Nhận đầu vào: Một dãy/danh sách các số nguyên.
#Tìm phần tử phổ biến nhất: Đếm số lần xuất hiện của từng số trong dãy và 
# tìm ra số có tần suất xuất hiện nhiều nhất.
#Xử lý điều kiện ưu tiên (rất quan trọng): Nếu có hai hoặc nhiều 
# số có cùng số lần xuất hiện cao nhất, bạn phải chọn in ra số xuất hiện trước 
# (nằm ở vị trí sớm hơn) trong dãy số ban đầu
def find_most_frequency_number(numbers):
    counts={}
    for num in numbers:
        if num in counts:
            counts[num] +=1
        else:
            counts[num] =1
    
    max_count= max(counts.values())
    for num in numbers:
        if counts[num] ==max_count:
            return num
            break
        

assert find_most_frequency_number([1, 2, 3, 2, 4]) == 2
assert find_most_frequency_number([5, 5, 6, 6, 7]) == 5
assert find_most_frequency_number([8, 9, 8, 10, 9]) == 8
assert find_most_frequency_number([1, 1, 2, 2, 3]) == 1
assert find_most_frequency_number([4, 4, 4, 5, 5]) == 4

print("All test cases passed!")
