from fastapi import FastAPI
from students import StudentManager

app = FastAPI()  # <-- THIS LINE MUST EXIST and NOT be indented
manager = StudentManager()

@app.get("/students")
def get_students():
    return manager.get_all_students()

@app.post("/students")
def add_student(name: str, score: float):
    return manager.add_student(name, score)

@app.get("/average")
def get_average():
    return {"average": manager.get_average()}

if __name__ == "__main__":  # <-- THIS MUST BE AT THE VERY BOTTOM
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)