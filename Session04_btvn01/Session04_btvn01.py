salary = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
if salary >= 500000 :
    print(f"Số tiền được giảm giá: {salary * 0.1} VNĐ")
    salary = salary - (salary * 0.1)
else:
    print("Số tiền Không được giảm giá") 
print(f"Tổng tiền khách phải trả: {salary} VNĐ")