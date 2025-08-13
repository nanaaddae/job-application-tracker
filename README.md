# job-application-tracker

# DevBoard – Job Application Tracker

DevBoard is a full-stack web application built with **Django REST Framework** (backend) and **React** (frontend) that helps you track your job applications.  
It supports authentication, CRUD operations, search/filter, and CSV export.

---

## 🚀 Features
- **User Authentication** (JWT-based login/register/logout)
- **Add/Edit/Delete Job Applications**
- **Track Company, Location, Application Date, Status, and Notes**
- **Search & Filter by job title, company, or status**
- **CSV Export** of all your job applications
- **Protected Routes** – data is only accessible to logged-in users
- **Responsive Design** with TailwindCSS

---

## 🛠️ Tech Stack
**Frontend:**
- React
- Axios (API calls)
- React Router
- TailwindCSS

**Backend:**
- Django
- Django REST Framework
- SimpleJWT (JWT Authentication)
- SQLite 
---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/nanaaddae/job-application-tracker.git
cd devboard
```
### 2. Backend Setup (Django)

```
cd devboard-backend
python -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Start server
python manage.py runserver
```
### 3. Frontend Setup (React)
```
cd ../devboard-frontend
npm install
npm start
```

