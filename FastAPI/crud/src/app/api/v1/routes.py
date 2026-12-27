from fastapi import APIRouter

router = APIRouter()

@router.get("/employees")
def get_employees():
    return {"message": "Employees from API v1"}

@router.post("/employees")
def create_employees():
    return {"message": "Employee created using from API v1"}