"""
API de Gerenciamento de Usuários
================================
Endpoints disponíveis:
  POST   /api/auth/register     - Cadastrar novo usuário
  POST   /api/auth/login        - Login e obter token JWT
  GET    /api/users/me          - Ver perfil do usuário logado
  PUT    /api/users/me          - Editar perfil do usuário logado
  DELETE /api/users/me          - Deletar conta do usuário logado
  GET    /api/users             - Listar todos os usuários (admin)
  GET    /api/users/<id>        - Ver qualquer usuário (admin)
  DELETE /api/users/<id>        - Deletar qualquer usuário (admin)
  GET    /api/health            - Health check da API
"""

from flask import Flask
from flask_jwt_extended import JWTManager
from database import db
from config import Config
from routes.auth_routes import auth_bp
from routes.user_routes import user_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Inicializa extensões
    db.init_app(app)
    JWTManager(app)

    # Registra blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(user_bp, url_prefix="/api/users")

    # Health check
    @app.route("/api/health", methods=["GET"])
    def health():
        return {"status": "ok", "message": "API de Usuários está funcionando!"}, 200

    # Cria tabelas no banco ao iniciar
    with app.app_context():
        db.create_all()

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="0.0.0.0", port=5000)
