/*
  Warnings:

  - The primary key for the `applications` table will be changed. If it partially fails, the table could be left without primary key constraint.
  - You are about to drop the column `id` on the `applications` table. All the data in the column will be lost.
  - You are about to drop the column `jobPostingId` on the `applications` table. All the data in the column will be lost.
  - You are about to alter the column `cvUrl` on the `applications` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(255)`.
  - You are about to alter the column `portfolioUrl` on the `applications` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(255)`.
  - The primary key for the `departments` table will be changed. If it partially fails, the table could be left without primary key constraint.
  - You are about to drop the column `id` on the `departments` table. All the data in the column will be lost.
  - You are about to drop the column `name` on the `departments` table. All the data in the column will be lost.
  - The primary key for the `interviews` table will be changed. If it partially fails, the table could be left without primary key constraint.
  - You are about to drop the column `id` on the `interviews` table. All the data in the column will be lost.
  - You are about to alter the column `zoomLink` on the `interviews` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(255)`.
  - The primary key for the `positions` table will be changed. If it partially fails, the table could be left without primary key constraint.
  - You are about to drop the column `id` on the `positions` table. All the data in the column will be lost.
  - You are about to drop the column `name` on the `positions` table. All the data in the column will be lost.
  - The primary key for the `profiles` table will be changed. If it partially fails, the table could be left without primary key constraint.
  - You are about to drop the column `fullname` on the `profiles` table. All the data in the column will be lost.
  - You are about to drop the column `id` on the `profiles` table. All the data in the column will be lost.
  - You are about to alter the column `photoUrl` on the `profiles` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(255)`.
  - You are about to alter the column `phoneNumber` on the `profiles` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(20)`.
  - The primary key for the `users` table will be changed. If it partially fails, the table could be left without primary key constraint.
  - You are about to drop the column `id` on the `users` table. All the data in the column will be lost.
  - You are about to alter the column `username` on the `users` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(50)`.
  - You are about to alter the column `email` on the `users` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(254)`.
  - You are about to alter the column `password` on the `users` table. The data in that column could be lost. The data in that column will be cast from `Text` to `VarChar(255)`.
  - You are about to drop the `job_postings` table. If the table is not empty, all the data it contains will be lost.
  - A unique constraint covering the columns `[userId,jobId]` on the table `applications` will be added. If there are existing duplicate values, this will fail.
  - A unique constraint covering the columns `[departmentName]` on the table `departments` will be added. If there are existing duplicate values, this will fail.
  - A unique constraint covering the columns `[positionName,departmentId]` on the table `positions` will be added. If there are existing duplicate values, this will fail.
  - The required column `applicationId` was added to the `applications` table with a prisma-level default value. This is not possible if the table is not empty. Please add this column as optional, then populate it before making it required.
  - Added the required column `jobId` to the `applications` table without a default value. This is not possible if the table is not empty.
  - Changed the type of `userId` on the `applications` table. No cast exists, the column would be dropped and recreated, which cannot be done if there is data, since the column is required.
  - The required column `departmentId` was added to the `departments` table with a prisma-level default value. This is not possible if the table is not empty. Please add this column as optional, then populate it before making it required.
  - Added the required column `departmentName` to the `departments` table without a default value. This is not possible if the table is not empty.
  - The required column `interviewId` was added to the `interviews` table with a prisma-level default value. This is not possible if the table is not empty. Please add this column as optional, then populate it before making it required.
  - Changed the type of `interviewTime` on the `interviews` table. No cast exists, the column would be dropped and recreated, which cannot be done if there is data, since the column is required.
  - Changed the type of `applicationId` on the `interviews` table. No cast exists, the column would be dropped and recreated, which cannot be done if there is data, since the column is required.
  - The required column `positionId` was added to the `positions` table with a prisma-level default value. This is not possible if the table is not empty. Please add this column as optional, then populate it before making it required.
  - Added the required column `positionName` to the `positions` table without a default value. This is not possible if the table is not empty.
  - Changed the type of `departmentId` on the `positions` table. No cast exists, the column would be dropped and recreated, which cannot be done if there is data, since the column is required.
  - The required column `profileId` was added to the `profiles` table with a prisma-level default value. This is not possible if the table is not empty. Please add this column as optional, then populate it before making it required.
  - Changed the type of `userId` on the `profiles` table. No cast exists, the column would be dropped and recreated, which cannot be done if there is data, since the column is required.
  - The required column `userId` was added to the `users` table with a prisma-level default value. This is not possible if the table is not empty. Please add this column as optional, then populate it before making it required.

*/
-- CreateEnum
CREATE TYPE "LogAction" AS ENUM ('CREATE', 'UPDATE', 'DELETE');

-- DropForeignKey
ALTER TABLE "applications" DROP CONSTRAINT "applications_jobPostingId_fkey";

