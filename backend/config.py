# Database and app configuration
class Config:
    # MySQL connection details
    DB_HOST = "localhost"
    DB_USER = "root"
    DB_PASSWORD = "root"          # change to your MySQL password
    DB_NAME = "quickkirana"
    DB_PORT = 3306

    # Flask session secret
    SECRET_KEY = "quickkirana_secret_key_2026"

    # Upload folder for product images (optional)
    UPLOAD_FOLDER = "static/uploads"

    # Session lifetime
    SESSION_PERMANENT = False