# Bài 1: Kiểm tra và tìm ngày kế tiếp, ngày trước đó

d = int(input("Nhập ngày: "))
m = int(input("Nhập tháng: "))
y = int(input("Nhập năm: "))

max_day = 31

if m == 4 or m == 6 or m == 9 or m == 11:
    max_day = 30
elif m == 2:
    if (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0):
        max_day = 29
    else:
        max_day = 28
elif m < 1 or m > 12:
    max_day = -1

if y <= 0 or max_day == -1 or d < 1 or d > max_day:
    print("Ngày tháng năm không hợp lệ!")
else:
    print(f"Ngày hiện tại : {d}/{m}/{y}")

    d_next = d + 1
    m_next = m
    y_next = y

    if d_next > max_day:
        d_next = 1
        m_next = m + 1
        if m_next > 12:
            m_next = 1
            y_next = y + 1

    d_prev = d - 1
    m_prev = m
    y_prev = y

    if d_prev < 1:
        m_prev = m - 1
        if m_prev < 1:
            m_prev = 12
            y_prev = y - 1

        if m_prev == 4 or m_prev == 6 or m_prev == 9 or m_prev == 11:
            d_prev = 30
        elif m_prev == 2:
            if (y_prev % 400 == 0) or (y_prev % 4 == 0 and y_prev % 100 != 0):
                d_prev = 29
            else:
                d_prev = 28
        else:
            d_prev = 31

    print(f"Ngày trước đó : {d_prev}/{m_prev}/{y_prev}")
    print(f"Ngày kế tiếp  : {d_next}/{m_next}/{y_next}")


# Bai 2: Tính tổng S = 1 + 1/3! + 1/5! + ... + 1/(2n−1)!
n = int(input("Nhập n: "))

S = 0.0

for k in range(1, 2 * n, 2):
    gt = 1
    for i in range(1, k + 1):
        gt *= i
    S += 1 / gt

print("Giá trị S =", S)


# Bai 3: Thao tác chuỗi
s = input("Nhập câu: ")

s = s.lower().strip()

words = s.split()
s = " ".join(words)

s = s.rstrip(". ")
s += "."

if len(s) > 0:
    s = s[0].upper() + s[1:]

print("Câu sau khi chuẩn hoá:")
print(s)
