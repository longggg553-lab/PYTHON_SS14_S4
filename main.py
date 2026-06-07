student_records = [
    {"student_id": "SV001", "name": "Nguyễn Văn A", "math": 8.5, "physics": 7.0, "chemistry": 9.0},
    {"student_id": "SV002", "name": "Trần Thị B", "math": 4.0, "physics": 5.5, "chemistry": 5.0},
    {"student_id": "SV003", "name": "Lê Văn C", "math": 9.5, "physics": 9.0, "chemistry": 8.5}
]
def calculate_average(student):
    return round((student["math"] + student["physics"] + student["chemistry"])/3, 2)
def find_student_by_id(records, student_id):
    for idx, student in enumerate(records):
        if student["student_id"] == student_id:
            return idx
    return None
def validate_score_input(prompt):
    while True:
        val = input(prompt).strip()
        try:
            score = float(val)
            if 0 <= score <= 10:
                return score
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, s in enumerate(records, 1):
        avg = calculate_average(s)
        if avg >= 8.0:
            rank = "Giỏi"
        elif avg >= 6.5:
            rank = "Khá"
        elif avg >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(f"{i}. [{s['student_id']}] {s['name']} | Toán: {s['math']} | Lý: {s['physics']} | Hóa: {s['chemistry']} | ĐTB: {avg:.2f} - {rank}")
    print("---------------------------")
def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    idx = find_student_by_id(records, student_id)
    if idx is None:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return
    student = records[idx]
    print("Chọn môn học cập nhật: 1-Toán, 2-Lý, 3-Hóa")
    while True:
        choice = input("Môn học: ").strip()
        if choice in {"1","2","3"}:
            break
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1, 2 hoặc 3.")
    new_score = validate_score_input("Nhập điểm mới: ")
    if choice=="1":
        student["math"]=new_score
        subject="Toán"
    elif choice=="2":
        student["physics"]=new_score
        subject="Lý"
    else:
        student["chemistry"]=new_score
        subject="Hóa"
    print(f">> Đã cập nhật điểm {subject} của sinh viên '{student['name']}' thành {new_score}.")
def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    total = len(records)
    passed = sum(1 for s in records if calculate_average(s) >= 5.0)
    failed = total - passed
    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {passed/total*100:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {failed/total*100:.2f}%)")
    print("----------------------")
def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    top_student = max(records, key=lambda s: calculate_average(s))
    avg = calculate_average(top_student)
    print("\n--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {top_student['name']} (Mã: {top_student['student_id']})")
    print(f" Điểm Trung Bình: {avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("--------------------------")
def display_menu():
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    while True:
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice in {"1","2","3","4","5"}:
            return int(choice)
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
while True:
    option = display_menu()
    if option==1:
        display_grades(student_records)
    elif option==2:
        update_student_score(student_records)
    elif option==3:
        generate_report(student_records)
    elif option==4:
        find_valedictorian(student_records)
    elif option==5:
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break