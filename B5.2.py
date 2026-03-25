
# Bài 1: Số chia hết cho 3
# Viết Generator Expression tạo các số chia hết cho 3 từ 0 đến 15
gen = (x for x in range(16) if x % 3 == 0)
print(list(gen)) 


# Bài 2: Dùng next()
# Sử dụng next() để lấy 2 giá trị đầu tiên từ generator ở Bài 1
gen = (x for x in range(16) if x % 3 == 0)

first = next(gen)    # 0
second = next(gen)   # 3
print(f"first = {first}")
print(f"second = {second}")


# Bài tập tổng hợp 01: matplotlib
# Cài đặt thư viện matplotlib và vẽ một đồ thị đơn giản
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y, marker='o')
plt.title("Đồ thị đơn giản")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()


# Bài tập tổng hợp 02: List Comprehension
# Dùng List Comprehension tạo danh sách các số từ 1 đến 100 chia hết cho cả 3 và 5
result = [x for x in range(1, 101) if x % 3 == 0 and x % 5 == 0]
print(result)  # [15, 30, 45, 60, 75, 90]

# Bài tập tổng hợp 03: Generator + next()
# Dùng Generator Expression tạo các số nguyên tố từ 1 đến 20
# và in từng số bằng next()
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

prime_gen = (x for x in range(1, 21) if is_prime(x))

print("Các số nguyên tố từ 1 đến 20:")
for _ in range(8): 
    print(next(prime_gen))
