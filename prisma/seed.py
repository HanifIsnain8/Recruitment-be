import asyncio
import bcrypt
from datetime import datetime, timezone
from prisma import Prisma
from prisma.enums import Role, JobType, SalaryType, ExperienceLevel

db = Prisma()


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


async def main():
    await db.connect()

    # ======================
    # USERS
    # ======================
    admin = await db.user.create(
        data={
            "username": "HanifIsnain",
            "email": "hanifisnain8@gmail.com",
            "password": hash_password("123456780"),
            "role": Role.ADMIN,
            "isVerified": True,
        }
    )

    applicant = await db.user.create(
        data={
            "username": "Hanifis",
            "email": "hanifist57@mail.com",
            "password": hash_password("123456780"),
            "role": Role.APPLICANT,
            "isVerified": True,
        }
    )

    # ======================
    # PROFILES
    # ======================
    await db.profile.create(
        data={
            "fullName": "Hanif Isnain",
            "photoUrl": "https://ui-avatars.com/api/?name=Hanif+Isnain",
            "address": "Indonesia",
            "phoneNumber": "081234567890",
            "userId": admin.userId,
        }
    )

    await db.profile.create(
        data={
            "fullName": "Muhammad Hanif Isnain",
            "photoUrl": "https://ui-avatars.com/api/?name=Applicant+User",
            "address": "Jakarta",
            "phoneNumber": "089876543210",
            "userId": applicant.userId,
        }
    )


    # ======================
    # DEPARTMENTS
    # ======================
    business = await db.department.create(
        data={
            "departmentId": "6c1db088-b37b-43de-a862-ffec060cdcbf",
            "departmentName": "Business & Operations",
        }
    )

    uiux = await db.department.create(
        data={
            "departmentId": "96379468-ffe8-4cb2-a94b-17d7ba3bc566",
            "departmentName": "UI/UX Designer",
        }
    )

    hr = await db.department.create(
        data={
            "departmentId": "eb77fc23-6adc-41ec-916c-7d48b9725050",
            "departmentName": "Human Resources",
        }
    )

    engineering = await db.department.create(
        data={
            "departmentId": "3f3954ea-4d39-47c0-8f26-d1523e4824b7",
            "departmentName": "Engineering",
        }
    )

    # ======================
    # POSITIONS
    # ======================
    product_design = await db.position.create(
        data={
            "positionId": "5095ad7f-b35a-41e8-9b62-d469f026ea22",
            "positionName": "Product Design",
            "departmentId": uiux.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "3b6a33c1-f554-4192-b0a2-99c3e3523794",
            "positionName": "UI Designer",
            "departmentId": uiux.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "4afecf5e-858a-4f2a-a83a-2211f85f900b",
            "positionName": "Software Engineer",
            "departmentId": engineering.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "d8207b96-fea3-41bd-b3d4-f3c72512f6ad",
            "positionName": "Backend Developer",
            "departmentId": engineering.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "ae5e08b3-5634-4e15-af13-86d9a48a0719",
            "positionName": "Frontend Developer",
            "departmentId": engineering.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "3a9c8c21-2d6c-4b90-8c88-666666666666",
            "positionName": "HR Manager",
            "departmentId": hr.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "3a9c8c21-2d6c-4b90-8c88-666666666666",
            "positionName": "HR Staff",
            "departmentId": hr.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "8c4a7a21-5e2b-44d4-bb91-888888888888",
            "positionName": "Business Analyst",
            "departmentId": business.departmentId,
        }
    )

    await db.position.create(
        data={
            "positionId": "5a9f2d7c-3a2f-4c91-bf21-999999999999",
            "positionName": "Project Manager",
            "departmentId": business.departmentId,
        }
    )

    # ======================
    # JOB
    # ======================
    await db.job.create(
        data={
            "title": "UI / UX Designer",
            "description": "<p>We are looking for a UI/UX Designer who is passionate about creating intuitive, user-centered digital experiences. You will work closely with product managers, developers, and stakeholders to translate user needs and business goals into engaging designs.</p>",
            "responsibilities": "<ul><li>Design user interfaces and user experiences for web and mobile applications.</li><li>Conduct user research, usability testing, and analyze user feedback.</li><li>Create wireframes, user flows, mockups, and interactive prototypes.</li><li>Collaborate with product managers and developers to ensure design feasibility and consistency.</li><li>Maintain and evolve design systems, style guides, and UI components.</li><li>Iterate designs based on user feedback, data, and business requirements.</li><li>Ensure accessibility, usability, and visual consistency across all products.</li></ul>",
            "benefits": "<ul><li>Competitive salary and benefits package.</li><li>Flexible working hours and remote work options.</li><li>Professional development and training opportunities.</li><li>Collaborative and creative work environment.</li><li>Career growth and performance-based evaluation.</li></ul>",
            "endDate": datetime(2026, 1, 30, 13, 0, tzinfo=timezone.utc),
            "jobType": JobType.FULLTIME,
            "salaryType": SalaryType.NEGOTIABLE,
            "experienceLevel": ExperienceLevel.FRESHGRADUATE,
            "skills": [
                "UI Design",
                "UX Research",
                "Wireframing",
                "Prototyping",
                "Figma",
                "Usability Testing",
            ],
            "benefitsList": [
                "BPJS Kesehatan & Ketenagakerjaan",
                "Flexible Working Hours",
                "Remote Work Option",
                "Training & Certification",
                "Career Path",
            ],
            "departmentId": uiux.departmentId,
            "positionId": product_design.positionId,
        }
    )

    print("✅ Database seeded successfully")
    await db.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
