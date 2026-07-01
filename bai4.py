from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import Field, EmailStr, field_validator , BaseModel

app = FastAPI()


@app.exception_handler(RequestValidationError)
def validate_exception(url: Request, exc: RequestValidationError):
    error = exc.errors()
    for value in error:
        location = value["loc"]
        if "email" in location:
            return JSONResponse(
                status_code=400, content={"detail": "Email sai định dạng"}
            )


class Student(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr

    @field_validator("email")
    @classmethod
    def validate_email(cls, v):
        if not v.strip():
            raise ValueError("Email không được để trống")
        
        return v

    age: int
    course: str
    phone: str


# dữ liệu mẫu
student_list: list[Student] = [
    Student(
        full_name="Nguyen Van A",
        email="vana@gmail.com",
        age=20,
        course="python",
        phone="0987654321",
    )
]


@app.post("/students")
def create_student(s: Student):
    for value in student_list:
        if value.email.lower() == s.email.lower():
            raise HTTPException(status_code=400, detail="Email đã tồn tại")

    student_list.append(s)
    return {"detail": "Thêm mới thành công"}


# from fastapi import FastAPI, HTTPException, Request
# from fastapi.exceptions import RequestValidationError
# from fastapi.responses import JSONResponse
# from pydantic import BaseModel, Field, EmailStr

# app = FastAPI()


# @app.exception_handler(RequestValidationError)
# def validate_exception_handler(request: Request, exc: RequestValidationError):
#     error = exc.errors()
#     for value in error:
#         location = value["loc"]
#         if "email" in location:
#             return JSONResponse(
#                 status_code=400, content={"detail": "Email không hợp lệ"}
#             )

#     return JSONResponse(status_code=400 , content={"detail" : error})


# class Students(BaseModel):
#     full_name: str = Field(..., min_length=3 , description="Tên không được để trống")
#     email: EmailStr
#     age: int
#     course: str
#     phone: str


# # Tạo dữ liệu mẫu
# students: list[Students] = [
#     Students(
#         full_name="Tran Van B",
#         email="existing@gmail.com",
#         age=21,
#         course="python",
#         phone="0912345678",
#     )
# ]


# @app.post("/students")
# def post_student(s: Students):
#     for value in students:
#         if value.email == s.email:
#             raise HTTPException(
#                 status_code=400, detail="Email đã tồn tại trong hệ thống"
#             )

#     students.append(s)

#     return {"detail": "Thêm sinh viên thành công"}


# input : nhận vào request body
# output : nếu thất bại phải thông báo rõ thất bại ở đâu
