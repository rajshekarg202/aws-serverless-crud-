# AWS Serverless CRUD Application

## Project Overview

This project is a Serverless CRUD Application developed using AWS cloud services. The application allows users to create, read, update, and delete employee records through REST APIs.

The project demonstrates serverless architecture using AWS Lambda, API Gateway, and DynamoDB.

---

# AWS Services Used

- AWS Lambda
- API Gateway
- DynamoDB
- IAM
- CloudWatch

---

# Features

- Create Employee Record
- Read Employee Data
- Update Employee Details
- Delete Employee Record
- REST API Integration
- Serverless Backend Architecture

---

# Architecture

User Request → API Gateway → AWS Lambda → DynamoDB

---

# Technologies Used

- Python
- AWS Lambda
- Amazon DynamoDB
- API Gateway
- Postman
- GitHub

---

# DynamoDB Configuration

## Table Name
Employees

## Partition Key
employeeId

---

# API Methods

| Method | Description |
|---|---|
| POST | Create employee |
| GET | Get employee details |
| PUT | Update employee |
| DELETE | Delete employee |

---

# Sample POST Request

```json
{
  "name": "Raj",
  "role": "AWS Engineer"
}

Author

Rajshekar.G
