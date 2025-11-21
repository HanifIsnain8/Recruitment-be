from fastapi import APIRouter, Depends, status
from src.controllers.departmentController import departmentController
from src.schemas.departmentSchema import DepartmentCreate, DepartmentUpdate,DepartmentData,DepartmentBase
from src.middlewares.authMiddleware import admin_required
from src.schemas.responseSchema import SuccessResponse, ErrorResponse

router = APIRouter(prefix="/api/departments", tags=["Departments"])

@router.post(
        "",
        response_model=SuccessResponse[DepartmentBase],
        status_code=status.HTTP_201_CREATED)
async def create_Department(department: DepartmentCreate, current_user=Depends(admin_required)):
    return await departmentController.createDepartment(department)
@router.get(
        "",
        response_model=SuccessResponse[DepartmentData],
        status_code=status.HTTP_200_OK)
async def get_All_Departments():
    return await departmentController.getAllDepartments()
@router.get(
        "/{department_id}",
        response_model=SuccessResponse[DepartmentData],
        status_code=status.HTTP_200_OK)
async def get_Department_By_Id(department_id: str):
    return await departmentController.getDepartmentById(department_id)
@router.put(
        "/{department_id}",
        response_model=SuccessResponse[DepartmentBase],
        status_code=status.HTTP_200_OK)
async def update_Deparment(department_id: str, department: DepartmentUpdate):
    return await departmentController.updateDepartment(department_id, department)