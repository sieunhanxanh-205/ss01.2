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