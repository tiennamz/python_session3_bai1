'''
print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    # Khởi tạo chiếc hộp đựng tổng tiền
    total_budget = 0

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input("  Nhập mức lương (VND): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")


- lỗi trên do dang khai báo biến tiền tổng trong vòng lặp
- khiến cho mỗi khi chạy lại vòng lặp biến tổng này lại bị gán về thành 0 kjieens cho đến cuối cùng chỉ lấy đc kqua cuối cùng


'''
# Khởi tạo chiếc hộp đựng tổng tiền
total_budget = 0

print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input("  Nhập mức lương (VND): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")