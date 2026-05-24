# Input: Cho phép người dùng nhập Số lượng chi nhánh, số lớp học của từng chi nhánh
# và số học viên của từng lớp 
# Output: Đưa ra được tổng số học viên của từng chi nhánh, chi nhánh có tổng số học 
# viên cao nhất, lọc ra các danh sách có sĩ số dưới 10 học viên. Nếu không có lớp 
# nào dưới 10 học viên thì in thông báo [KHÔNG CÓ LỚP NÀO DƯỚI 10 THÀNH VIÊN]
#
# Bảng dữ liệu:        | Kiểu dữ liệu | 
# Số lượng chi nhánh   | int          |
# Số lớp 1 chi nhánh   | int          |
# Số học viên từng lớp | int          | 
#
# Mô tả luồng:
# - Khi bắt đầu chạy chương trình: đưa ra trang MENU: Nếu người dùng nhập các lựa chọn khác với
# MENU đưa ra thì đưa ra thông báo và bắt người dùng nhập lại
# - Chức năng 1:
#   + Cho người dùng nhập dữ liệu với các thông tin sau:
#       1. Số lượng chi nhánh: Nếu người dùng nhập số âm hoặc bằng 0 thì thoát ra MENU chính
#       2. Số lớp học của từng chi nhánh: 
#           + Nếu người dùng nhập số âm hoặc bằng 0 bắt người dùng nhập đến khi nào dương
#       3. Số học viên của từng lớp:
#           + Nếu người dùng nhập số âm hoặc bằng 0 bắt người dùng nhập lại
#           + Nếu số lượng học sinh dưới 10 học viên cần lưu vào 1 biến đếm để thống kê
#           + Tạo ra 1 biến để tính tổng số học viên của 1 chi nhánh 
# => Sau khi người dùng nhập hệ thống xử lý và đưa ra được:
#   1. Tổng số học viên của từng chi nhánh
#   2. Chi nhánh có tổng số học viên cao nhất
#   3. Danh sách các lớp có sĩ số dưới 10 học viên -> Nếu không có lớp nào dưới 10 học viên 
# thì đưa ra thông báo 
# 
# - Chức năng 2:
#   + Cần đưa ra được cách nhập dữ liệu và kiểu dữ liệu chuẩn cho mỗi đầu vào của hệ thống
#   + Quy tắc thông kê
# 
# - Chức năng 3: Khi người dùng chọn chức năng 3 cần hiển thị thông báo [THOÁT CHƯƠNG TRÌNH] 
# và dừng chương trình ngay lập tức
choice = ""
branch = 0
class_branch = 0
total_student_a_branch = 0
max = 0
save = 0
while True:
    print("""
        ----------------- MENU ----------------
        1. Nhập dữ liệu và xem báo cáo thống kê
        2. Xem hướng dẫn sử dụng
        3. Thoát chương trình
        ---------------------------------------
    """)
    while True:
        choice = int(input("Mời bạn nhập lựa chọn"))

        match choice:
            case 1:
                branch = int(input("Hãy nhập số lượng chi nhánh: "))
                if branch <= 0:
                    print("Số lượng chi nhánh không hợp lệ!!!")
                    break
                    
                for i in range(1, branch + 1): # Quét số chi nhánh
                    while True:
                        class_branch = int(input(f"Hãy nhập số lượng lớp học - Chi nhánh{i}: "))
                        if class_branch <= 0:
                            print("Vui lòng nhập số dương!!!")
                            continue
                        else:
                            for j in range(1, class_branch + 1): # Quét số lớp 1 chi nhánh
                                while True:
                                    number_student = int(input(f"Hãy nhập số học viên lớp {j} - Chi nhánh {i+1}: "))
                                    if number_student <= 0:
                                        print("Vui lòng nhập số dương!!!")
                                        continue
                                    total_student_a_branch += number_student
                                    break

                        print(f"Tổng số học viên của chi nhánh {i}: {total_student_a_branch}")
                        if max < total_student_a_branch:
                            max = total_student_a_branch
                            save = i
                print(f"Chi nhánh có số học viên nhiều nhất là: Chi nhánh {save}")

            case 2:
                print("""
                    ===== HƯỚNG DẪN SỬ DỤNG =====

                    1. Chọn chức năng 1 để nhập dữ liệu thống kê học viên.

                    2. Khi nhập dữ liệu:
                    - Nhập số lượng chi nhánh: số nguyên
                    - Nhập số lớp của từng chi nhánh: số nguyên
                    - Nhập số học viên của từng lớp: số nguyên

                    3. Quy tắc dữ liệu:
                    - Số học viên không được âm
                    - Nếu nhập âm, hệ thống sẽ yêu cầu nhập lại
                    - Hệ thống sẽ tự thống kê:
                        + Tổng học viên từng chi nhánh
                        + Chi nhánh đông học viên nhất
                        + Các lớp dưới 10 học viên

                    4. Nếu không có lớp nào dưới 10 học viên:
                    - Hệ thống sẽ thông báo:
                        "Không có lớp nào dưới 10 học viên"

                    5. Chọn chức năng 3 để thoát chương trình.

                    ==============================
                """)
            case 3:
                print("Kết thúc chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn (1->3)")