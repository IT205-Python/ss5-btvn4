# (1) Phân tích và thiết kế giải pháp
# Input
# Người dùng nhập:
# Số lượng chi nhánh
# Số học viên đi học của từng lớp
# Mỗi chi nhánh có cố định:
# 2 lớp học
# Kiểu dữ liệu:
# int
# Output
# Sau khi nhập hợp lệ, hệ thống in trạng thái từng lớp:
# Lớp học ổn định
# Lớp cần được nhắc nhở theo dõi
# Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.
# Đề xuất giải pháp
# Dùng vòng lặp ngoài để duyệt chi nhánh:
# for branch_index in range(1, branch_count + 1):
# Dùng vòng lặp trong để duyệt 2 lớp:
# for class_index in range(1, class_count + 1):
# Dùng while True để bắt nhập lại nếu số học viên âm.

# Số lớp học cố định trong mỗi chi nhánh
class_count = 2

# Nhập số lượng chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))

# Duyệt từng chi nhánh
for branch_index in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch_index}:")

    # Duyệt từng lớp trong chi nhánh
    for class_index in range(1, class_count + 1):

        # Bắt nhập lại nếu số học viên âm
        while True:
            student_count = int(
                input(f"Nhập số học viên đi học của lớp {class_index}: ")
            )

            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break

        # Trường hợp lớp vắng toàn bộ
        if student_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        # Đánh giá trạng thái lớp học
        if student_count >= 20:
            print(
                f"Chi nhánh {branch_index} - Lớp {class_index}: "
                "Lớp học ổn định"
            )
        else:
            print(
                f"Chi nhánh {branch_index} - Lớp {class_index}: "
                "Lớp cần được nhắc nhở theo dõi"
            )