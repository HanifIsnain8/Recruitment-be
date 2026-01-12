/*
  Warnings:

  - The values [REVIEWED] on the enum `ApplicationStatus` will be removed. If these variants are still used in the database, this will fail.
  - The values [USER] on the enum `Role` will be removed. If these variants are still used in the database, this will fail.
  - You are about to drop the column `interviewDate` on the `interviews` table. All the data in the column will be lost.
  - You are about to drop the column `interviewTime` on the `interviews` table. All the data in the column will be lost.
  - You are about to drop the column `zoomLink` on the `interviews` table. All the data in the column will be lost.
  - You are about to drop the column `imageUrl` on the `jobs` table. All the data in the column will be lost.
  - You are about to drop the column `minimumEducation` on the `jobs` table. All the data in the column will be lost.
  - The `jobType` column on the `jobs` table would be dropped and recreated. This will lead to data loss if there is data in the column.
  - The `skills` column on the `jobs` table would be dropped and recreated. This will lead to data loss if there is data in the column.
  - Added the required column `interviewType` to the `interviews` table without a default value. This is not possible if the table is not empty.
  - Added the required column `meetingLink` to the `interviews` table without a default value. This is not possible if the table is not empty.
  - Added the required column `scheduledAt` to the `interviews` table without a default value. This is not possible if the table is not empty.
  - Added the required column `benefits` to the `jobs` table without a default value. This is not possible if the table is not empty.
  - Added the required column `responsibilities` to the `jobs` table without a default value. This is not possible if the table is not empty.
  - Added the required column `title` to the `jobs` table without a default value. This is not possible if the table is not empty.

*/
-- CreateEnum
CREATE TYPE "JobType" AS ENUM ('FULLTIME', 'CONTRACT', 'INTERN');

-- CreateEnum
CREATE TYPE "SalaryType" AS ENUM ('NEGOTIABLE', 'FIXED');

-- CreateEnum
CREATE TYPE "ExperienceLevel" AS ENUM ('FRESHGRADUATE', 'LESS_THAN_1_YEAR', 'ONE_TO_THREE_YEARS', 'MORE_THAN_3_YEARS');

-- CreateEnum
CREATE TYPE "OfferStatus" AS ENUM ('PENDING', 'ACCEPTED', 'REJECTED');

-- CreateEnum
CREATE TYPE "InterviewStatus" AS ENUM ('SCHEDULED', 'COMPLETED', 'CANCELED');

-- AlterEnum
BEGIN;
CREATE TYPE "ApplicationStatus_new" AS ENUM ('APPLIED', 'INTERVIEW', 'REJECTED', 'ACCEPTED');
ALTER TABLE "applications" ALTER COLUMN "status" DROP DEFAULT;
ALTER TABLE "applications" ALTER COLUMN "status" TYPE "ApplicationStatus_new" USING ("status"::text::"ApplicationStatus_new");
ALTER TYPE "ApplicationStatus" RENAME TO "ApplicationStatus_old";
ALTER TYPE "ApplicationStatus_new" RENAME TO "ApplicationStatus";
DROP TYPE "ApplicationStatus_old";
ALTER TABLE "applications" ALTER COLUMN "status" SET DEFAULT 'APPLIED';
COMMIT;

-- AlterEnum
BEGIN;
CREATE TYPE "Role_new" AS ENUM ('ADMIN', 'APPLICANT', 'EMPLOYEE');
ALTER TABLE "users" ALTER COLUMN "role" DROP DEFAULT;
ALTER TABLE "users" ALTER COLUMN "role" TYPE "Role_new" USING ("role"::text::"Role_new");
ALTER TYPE "Role" RENAME TO "Role_old";
ALTER TYPE "Role_new" RENAME TO "Role";
DROP TYPE "Role_old";
ALTER TABLE "users" ALTER COLUMN "role" SET DEFAULT 'APPLICANT';
COMMIT;

-- DropIndex
DROP INDEX "interviews_interviewDate_idx";

