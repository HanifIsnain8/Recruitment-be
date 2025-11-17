from fastapi import status
from src.services.departmentService import departmentService
from src.utils.response import successResponse, errorResponse
from src.schemas.departmentSchema import DepartmentData, DepartmentBase

class departmentController:
    async def createDepartment(department):
        try:
            new_department = await departmentService.createDepartment(department)
            return successResponse(
                data=DepartmentBase.model_validate(new_department),
                message="Department created successfully",
                status_code=status.HTTP_201_CREATED
            )
        except Exception as e:
            return errorResponse(str(e))

    async def getAllDepartments():
        try:
            departments = await departmentService.getAllDepartments()
            if not departments:
                return errorResponse(
                    message="No departments found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            return successResponse(
                data=[DepartmentData.model_validate(dept) for dept in departments],
                message="Departments retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def getDepartmentById(department_id):
        try:
            department = await departmentService.getDepartmentById(department_id)
            if not department:
                return errorResponse(
                    message="Department not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            return successResponse(
                data=DepartmentData.model_validate(department),
                message="Department retrieved successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))
        
    async def updateDepartment(department_id,department):
        try:
            updated_department = await departmentService.updateDepartment(department_id, department)
            if not updated_department:
                return errorResponse(
                    message="Department not found",
                    status_code=status.HTTP_404_NOT_FOUND
                )
            return successResponse(
                data=DepartmentBase.model_validate(updated_department),
                message="Department updated successfully",
                status_code=status.HTTP_200_OK
            )
        except Exception as e:
            return errorResponse(str(e))