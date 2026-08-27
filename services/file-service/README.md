Python Environment Setup

Navigate to the File Service:

cd services\file-service

Create a virtual environment:

python -m venv .venv

Activate it:

.\.venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

Run the Application

From:

services\file-service

Activate the virtual environment:

.\.venv\Scripts\Activate.ps1

Run FastAPI:

uvicorn app.main:app --reload

The application will be available at:

http://127.0.0.1:8000

Swagger UI:

http://127.0.0.1:8000/docs

OpenAPI specification:

http://127.0.0.1:8000/openapi.json