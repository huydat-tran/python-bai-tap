n = int(input("Nhap so nguyen duong n: "))

s = str(n)

if s == s[::-1]:
    print("Day la so doi xung")
else:
    print("Day khong phai la so doi xung")