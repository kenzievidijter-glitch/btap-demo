#Bạn cần viết code để duyệt qua một chuỗi ký tự, đếm số lượng các ký tự 
#giống nhau đứng liền kề và viết tắt lại dưới dạng: [Số lượng] + [Ký tự].
#Ví dụ của đề bài: Nếu đầu vào là chuỗi AAABBB (có 3 chữ A liên tiếp và 3 chữ B liên tiếp), 
#thì chương trình của bạn phải in ra kết quả là 3A3B
def duyet_chuoi(s):
    if not s:
        return ""
    result = ""
    count= 1
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            count+=1
        else:
            result += str(count) + s[i-1]
            count=1
    result += str(count)+ s[-1]
    return result

assert duyet_chuoi("AAABBB") == "3A3B"
assert duyet_chuoi("AABCC") == "2A1B2C"
assert duyet_chuoi("XYZ") == "1X1Y1Z"
print("All test cases passed!")