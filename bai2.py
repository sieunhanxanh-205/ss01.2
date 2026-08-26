"""
Endpoint hiện tại trong source code: Endpoint hiện tại đang được khai báo là /student.
Vì sao khi gọi GET /students lại bị lỗi 404 Not Found? 
    + Do router trong FastAPI chưa được đăng ký path /students. Hệ thống chỉ có route /student (số ít), nên khi client gửi yêu cầu đến /students (số nhiều), FastAPI không tìm thấy đường dẫn tương ứng và trả về lỗi 404 Not Found.
Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?
    + Theo chuẩn thiết kế RESTful API, danh từ số ít /student thường dùng để chỉ một tài nguyên đơn lẻ (ví dụ: lấy/sửa/xóa 1 sinh viên cụ thể).
Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?
    + Dòng students[0] chỉ truy xuất và trả về duy nhất phần tử đầu tiên trong danh sách.
    + Động từ hành động đã được thể hiện qua HTTP Method (ở đây là GET). Tên endpoint chỉ nên dùng Danh từ đại diện cho tài nguyên (Resource), ví dụ: /students.
"""
from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "class": "CNTT1"},
    {"id": 2, "name": "Binh", "class": "CNTT1"},
    {"id": 3, "name": "Cuong", "class": "CNTT1"},
]

@app.get("/students", tags=["Students"])
def get_all_students():
    return students