-- AlterTable
ALTER TABLE "applications" ADD COLUMN     "motivationUrl" VARCHAR(255),
ADD COLUMN     "reasonRejection" TEXT,
ALTER COLUMN "applicationDate" SET DEFAULT CURRENT_TIMESTAMP,
ALTER COLUMN "applicationDate" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "status" SET DEFAULT 'APPLIED',
ALTER COLUMN "cvUrl" DROP NOT NULL,
ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "departments" ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "interviews" DROP COLUMN "interviewDate",
DROP COLUMN "interviewTime",
DROP COLUMN "zoomLink",
ADD COLUMN     "interviewStatus" "InterviewStatus" NOT NULL DEFAULT 'SCHEDULED',
ADD COLUMN     "interviewType" VARCHAR(100) NOT NULL,
ADD COLUMN     "meetingLink" VARCHAR(255) NOT NULL,
ADD COLUMN     "notes" TEXT,
ADD COLUMN     "scheduledAt" TIMESTAMPTZ NOT NULL,
ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "jobs" DROP COLUMN "imageUrl",
DROP COLUMN "minimumEducation",
ADD COLUMN     "benefits" TEXT NOT NULL,
ADD COLUMN     "benefitsList" TEXT[],
ADD COLUMN     "experienceLevel" "ExperienceLevel" NOT NULL DEFAULT 'FRESHGRADUATE',
ADD COLUMN     "responsibilities" TEXT NOT NULL,
ADD COLUMN     "salaryType" "SalaryType" NOT NULL DEFAULT 'NEGOTIABLE',
ADD COLUMN     "title" VARCHAR(255) NOT NULL,
DROP COLUMN "jobType",
ADD COLUMN     "jobType" "JobType" NOT NULL DEFAULT 'FULLTIME',
DROP COLUMN "skills",
ADD COLUMN     "skills" TEXT[],
ALTER COLUMN "startDate" SET DEFAULT CURRENT_TIMESTAMP,
ALTER COLUMN "startDate" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "endDate" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "log_activities" ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "positions" ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "profiles" ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- AlterTable
ALTER TABLE "users" ALTER COLUMN "role" SET DEFAULT 'APPLICANT',
ALTER COLUMN "createdAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "updatedAt" SET DATA TYPE TIMESTAMPTZ,
ALTER COLUMN "deletedAt" SET DATA TYPE TIMESTAMPTZ;

-- DropEnum
DROP TYPE "jobType";

-- CreateTable
CREATE TABLE "employees" (
    "employeeId" SERIAL NOT NULL,
    "departmentId" UUID NOT NULL,
    "positionId" UUID NOT NULL,
    "joinDate" DATE NOT NULL,
    "employmentType" "JobType" NOT NULL DEFAULT 'FULLTIME',
    "userId" UUID NOT NULL,
    "createdAt" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMPTZ NOT NULL,
    "deletedAt" TIMESTAMPTZ,

    CONSTRAINT "employees_pkey" PRIMARY KEY ("employeeId")
);

-- CreateTable
CREATE TABLE "offers" (
    "offerId" UUID NOT NULL,
    "applicationId" UUID NOT NULL,
    "status" "OfferStatus" NOT NULL DEFAULT 'PENDING',
    "salaryAmount" VARCHAR(10) NOT NULL,
    "startDate" DATE NOT NULL,
    "confirmDeadline" DATE NOT NULL,
    "responseDate" TIMESTAMPTZ,
    "createdAt" TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMPTZ NOT NULL,
    "deletedAt" TIMESTAMPTZ,

    CONSTRAINT "offers_pkey" PRIMARY KEY ("offerId")
);

-- CreateIndex
CREATE UNIQUE INDEX "employees_userId_key" ON "employees"("userId");

-- CreateIndex
CREATE INDEX "employees_userId_idx" ON "employees"("userId");

-- CreateIndex
CREATE INDEX "employees_departmentId_idx" ON "employees"("departmentId");

-- CreateIndex
CREATE INDEX "employees_positionId_idx" ON "employees"("positionId");

-- CreateIndex
CREATE INDEX "employees_deletedAt_idx" ON "employees"("deletedAt");

-- CreateIndex
CREATE UNIQUE INDEX "offers_applicationId_key" ON "offers"("applicationId");

-- CreateIndex
CREATE INDEX "offers_applicationId_idx" ON "offers"("applicationId");

-- CreateIndex
CREATE INDEX "offers_status_idx" ON "offers"("status");

-- CreateIndex
CREATE INDEX "offers_deletedAt_idx" ON "offers"("deletedAt");

-- CreateIndex
CREATE INDEX "applications_applicationDate_idx" ON "applications"("applicationDate");

-- CreateIndex
CREATE INDEX "interviews_scheduledAt_idx" ON "interviews"("scheduledAt");

-- CreateIndex
CREATE INDEX "jobs_jobType_idx" ON "jobs"("jobType");

-- CreateIndex
CREATE INDEX "log_activities_action_idx" ON "log_activities"("action");

-- CreateIndex
CREATE INDEX "users_role_idx" ON "users"("role");

-- AddForeignKey
ALTER TABLE "employees" ADD CONSTRAINT "employees_departmentId_fkey" FOREIGN KEY ("departmentId") REFERENCES "departments"("departmentId") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "employees" ADD CONSTRAINT "employees_positionId_fkey" FOREIGN KEY ("positionId") REFERENCES "positions"("positionId") ON DELETE RESTRICT ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "employees" ADD CONSTRAINT "employees_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users"("userId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "offers" ADD CONSTRAINT "offers_applicationId_fkey" FOREIGN KEY ("applicationId") REFERENCES "applications"("applicationId") ON DELETE CASCADE ON UPDATE CASCADE;
