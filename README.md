# Student CRUD API with FastAPI and DynamoDB

A simple student management system built with FastAPI and AWS DynamoDB.

## Project Structure

```
basic_dynomodb/
├── main.py           # FastAPI application with CRUD endpoints
├── models.py         # Pydantic models for Student
├── database.py       # DynamoDB connection and operations
├── requirements.txt  # Python dependencies
└── README.md        # This file
```

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure AWS Credentials

Make sure you have AWS credentials configured. You can do this by:

**Option A: Using AWS CLI**
```bash
aws configure
```

**Option B: Setting Environment Variables**
```bash
set AWS_ACCESS_KEY_ID=your_access_key
set AWS_SECRET_ACCESS_KEY=your_secret_key
set AWS_DEFAULT_REGION=us-east-1
```

### 3. Run the Application

**Option A: Simple Python command (recommended)**
```bash
python main.py
```

**Option B: Using uvicorn directly**
```bash
uvicorn main:app --reload
```

The API will be available at:
- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

## API Endpoints

### Health Check
- **GET** `/` - Check if API is running

### Create Student
- **POST** `/students`
- Body (student_id is optional and will be auto-generated if not provided):
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "age": 20,
  "major": "Computer Science"
}
```
- Or with custom student_id:
```json
{
  "student_id": "S001",
  "name": "John Doe",
  "email": "john@example.com",
  "age": 20,
  "major": "Computer Science"
}
```

### Get All Students
- **GET** `/students`

### Get Student by ID
- **GET** `/students/{student_id}`

### Update Student
- **PUT** `/students/{student_id}`
- Body (all fields optional):
```json
{
  "name": "Jane Doe",
  "email": "jane@example.com",
  "age": 21,
  "major": "Data Science"
}
```

### Delete Student
- **DELETE** `/students/{student_id}`

## Example Usage

### Using cURL

**Create a student (with auto-generated ID):**
```bash
curl -X POST "http://localhost:8000/students" -H "Content-Type: application/json" -d "{\"name\":\"John Doe\",\"email\":\"john@example.com\",\"age\":20,\"major\":\"Computer Science\"}"
```

**Create a student (with custom ID):**
```bash
curl -X POST "http://localhost:8000/students" -H "Content-Type: application/json" -d "{\"student_id\":\"S001\",\"name\":\"John Doe\",\"email\":\"john@example.com\",\"age\":20,\"major\":\"Computer Science\"}"
```

**Get all students:**
```bash
curl "http://localhost:8000/students"
```

**Get a specific student:**
```bash
curl "http://localhost:8000/students/S001"
```

**Update a student:**
```bash
curl -X PUT "http://localhost:8000/students/S001" -H "Content-Type: application/json" -d "{\"age\":21}"
```

**Delete a student:**
```bash
curl -X DELETE "http://localhost:8000/students/S001"
```

## Notes

- The DynamoDB table "Students" will be automatically created on first run
- The table uses `student_id` as the primary key
- **student_id is auto-generated using UUID if not provided in the request**
- You can still provide a custom student_id if needed
- Billing mode is set to PAY_PER_REQUEST (on-demand)
- Change the region in `database.py` if needed (default: us-east-1)

## For Local Development

To use DynamoDB Local instead of AWS:

1. Install and run DynamoDB Local
2. In `database.py`, uncomment the endpoint_url line:
```python
dynamodb = boto3.resource(
    'dynamodb',
    region_name='us-east-1',
    endpoint_url='http://localhost:8000'  # Uncomment this line
)
```
