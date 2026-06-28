# 1.Trả về sai kiểu dữ liệu: Hàm trả về chuỗi string, khiến FastAPI không tự động chuyển sang JSON.
# 2.Sai chuẩn RESTful: Endpoint /getStudents dùng động từ, không đúng quy ước REST (nên là /students).
# 3.Sai cách nối dữ liệu: Dùng + str(students) tạo chuỗi, thay vì trả về list để FastAPI tự serialize.

from fastapi import FastAPI
app = FastAPI()
students = ["An", "Binh", "Cuong"]
@app.get("/students")
def get_students():
    return "Danh sach sinh vien: " + str(students)
