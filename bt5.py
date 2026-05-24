tong = 0
coun = 0
tile = 0

for i in range (1,3):
    hoadon = int(input(f"nhập gí trị hóa đơn  : "))
    tong += hoadon
    if hoadon >= 1000000:
        coun += 1
        tile  = coun / i
    dk = input("có muốn nhập tiếp không (c/k)")

    if dk =="k":
        break
    if dk == "c":
        continue
    
print(f"tong so hoa don da su ly là : {i}")
print(f"tong doanh thu ngay hom nay la : {tong}")
print(f"so hoa don lon la : {coun}")
print(f"ti le hoa don lon la : {tile}")