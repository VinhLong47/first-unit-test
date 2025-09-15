# Task: nhap 1 so nguyen 4 so tao so lon nhat cua bon chu so (VD: 2034 -> 4320)
# Công thức tách các chữ số:
# Giả sử bạn có số N:
# Hàng đơn vị: N % 10
# Ví dụ: 1234 % 10 = 4
# Hàng chục: (N / 10) % 10
# Ví dụ: (1234 / 10) % 10 = 123 % 10 = 3
# Hàng trăm: (N / 100) % 10
# Ví dụ: (1234 / 100) % 10 = 12 % 10 = 2
# Hàng nghìn: (N / 1000) % 10
# Ví dụ: (1234 / 1000) % 10 = 1 % 10 = 1
def sort_num(n):
    a = (n // 1000) % 10
    b = (n // 100) % 10
    c = (n // 10) % 10
    d = n % 10
    num_list_split = [a, b, c, d]
    sorted_list = sorted(num_list_split, reverse=True)
    # https://www.geeksforgeeks.org/python/python-convert-a-list-of-multiple-integers-into-a-single-integer/
    # result = int("".join(map(str, sorted_list)))
    result = 0
    for num in sorted_list:
        result = result * 10 + num
    return result


number = 1040
print(f"Original number: {number}")

sorted_result = sort_num(number)
print(f"Sorted number: {sorted_result}")
