# DRF-Blog-App

A simple Django REST Framework (DRF) API for managing blog posts. This project demonstrates user registration, JWT authentication, role-based access, and CRUD operations for posts.


## **Features**

User registration (/api/register/)

JWT Authentication (/api/token/, /api/token/refresh/)

Blog posts management:

Create post (POST /api/posts/)

List all posts (GET /api/posts/)

Retrieve a single post (GET /api/posts/{id}/)

Full update (PUT /api/posts/{id}/)

Partial update (PATCH /api/posts/{id}/)

Delete post (DELETE /api/posts/{id}/)

Public access to read posts (GET endpoints work without authentication)

## **Setup Instructions**
1. Clone the Repository

git clone https://github.com/hebrohim07/DRF-Blog-App.git

2. Create and Activate a Virtual Environment

python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

3. Install Dependencies

pip install -r requirements.txt


4. Apply Migrations

python manage.py makemigrations
python manage.py migrate

5. Create Superuser (optional)

python manage.py createsuperuser

6. Run the Development Server

python manage.py runserver

The API is now available at:


http://127.0.0.1:8000/

API Endpoints

Endpoint	        Method	Description                 Auth Required?
/api/register/	    POST	Register a new user	        No

/api/token/	        POST	Obtain JWT token	          No
/api/token/refresh/	POST	Refresh JWT token	          No
/api/posts/	        GET	    List all posts	          No
/api/posts/     	  POST	Create a new post	          Yes
/api/posts/{id}/	  GET	  Retrieve a specific post	  No
/api/posts/{id}/	  PUT	    Full update of a post	    Yes
/api/posts/{id}/	  PATCH	Partial update of a post	  Yes
/api/posts/{id}/	  DELETE	Delete a post	            Yes


Testing the API
Use Postman for requests.

Include Authorization: Bearer <your_token> for protected endpoints.

Ensure trailing slashes / in URLs for PATCH, PUT, DELETE requests to avoid runtime errors.
>>>>>>> 06a65ea... Initial commit: DRF-Blog-App
