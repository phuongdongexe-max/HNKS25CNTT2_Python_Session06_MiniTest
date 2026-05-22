# Câu 1:
print("Nhập đơn giá và số lương sản phẩm bạn muốn mua")

cost = int(input("Nhập đơn giá của sản phẩm: "))
quantity = int(input("Nhập số lương bạn muốn mua của sản phẩm trên: "))

paid = cost * quantity

if paid >= 1000000:
    paid = paid * 0.9

print(f"Số tiền bạn cần phải trả là: {paid}")


# Câu 2:
count = 0
password = ""

while password != "123456":
    password = input("Nhập mật khẩu để đăng nhập: ")
    if password != "123456":
        print("Mật khẩu sai, vui lòng nhập lại!")
        count = count + 1
    else:
        print("Đăng nhập thành công!")
    if count == 3:
        print("Tài khoản đã bị khóa!")
        break
    
# Câu 3:
t_product = 0
count_contain = 0
check = True

while check == True:
    products = int(input(f"Nhập số lượng sản phẩm cho thùng hàng: "))
    if products < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif products >= 0:
        t_product = t_product + products
        count_contain = count_contain + 1
    else:
        print("Đã nhập xong số lượng sản phẩm")
        print("Đang đếm số lượng sản phẩm...")
        check == False
    break

print(f"Tổng số thùng hàng hợp lệ là: {count_contain}")
print(f"Tổng số lượng sản phẩm trong kho là: {t_product}")