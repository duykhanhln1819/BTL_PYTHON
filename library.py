from book import Book
from student import Student

def get_validate_input(prompt, input_type="str"):
    while True:
        user_input = input(prompt).strip()

        if not user_input:
            print("Không được để trống!")
            continue

        if input_type == "int":
            try:
                value = int(user_input)

                if value < 0:
                    print("Số lượng phải >= 0!")
                    continue

                return value

            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")
                continue

        return user_input

class Library:
    def __init__(self):
        self.books = []
        self.students = []

    def find_book_by_id(self, book_id):
        for book in self.books:
            if book.id.lower() == book_id.lower():
                return book
        return None

    def add_book(self):
        print("\nThêm sách mới")

        while True:
            book_id = get_validate_input("Nhập mã sách: ")

            if self.find_book_by_id(book_id):
                print("Mã sách đã tồn tại!")
                continue

            break

        title = get_validate_input("Nhập tên sách: ")
        author = get_validate_input("Nhập tác giả: ")
        quantity = get_validate_input("Nhập số lượng: ", "int")

        self.books.append(Book(book_id, title, author, quantity))

        print("Thêm sách thành công!")

    def show_books(self):
        if not self.books:
            print("Không có sách trong thư viện!")
            return

        for book in self.books:
            print(book.show_info())

    def search_book(self):
        book_id = get_validate_input("Nhập mã sách: ")

        book = self.find_book_by_id(book_id)

        if book:
            print("Đã tìm thấy sách:")
            print(book.show_info())
        else:
            print("Không tìm thấy")

    def delete_book(self):
        book_id = get_validate_input("Nhập mã sách cần xóa: ")

        book = self.find_book_by_id(book_id)

        if book:
            self.books.remove(book)
            print("Xóa sách thành công!")
        else:
            print("Không tìm thấy")

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.id.lower() == student_id.lower():
                return student
        return None

    def add_student(self):
        print("Thêm sinh viên mới")

        while True:
            student_id = get_validate_input("Nhập mã sinh viên: ")

            if self.find_student_by_id(student_id):
                print("Mã sinh viên đã tồn tại!")
                continue

            break

        name = get_validate_input("Nhập họ tên: ")
        class_name = get_validate_input("Nhập lớp: ")

        self.students.append(Student(student_id, name, class_name))

        print("Thêm sinh viên thành công!")

    def show_students(self):
        if not self.students:
            print("Không có sinh viên!")

            return

        for student in self.students:
            print(student.show_info())

    def search_student(self):
        student_id = get_validate_input("Nhập mã sinh viên: ")

        student = self.find_student_by_id(student_id)

        if student:
            print("Đã tìm thấy sinh viên:")
            print(student.show_info())
        else:
            print("Sinh viên không tìm thấy!")

    def delete_student(self):
        student_id = get_validate_input("Nhập mã sinh viên cần xóa: ")

        student = self.find_student_by_id(student_id)

        if student:
            self.students.remove(student)
            print("Xóa sinh viên thành công!")
        else:
            print("Sinh viên không tìm thấy!")

    def borrow_book(self):
        student_id = get_validate_input("Nhập mã sinh viên: ")

        student = self.find_student_by_id(student_id)

        if not student:
            print("Sinh viên không tìm thấy!")
            return

        book_id = get_validate_input("Nhập mã sách: ")

        book = self.find_book_by_id(book_id)

        if not book:
            print("Không tìm thấy")
            return

        if book.borrow_book():
            print("Mượn sách thành công!")
        else:
            print("Sách đã hết!")

    def return_book(self):
        book_id = get_validate_input("Nhập mã sách: ")

        book = self.find_book_by_id(book_id)

        if not book:
            print("Không tìm thấy")
            return

        book.return_book()

        print("Trả sách thành công!")