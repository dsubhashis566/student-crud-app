docker build -t student-crud-api .

docker run -p 8001:8001 student-crud-api

docker run -p 8001:8001 -e AWS_ACCESS_KEY_ID=your_access_key -e AWS_SECRET_ACCESS_KEY=your_secret_key -e AWS_DEFAULT_REGION=us-east-1 student-crud-api