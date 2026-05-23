import os
from datetime import timedelta


class Config:
    # Banco de dados SQLite (arquivo local, sem instalação extra)
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'users.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Chave secreta JWT (em produção, use variável de ambiente!)
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "super-secret-key-change-in-production")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=2)

    # Chave Flask
    SECRET_KEY = os.environ.get("SECRET_KEY", "flask-secret-key-change-in-production")
