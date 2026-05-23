from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from database import db
from models.user_model import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    """
    Cadastrar novo usuário.
    Body (JSON):
      - name    (str, obrigatório)
      - email   (str, obrigatório, único)
      - password (str, obrigatório, mín. 6 caracteres)
      - role    (str, opcional: "user" | "admin", padrão "user")
    """
    data = request.get_json(silent=True) or {}

    # Validações
    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))
    role = str(data.get("role", "user")).strip().lower()

    if not name:
        return jsonify({"error": "O campo 'name' é obrigatório."}), 400
    if not email:
        return jsonify({"error": "O campo 'email' é obrigatório."}), 400
    if not password or len(password) < 6:
        return jsonify({"error": "A senha deve ter pelo menos 6 caracteres."}), 400
    if role not in ("user", "admin"):
        return jsonify({"error": "O campo 'role' deve ser 'user' ou 'admin'."}), 400

    # Verifica duplicata
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Este e-mail já está cadastrado."}), 409

    # Cria usuário
    user = User(name=name, email=email, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "Usuário cadastrado com sucesso!",
        "user": user.to_dict(),
    }), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    """
    Login do usuário.
    Body (JSON):
      - email    (str, obrigatório)
      - password (str, obrigatório)
    Retorna token JWT de acesso válido por 2 horas.
    """
    data = request.get_json(silent=True) or {}

    email = str(data.get("email", "")).strip().lower()
    password = str(data.get("password", ""))

    if not email or not password:
        return jsonify({"error": "E-mail e senha são obrigatórios."}), 400

    user = User.query.filter_by(email=email).first()

    if not user or not user.check_password(password):
        return jsonify({"error": "E-mail ou senha inválidos."}), 401

    # Cria token JWT com identity = id do usuário e claims extras
    access_token = create_access_token(
        identity=str(user.id),
        additional_claims={"role": user.role, "name": user.name},
    )

    return jsonify({
        "message": "Login realizado com sucesso!",
        "access_token": access_token,
        "token_type": "Bearer",
        "user": user.to_dict(),
    }), 200
