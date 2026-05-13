#Mục tiêu chính: Đảo ngược vị trí của khóa (key) và giá trị (value) trong một dictionary.
def reverse_dict(d):
    reverse_dict={}
    for i in range(0, len(d), 2):
        key= d[i]
        value= d[i+1]

        reverse_dict[value]= key
    return reverse_dict

d= input().split()
print(reverse_dict(d))
