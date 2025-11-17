from src.config.database import db
from src.schemas.departmentSchema import DepartmentCreate, DepartmentUpdate


class departmentService:
    async def createDepartment(department: DepartmentCreate):
        newDepartment = await db.department.create(
            data=department.model_dump()
        )
        return newDepartment

    async def getAllDepartments():
        departmentsList = await db.department.find_many(
            where={
                "deletedAt": None
            },
            include={
                "positions": True
            }
        )
        if not departmentsList:
            return None
        return departmentsList

    async def getDepartmentById(department_id: str):
        department = await db.department.find_first(
            where={
                "departmentId": department_id,
                "deletedAt": None
            },
            include={
                "positions": True
            }
        )
        if not department:
            return None
        return department

    async def updateDepartment(department_id: str, department: DepartmentUpdate):
        updatedDepartment = await db.department.update(
            where={
                "departmentId": department_id
            },
            data=department.model_dump()
        )
        if not updatedDepartment:
            return None
        return updatedDepartment