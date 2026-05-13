#Nhập vào danh sách số nguyên, kiểm tra xem chúng có đối xứng(palindrome) hay không.
def is_palindrome(lst):
    if lst == lst[::-1]:
        return "YES"
    else:
        return "NO"
    
assert is_palindrome([1, 2, 3, 2, 1]) == "YES"
assert is_palindrome([1, 2, 3, 4, 5]) == "NO"
assert is_palindrome([1, 2, 2, 1]) == "YES"

print("All test cases passed!")