-- DropForeignKey
ALTER TABLE "applications" DROP CONSTRAINT "applications_userId_fkey";

-- DropForeignKey
ALTER TABLE "interviews" DROP CONSTRAINT "interviews_applicationId_fkey";

-- DropForeignKey
ALTER TABLE "job_postings" DROP CONSTRAINT "job_postings_departmentId_fkey";

-- DropForeignKey
ALTER TABLE "job_postings" DROP CONSTRAINT "job_postings_positionId_fkey";

-- DropForeignKey
ALTER TABLE "positions" DROP CONSTRAINT "positions_departmentId_fkey";

-- DropForeignKey
ALTER TABLE "profiles" DROP CONSTRAINT "profiles_userId_fkey";

-- DropIndex
DROP INDEX "applications_userId_jobPostingId_key";

-- DropIndex
DROP INDEX "departments_name_key";

-- DropIndex
DROP INDEX "positions_name_departmentId_key";

-- AlterTable
ALTER TABLE "applications" DROP CONSTRAINT "applications_pkey",
DROP COLUMN "id",
DROP COLUMN "jobPostingId",
ADD COLUMN     "applicationId" UUID NOT NULL,
ADD COLUMN     "deletedAt" TIMESTAMP(3),
ADD COLUMN     "jobId" UUID NOT NULL,
ALTER COLUMN "applicationDate" SET DATA TYPE DATE,
ALTER COLUMN "cvUrl" SET DATA TYPE VARCHAR(255),
ALTER COLUMN "portfolioUrl" SET DATA TYPE VARCHAR(255),
DROP COLUMN "userId",
ADD COLUMN     "userId" UUID NOT NULL,
ADD CONSTRAINT "applications_pkey" PRIMARY KEY ("applicationId");

-- AlterTable
ALTER TABLE "departments" DROP CONSTRAINT "departments_pkey",
DROP COLUMN "id",
DROP COLUMN "name",
ADD COLUMN     "deletedAt" TIMESTAMP(3),
ADD COLUMN     "departmentId" UUID NOT NULL,
ADD COLUMN     "departmentName" VARCHAR(100) NOT NULL,
ADD CONSTRAINT "departments_pkey" PRIMARY KEY ("departmentId");

-- AlterTable
ALTER TABLE "interviews" DROP CONSTRAINT "interviews_pkey",
DROP COLUMN "id",
ADD COLUMN     "deletedAt" TIMESTAMP(3),
ADD COLUMN     "interviewId" UUID NOT NULL,
ALTER COLUMN "zoomLink" SET DATA TYPE VARCHAR(255),
ALTER COLUMN "interviewDate" SET DATA TYPE DATE,
DROP COLUMN "interviewTime",
ADD COLUMN     "interviewTime" TIME NOT NULL,
DROP COLUMN "applicationId",
ADD COLUMN     "applicationId" UUID NOT NULL,
ADD CONSTRAINT "interviews_pkey" PRIMARY KEY ("interviewId");

-- AlterTable
ALTER TABLE "positions" DROP CONSTRAINT "positions_pkey",
DROP COLUMN "id",
DROP COLUMN "name",
ADD COLUMN     "deletedAt" TIMESTAMP(3),
ADD COLUMN     "positionId" UUID NOT NULL,
ADD COLUMN     "positionName" VARCHAR(100) NOT NULL,
DROP COLUMN "departmentId",
ADD COLUMN     "departmentId" UUID NOT NULL,
ADD CONSTRAINT "positions_pkey" PRIMARY KEY ("positionId");

-- AlterTable
ALTER TABLE "profiles" DROP CONSTRAINT "profiles_pkey",
DROP COLUMN "fullname",
DROP COLUMN "id",
ADD COLUMN     "deletedAt" TIMESTAMP(3),
ADD COLUMN     "fullName" VARCHAR(100),
ADD COLUMN     "profileId" UUID NOT NULL,
ALTER COLUMN "photoUrl" SET DATA TYPE VARCHAR(255),
ALTER COLUMN "phoneNumber" SET DATA TYPE VARCHAR(20),
DROP COLUMN "userId",
ADD COLUMN     "userId" UUID NOT NULL,
ADD CONSTRAINT "profiles_pkey" PRIMARY KEY ("profileId");

-- AlterTable
ALTER TABLE "users" DROP CONSTRAINT "users_pkey",
DROP COLUMN "id",
ADD COLUMN     "deletedAt" TIMESTAMP(3),
ADD COLUMN     "userId" UUID NOT NULL,
ALTER COLUMN "username" SET DATA TYPE VARCHAR(50),
ALTER COLUMN "email" SET DATA TYPE VARCHAR(254),
ALTER COLUMN "password" SET DATA TYPE VARCHAR(255),
ADD CONSTRAINT "users_pkey" PRIMARY KEY ("userId");

-- DropTable
DROP TABLE "job_postings";

