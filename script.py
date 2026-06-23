class TutoringClass:
    def __init__(self,id,class_name,teacher_name,tuition_fee,student_count,operating_cost ):
        self.id = id
        self.class_name = class_name
        self.teacher_name = teacher_name
        self.tuition_fee = tuition_fee
        self.student_count = student_count
        self.operating_cost = operating_cost
        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        self.total_revenue = (self.tuition_fee * self.student_count) - self.operating_cost
    def classify_revenue(self):
        if self.total_revenue < 0:
            self.revenue_type = "Lỗ"
        elif self.total_revenue < 10000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue <30000000:
            self.revenue_type = "Ổn định"
        else:
            self.revenue_type = "Tốt"

class TutoringClassManager:
    def __init__(self):
        self.classes = []
    def add_class(self):
        try:
            input_id = input("Nhập mã lớp học: ").strip().upper()
            if input_id == "":
                print("mã lớp học không được rỗng")
                return
            for item in self.classes:
                if item.id == input_id:
                    print("Mã lớp học không được trùng")
                    return
            input_name_class = input("Nhập tên lớp học: ").strip()
            if input_name_class == "":
                print("Tên lớp học không được rỗng")
                return
            input_teacher_name = input("Nhập tên giáo viên: ").strip()
            if input_teacher_name == "":
                print("Tên giáo viên không được rỗng")
                return
            input_fee = float(input("Nhập học phí mỗi học viên: "))
            if input_fee < 0:
                print("Học phí mỗi học viên phải lớn hơn hoặc bằng 0")
                return
            input_student_count = int(input("Nhập số lượng học viên: "))
            if input_student_count < 0 or input_student_count >=100:
                print("Số lượng học viên phải là số nguyên từ 0 đến 100")
                return
            input_operating_cost = float(input("Nhập chi phí vận hành lớp: "))
            if input_operating_cost <0:
                print("Chi phí vận hành lớp phải lớn hơn hoặc bằng 0")
                return
            new_class = TutoringClass(
                input_id,
                input_name_class,
                input_teacher_name,
                input_fee,
                input_student_count,
                input_operating_cost
            )
            self.classes.append(new_class)
            print("Thêm lớp học thành công")
        except ValueError:
            print("Lỗi kiểu dữ liệu nhập vào")
    def show_all(self):
        if self.classes == []:
            print("Danh sách lớp học đang rỗng!")
            return
        print("Danh sách lớp học")
        print(f"{'Mã lớp học':<10} | {'Tên lớp học':<15} | {'Tên giáo viên':<15} | {'Học phí mỗi học viên':<20} | {'Số lượng học viên':<17} | {'Chi phí vận hành':<17} | {'Doanh thu lớp':<17} | {'Phân loại doanh thu':<17}")
        for item in self.classes:
            print(f"{item.id:<10} | {item.class_name:<15} | {item.teacher_name:<15} | {item.tuition_fee:<20} | {item.student_count:<17} | {item.operating_cost:<17} | {item.total_revenue:<17} | {item.revenue_type:<17}")
            print("="*150)
    def update_class(self):
        try:
            check = False
            input_id_update = input("Nhập mã lớp học cần cập nhật: ").strip().upper()
            if input_id_update == "":
                print("Mã lớp học không được rỗng")
                return
            for item in self.classes:
                if input_id_update == item.id:
                    check = True
                    new_fee = float(input("Nhập học phí mới: "))
                    if new_fee < 0:
                        print("Học phí mỗi học viên phải lớn hơn hoặc bằng 0")
                        return
                    
                    new_student_count = int(input("Nhập số lượng học viên mới: "))
                    if new_student_count < 0 or new_student_count >100:
                        print("Số lượng học viên phải là số nguyên từ 0 đến 100")
                        return
                    new_operating_cost = float(input("Nhập chi phí vận hành lớp mới: "))
                    if new_operating_cost < 0:
                        print("Chi phí vận hành phải hơn lơn hoặc bằng 0")
                        return
                    item.tuition_fee = new_fee
                    item.student_count = new_student_count
                    item.operating_cost = new_operating_cost

                    item.calculate_revenue()
                    item.classify_revenue()

                    print("Cập nhật lớp thành công")

            if check == False:
                print("Không tìm thấy mã lớp học")
        except ValueError:
            print("Lỗi kiểu dữ liệu nhập vào")
    def delete_class(self):
        check = False
        input_id_del = input("Nhập mã lớp cần xóa: ").strip().upper()
        if input_id_del == "":
            print("Mã không được rõng")
            return
        for item in self.classes:
            if input_id_del == item.id:
                check = True
                choice = input("Bạn có chắc muốn xóa lớp học này không?(Y/N): ").strip().upper()
                if choice == "Y":
                    self.classes.remove(item)
                    print("Xóa lớp học thành công")
                    return
                if choice == "N":
                    print("Đã hủy thao tác xóa")
                    break
                else:
                    print("Lựa chọn không hợp lệ")
        if check == False:
            print("Không tìm thấy lớp học cần xóa!")
    def search_class(self):
        if self.classes == []:
            print("Danh sách lớp trống")
            return
        print("Tìm kiếm lớp học")
        print("1. Tìm kiếm theo tên lớp học")
        print("2. Tìm kiếm theo tên giáo viên")
        choice = input("Mời chọn cách tìm: ").strip()
        if choice == "1":
            input_search_name = input("Nhập tên lớp học cần tìm: ").upper()
            if input_search_name == "":
                print("Không được để trống tên lớp")
                return
            for item in self.classes:
                if input_search_name in item.class_name.upper():
                    print("Danh sách lớp học")
                    print(f"{item.id} | {item.class_name} | {item.teacher_name} | {item.tuition_fee} | {item.student_count} | {item.operating_cost} | {item.total_revenue} | {item.revenue_type}")
        elif choice == "2":
            input_teacher_search = input("Nhập tên giáo viên cần tìm: ").strip().lower()
            if input_teacher_search =="":
                print("Không được để trống tên giáo viên")
            for item in self.classes:
                if input_teacher_search in item.teacher_name.lower():
                    print(f"{item.id} | {item.class_name} | {item.teacher_name} | {item.tuition_fee} | {item.student_count} | {item.operating_cost} | {item.total_revenue} | {item.revenue_type}")

        else:
            print("Lựa chọn không hợp lệ")
def main():
    manager_class = TutoringClassManager()
    choice = 0
    while choice !=6:
        print('''================ MENU ================
1. Hiển thị danh sách lớp học
2. Thêm lớp học mới
3. Cập nhật lớp học
4. Xóa lớp học
5. Tìm kiếm lớp học
6. Thoát
=====================================
''')
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                manager_class.show_all()
            case "2":
                manager_class.add_class()
            case "3":
                manager_class.update_class()
            case "4":
                manager_class.delete_class()
            case "5":
                manager_class.search_class()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý lớp học thêm!")
                break
            case _:
                print("Lỗi. Vui lòng chọn đúng chức năng")
if __name__ == "__main__":
    main()