# SocialPilot 🚀
### Your All-in-One Social Media Management Platform

SocialPilot is a social media management platform designed to help users manage their social media presence from one place. It provides tools to create and schedule posts, manage social accounts, organize campaigns, track analytics, and collaborate with team members.

## ✨ Features

- **Dashboard** – View an overview of your social media activities.
- **Post Management** – Create, edit, and manage social media posts.
- **Post Scheduling** – Schedule content for publishing.
- **Social Account Integration** – Connect and manage social media accounts.
- **Campaign Management** – Organize and manage marketing campaigns.
- **Analytics** – Monitor social media performance and engagement.
- **Team Collaboration** – Manage teams, members, and invitations.
- **Notifications** – Stay updated with important activities.
- **User Authentication** – Secure registration and login.
- **Admin Dashboard** – Manage users and platform activities.

## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- JavaScript
- CSS

### Backend
- Python
- FastAPI
- SQLAlchemy
- Alembic

### Database
- PostgreSQL

### Tools & Integrations
- Git and GitHub
- OAuth authentication
- Social media platform APIs

## 📁 Project Structure

```text
SocialPilot/
│
├── backend/
│   ├── app/
│   │   ├── core/
│   │   ├── database/
│   │   ├── dependencies/
│   │   ├── integrations/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── scheduler/
│   ├── alembic/
│   ├── requirements.txt
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── routes/
│   │   ├── services/
│   │   └── assets/
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Himaja571/SocialPilot.git
cd SocialPilot
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
```

Create and activate a virtual environment.

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using the provided example:

```powershell
Copy-Item .env.example .env
```

Configure your environment variables, including database credentials, secret keys, and any required API credentials.

Run database migrations:

```bash
alembic upgrade head
```

Start the backend server:

```bash
uvicorn app.main:app --reload
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file using `.env.example` if provided, and configure the required frontend environment variables.

Start the development server:

```bash
npm run dev
```

Open the local URL displayed in your terminal (usually `http://localhost:5173`).

## 🔐 Environment Variables

The application requires environment configuration for:

- Database connection
- Authentication and security keys
- Backend API URL
- Social media API credentials
- OAuth client IDs and secrets

Use the `.env.example` files as templates. Never commit actual `.env` files or expose API keys, passwords, or secret tokens.

## 🚀 Future Enhancements

- Advanced analytics and reporting
- More social media platform integrations
- Improved content recommendations
- Enhanced scheduling and automation
- Advanced team collaboration features

## 👩‍💻 Author

**Himaja**

GitHub: [@Himaja571](https://github.com/Himaja571)

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

⭐ If you find this project interesting, consider giving it a star!