-- CreateTable
CREATE TABLE "jobs" (
    "jobId" UUID NOT NULL,
    "imageUrl" VARCHAR(255),
    "description" TEXT NOT NULL,
    "jobType" "jobType" NOT NULL DEFAULT 'FULLTIME',
    "minimumEducation" VARCHAR(50) NOT NULL,
    "skills" TEXT NOT NULL,
    "startDate" DATE NOT NULL,
    "endDate" DATE NOT NULL,
    "departmentId" UUID NOT NULL,
    "positionId" UUID NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,
    "deletedAt" TIMESTAMP(3),

    CONSTRAINT "jobs_pkey" PRIMARY KEY ("jobId")
);

-- CreateTable
CREATE TABLE "log_activities" (
    "logId" UUID NOT NULL,
    "userId" UUID,
    "entity" VARCHAR(100) NOT NULL,
    "entityId" UUID NOT NULL,
    "action" "LogAction" NOT NULL,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "log_activities_pkey" PRIMARY KEY ("logId")
);

-- CreateIndex
CREATE INDEX "jobs_departmentId_idx" ON "jobs"("departmentId");

-- CreateIndex
CREATE INDEX "jobs_positionId_idx" ON "jobs"("positionId");

-- CreateIndex
CREATE INDEX "jobs_jobType_idx" ON "jobs"("jobType");

-- CreateIndex
CREATE INDEX "jobs_startDate_endDate_idx" ON "jobs"("startDate", "endDate");

-- CreateIndex
CREATE INDEX "jobs_deletedAt_idx" ON "jobs"("deletedAt");

-- CreateIndex
CREATE INDEX "log_activities_userId_idx" ON "log_activities"("userId");

-- CreateIndex
CREATE INDEX "log_activities_entity_entityId_idx" ON "log_activities"("entity", "entityId");

-- CreateIndex
CREATE INDEX "log_activities_createdAt_idx" ON "log_activities"("createdAt");

-- CreateIndex
CREATE INDEX "applications_userId_idx" ON "applications"("userId");

-- CreateIndex
CREATE INDEX "applications_jobId_idx" ON "applications"("jobId");

-- CreateIndex
CREATE INDEX "applications_deletedAt_idx" ON "applications"("deletedAt");

-- CreateIndex
CREATE UNIQUE INDEX "applications_userId_jobId_key" ON "applications"("userId", "jobId");

-- CreateIndex
CREATE UNIQUE INDEX "departments_departmentName_key" ON "departments"("departmentName");

-- CreateIndex
CREATE INDEX "departments_deletedAt_idx" ON "departments"("deletedAt");

-- CreateIndex
CREATE INDEX "interviews_applicationId_idx" ON "interviews"("applicationId");

-- CreateIndex
CREATE INDEX "interviews_deletedAt_idx" ON "interviews"("deletedAt");

-- CreateIndex
CREATE INDEX "positions_departmentId_idx" ON "positions"("departmentId");

-- CreateIndex
CREATE INDEX "positions_deletedAt_idx" ON "positions"("deletedAt");

-- CreateIndex
CREATE UNIQUE INDEX "positions_positionName_departmentId_key" ON "positions"("positionName", "departmentId");

-- CreateIndex
CREATE UNIQUE INDEX "profiles_userId_key" ON "profiles"("userId");

-- CreateIndex
CREATE INDEX "profiles_deletedAt_idx" ON "profiles"("deletedAt");

-- CreateIndex
CREATE INDEX "users_deletedAt_idx" ON "users"("deletedAt");

-- CreateIndex
CREATE INDEX "users_isVerified_idx" ON "users"("isVerified");

-- AddForeignKey
ALTER TABLE "profiles" ADD CONSTRAINT "profiles_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users"("userId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "positions" ADD CONSTRAINT "positions_departmentId_fkey" FOREIGN KEY ("departmentId") REFERENCES "departments"("departmentId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "jobs" ADD CONSTRAINT "jobs_departmentId_fkey" FOREIGN KEY ("departmentId") REFERENCES "departments"("departmentId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "jobs" ADD CONSTRAINT "jobs_positionId_fkey" FOREIGN KEY ("positionId") REFERENCES "positions"("positionId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "applications" ADD CONSTRAINT "applications_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users"("userId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "applications" ADD CONSTRAINT "applications_jobId_fkey" FOREIGN KEY ("jobId") REFERENCES "jobs"("jobId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "interviews" ADD CONSTRAINT "interviews_applicationId_fkey" FOREIGN KEY ("applicationId") REFERENCES "applications"("applicationId") ON DELETE CASCADE ON UPDATE CASCADE;

-- AddForeignKey
ALTER TABLE "log_activities" ADD CONSTRAINT "log_activities_userId_fkey" FOREIGN KEY ("userId") REFERENCES "users"("userId") ON DELETE SET NULL ON UPDATE CASCADE;
