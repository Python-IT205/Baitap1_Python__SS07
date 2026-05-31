student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# Trong Python, chuỗi ký tự (string) là một kiểu dữ liệu bất biến (immutable). Phương thức .strip() không thể can thiệp hay chỉnh sửa trực tiếp trên vùng bộ nhớ của biến student_name gốc, mà nó chỉ tính toán và trả về một bản sao chuỗi mới đã được loại bỏ khoảng trắng.

# Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại?
# Do phương thức .title() được gọi độc lập trên chuỗi chưa gán lại. Đồng thời, tại dòng trước đó, student_name.strip() trả về chuỗi đã cắt khoảng trắng nhưng bị "bỏ rơi" (không được lưu trữ), nên .title() vẫn đang bóc tách dựa trên chuỗi gốc còn nguyên khoảng trắng thừa ở hai đầu. Kết quả của .title() tạo ra cũng không được lưu vào đâu.

# Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# Tương tự, student_code.upper() chỉ tạo ra một chuỗi mới có các ký tự viết hoa. Do lập trình viên không ghi đè giá trị mới này quay trở lại biến student_code, giá trị của biến vẫn giữ nguyên trạng thái chữ thường ban đầu.

# Vì sao email.lower() không làm email chuyển thành chữ thường?
# Phương thức email.lower() sinh ra một chuỗi mới viết thường toàn bộ nhưng giá trị trả về này hoàn toàn bị lãng quên vì không có câu lệnh gán nào giữ nó lại. Biến email in ra ở hàm print cuối cùng vẫn là chuỗi thô ban đầu.

# Muốn các phương thức xử lý chuỗi có hiệu lực, cần làm gì?
# Để các phương thức này có hiệu lực, chúng ta phải áp dụng phép gán (=) để ghi đè kết quả mới trả về vào chính biến cũ (hoặc một biến mới). Ngoài ra, ta có thể áp dụng kỹ thuật phương thức chuỗi liên tiếp (method chaining) bằng cách gọi các hàm nối đuôi nhau (ví dụ: .strip().title()) để xử lý gọn gàng trong một dòng lệnh.