#Nhận đầu vào: Một danh sách (list) các số nguyên.
#Tìm phần tử phổ biến nhất: Đếm số lần xuất hiện của từng số và tìm ra số 
# xuất hiện nhiều lần nhất.
#Xử lý điều kiện ưu tiên (Điểm khác biệt): Nếu có nhiều số cùng có số lần xuất hiện cao nhất, 
# bạn phải chọn in ra số có giá trị nhỏ nhất (chứ không phải số xuất hiện đầu tiên 
# trong mảng như bài trước).
def new_dict(input_dict):
    counts= {}
    for num in input_dict:
        if num in counts:
            counts[num] +=1
        else:
            counts[num] =1
    max_counts= max(counts.values())
    result= []
    for key, values in counts.items():
        if values== max_counts:
            result.append(key)
    return min(result)

assert new_dict([1, 2, 3, 2, 4, 1])== 1
assert new_dict([5, 5, 5, 1, 1, 1])== 1
assert new_dict([1, 2, 3, 4, 5])== 1

print("All test cases passed!")
