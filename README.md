# Recordacion

Recordacion is a Django web application for managing and sharing records. Users can add their records with images and descriptions, and administrators can approve them for public viewing.

## Features

- User-friendly record submission with title, description, and images
- Preview image support for each record
- Multiple images per record support
- Admin approval system for record moderation
- Automatic timestamp tracking (created/updated)
- Django admin interface for record management

## Technologies Used

- Django 5.2.7
- Python 3.13
- SQLite (database)

## Setup Instructions

### 1. Clone the repository
```bash
git clone <repository-url>
cd recordacion
```

### 2. Create and activate virtual environment
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\activate.bat

# Activate virtual environment (Linux/Mac)
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create admin user
```bash
python manage.py create-admin-user
```
This will create a superuser with:
- Username: admin
- Password: admin
- Email: admin@example.com

### 6. Start the development server
```bash
python manage.py runserver
```

### 7. Access the application
- Main application: http://127.0.0.1:8000/
- Admin interface: http://127.0.0.1:8000/admin/

## Usage

### For Users
- Users can submit new records through the web interface
- Each record includes a title, description, preview image, and multiple supporting images
- Records are visible to all users once approved by an administrator

### For Administrators
- Access the admin interface using the admin credentials
- Review and approve pending records
- Manage all record entries and images
- Track which administrator approved each record

## Project Structure

```
recordacion/
├── recordacion/          # Main Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py       # Project configuration
│   ├── urls.py          # Main URL configuration
│   └── wsgi.py
├── records/              # Records app
│   ├── management/
│   │   └── commands/
│   │       └── create-admin-user.py  # Custom management command
│   ├── migrations/       # Database migrations
│   ├── __init__.py
│   ├── admin.py         # Admin interface configuration
│   ├── apps.py
│   ├── models.py        # Database models
│   ├── tests.py
│   └── views.py
├── media/               # Uploaded images (created automatically)
├── .venv/              # Virtual environment
├── manage.py           # Django management script
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Database Models

### RecordEntry
- `title`: Record title (CharField)
- `description`: Detailed description (TextField)
- `preview_image`: Preview image (ImageField, optional)
- `images`: Multiple images (ManyToMany with RecordImage)
- `created_at`: Auto-generated timestamp
- `updated_at`: Auto-updated timestamp
- `is_approved`: Approval status (BooleanField)
- `approved_by`: Admin user who approved (ForeignKey to User)

### RecordImage
- `image`: Image file (ImageField)
- `created_at`: Auto-generated timestamp

## Development Notes

- The project uses SQLite for development, which is suitable for small to medium applications
- Media files are stored in the `media/` directory
- The custom management command `create-admin-user` simplifies admin user creation
- All timestamps are handled automatically by Django
- The admin interface provides comprehensive record management capabilities

## Docker Deployment

### Prerequisites
- Docker installed on your system
- Docker Compose (optional, for easier management)

### Building and Running with Docker

#### 1. Build the Docker image
```bash
docker build -t recordacion .
```

#### 2. Run the container

**For Linux/macOS:**
```bash
docker run -d \
  --name recordacion-app \
  -p 8000:8000 \
  -v $(pwd)/db:/app/db \
  -v $(pwd)/media:/app/media \
  -e CONTAINER_NAME=recordacion \
  recordacion
```

**For Windows PowerShell:**
```powershell
docker run -d --name recordacion-app -p 8000:8000 -v "${PWD}/db:/app/db" -v "${PWD}/media:/app/media" -e CONTAINER_NAME=recordacion recordacion
```

**For Windows Command Prompt:**
```cmd
docker run -d --name recordacion-app -p 8000:8000 -v "%cd%/db:/app/db" -v "%cd%/media:/app/media" -e CONTAINER_NAME=recordacion recordacion
```

#### 3. Access the application
- Main application: http://localhost:8000/
- Admin interface: http://localhost:8000/admin/

### Docker Compose (Recommended)

Create a `docker-compose.yml` file:

```yaml
version: '3.8'

services:
  recordacion:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./db:/app/db
      - ./media:/app/media
    environment:
      - CONTAINER_NAME=recordacion
      - DEBUG=False
      - SECRET_KEY=your-secret-key-here
    restart: unless-stopped
```

Then run:
```bash
docker-compose up -d
```

### Container Management Commands

#### Stop and remove existing container
If you get a "container name is already in use" error:

**Windows PowerShell:**
```powershell
docker stop recordacion-app
docker rm recordacion-app
```

**Windows Command Prompt:**
```cmd
docker stop recordacion-app
docker rm recordacion-app
```

#### View container logs
```bash
docker logs recordacion-app
```

#### Stop the container
```bash
docker stop recordacion-app
```

#### Remove the container
```bash
docker rm recordacion-app
```

## Как остановить Docker (How to stop Docker)

### Остановка конкретного контейнера
```bash
docker stop recordacion-app
```

### Полная остановка и удаление контейнера
```bash
docker stop recordacion-app
docker rm recordacion-app
```

### Остановка всех запущенных контейнеров
```bash
docker stop $(docker ps -q)
```

### Удаление всех контейнеров
```bash
docker rm $(docker ps -aq)
```

### Если используется Docker Compose
```bash
docker-compose down
```

### Остановка Docker Desktop (Windows)
1. Нажмите правой кнопкой мыши на иконку Docker в системном трее
2. Выберите "Quit Docker Desktop"

### Проверка статуса контейнеров
```bash
docker ps
```

### Просмотр всех контейнеров (включая остановленные)
```bash
docker ps -a
```

### Environment Variables for Cloud.ru Container Apps

When deploying to Cloud.ru Container Apps, set the following environment variables:

- `CONTAINER_NAME`: Your container app name (provided by Cloud.ru)
- `DEBUG`: Set to `False` for production
- `SECRET_KEY`: Generate a secure secret key for production

### Docker Configuration Details

The Docker setup includes:

- **Base Image**: `python:3.13.9-bookworm` (official Python image)
- **Non-privileged User**: Created with UID 1000 for security
- **Database**: SQLite database stored in `./db` directory
- **Media Files**: Stored in `./media` directory
- **Static Files**: Collected to `./staticfiles` directory
- **Initialization**: Automatically runs migrations, creates admin user, and fills sample data

### Container Initialization

The container automatically performs these steps on startup:
1. Runs Django migrations
2. Creates admin user (username: admin, password: admin)
3. Fills database with sample records
4. Starts the Django development server

### Production Considerations

For production deployment:
1. Set `DEBUG=False`
2. Use a secure `SECRET_KEY`
3. Consider using PostgreSQL instead of SQLite for better performance
4. Use a production WSGI server like Gunicorn (already included in requirements.txt)
5. Configure proper logging and monitoring