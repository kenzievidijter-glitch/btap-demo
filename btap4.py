#Nhận đầu vào: Đọc một tuple chứa các số nguyên.
#Tách dữ liệu: Lọc ra các số chẵn để gộp thành một tuple mới, 
# và lọc các số lẻ để gộp thành một tuple thứ hai.
#Giữ nguyên thứ tự: Đây là yêu cầu rất quan trọng. Các số trong tuple mới phải xuất 
# hiện theo đúng thứ tự trước - sau như cách chúng đứng trong tuple ban đầu.
#In kết quả: In hai tuple mới vừa tạo ra màn hình, 
# mỗi tuple bắt buộc phải nằm trên một dòng riêng biệt.
def separate_even_odd(tuple_input):
    even_list= []
    odd_list = []
    for num in tuple_input:
        if num%2==0:
            even_list.append(num)
        else:
            odd_list.append(num)
    even_tuple = tuple(even_list)
    odd_tuple = tuple(odd_list)
    return even_tuple, odd_tuple

assert separate_even_odd((1, 2, 3, 4, 5, 6)) == ((2, 4, 6), (1, 3, 5))
assert separate_even_odd((10, 15, 20, 25, 30)) == ((10, 20, 30), (15, 25))
assert separate_even_odd((0, 1, 2, 3, 4)) == ((0, 2, 4), (1, 3))

print("All test cases passed!")
