for i in range (1,4):
    print(" --- NHẬP THÔNG TIN CHO NHÂN VIÊN SỐ", i, ": ")
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập họ tên nhân viên: ")
    department = input("Nhập phòng ban: ")

    if (employee_id.strip() == "" or employee_name.strip() == "" or department.strip() == "" ):
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Huỷ bỏ tạo hồ sơ cho nhân viên này.")
        continue
    else:
        print(f"""
        ===== PHIẾU HỒ SƠ NHÂN VIÊN =====
        Mã nhân viên : {employee_id}
        Họ và tên    : {employee_name}
        Phòng ban    : {department}
        ================================
        """)
        

print("Đã hoàn thành nhập thông tin 3 người!")