arr = []
while True:
    n_str = input("Xin hãy nhập số tự nhiên (nhập 'thoat' để dừng): ")
    if n_str.lower() == 'thoat':
        break
    try:
        n = int(n_str)
        if n > 0:
            arr.append(n)
        else:
            print("Giá trị không hợp lệ xin hãy nhập lại")
    except ValueError:
        print("Giá trị không hợp lệ xin hãy nhập lại")

o = 0
for i in arr:
    if i % 2 != 0:
        print(f"Số '{i}' là số lẻ")
        o += 1
print(f"Tổng có các số lẻ là: {o}")

for j in arr:
    if j <= 1:
        print(f"{j} không phải số nguyên tố")
    elif j == 2:
        print(f"{j} là số nguyên tố")
    else:
        is_prime = True
        for a in range(2, int(j**0.5) + 1):
            if j % a == 0:
                is_prime = False
                break
        if is_prime:
            print(f"{j} là số nguyên tố")
        else:
            print(f"{j} không phải số nguyên tố")