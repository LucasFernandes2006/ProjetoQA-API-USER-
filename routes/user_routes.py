from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from database import db
from models.user_model import User

user_bp = Blueprint("users", __name__)


def _require_admin():
    """Helper: retorna erro se o usuário atual não for admin."""
    claims = get_jwt()
    if claims.get("role") != "admin":
        return jsonify({"error": "Acesso negado. Apenas administradores podem realizar esta ação."}), 403
    return None


# ─────────────────────────────────────────────
# Rotas do próprio usuário autenticado
# ─────────────────────────────────────────────

@user_bp.route("/me", methods=["GET"])
@jwt_required()
def get_me():
    """Retorna o perfil do usuário autenticado."""
    user_id = get_jwt_identity()
    user = db.session.get(User, int(user_id))
    if not user:
        return jsonify({"error": "Usuário não encontrado."}), 404
    return jsonify({"user": user.to_dict()}), 200


@user_bp.route("/me", methods=["PUT"])
@jwt_required()
def update_me():
    """
    Edita o perfil do usuário autenticado.
    Body (JSON) — todos opcionais:
      - name     (str)
      - email    (str)
      - password (str, mín. 6 caracteres)
    """
    user_id = get_jwt_identity()
    user = db.session.get(User, int(user_id))
    if not user:
        return jsonify({"error": "Usuário não encontrado."}), 404

    data = request.get_json(silent=True) or {}
    updated = False

    if "name" in data:
        name = str(data["name"]).strip()
        if not name:
            return jsonify({"error": "O campo 'name' não pode ser vazio."}), 400
        user.name = name
        updated = True

    if "email" in data:
        email = str(data["email"]).strip().lower()
        if not email:
            return jsonify({"error": "O campo 'email' não pode ser vazio."}), 400
        # Verifica se o novo e-mail já pertence a outro usuário
        existing = User.query.filter_by(email=email).first()
        if existing and existing.id != user.id:
            return jsonify({"error": "Este e-mail já está em uso."}), 409
        user.email = email
        updated = True

    if "password" in data:
        password = str(data["password"])
        if len(password) < 6:
            return jsonify({"error": "A senha deve ter pelo menos 6 caracteres."}), 400
        user.set_password(password)
        updated = True

    if not updated:
        return jsonify({"message": "Nenhum campo válido foi fornecido para atualização."}), 400

    db.session.commit()
    return jsonify({
        "message": "Perfil atualizado com sucesso!",
        "user": user.to_dict(),
    }), 200


@user_bp.route("/me", methods=["DELETE"])
@jwt_required()
def delete_me():
    """Deleta a conta do usuário autenticado."""
    user_id = get_jwt_identity()
    user = db.session.get(User, int(user_id))
    if not user:
        return jsonify({"error": "Usuário não encontrado."}), 404

    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "Conta deletada com sucesso."}), 200


# ─────────────────────────────────────────────
# Rotas administrativas (apenas role=admin)
# ─────────────────────────────────────────────

@user_bp.route("/", methods=["GET"])
@jwt_required()
def list_users():
    """
    Lista todos os usuários (somente admin).
    Query params opcionais:
      - page  (int, padrão 1)
      - limit (int, padrão 10, máx. 100)
    """
    err = _require_admin()
    if err:
        return err

    page = max(1, request.args.get("page", 1, type=int))
    limit = min(100, max(1, request.args.get("limit", 10, type=int)))

    pagination = User.query.order_by(User.id).paginate(page=page, per_page=limit, error_out=False)

    return jsonify({
        "users": [u.to_dict() for u in pagination.items],
        "total": pagination.total,
        "page": page,
        "pages": pagination.pages,
        "limit": limit,
    }), 200


@user_bp.route("/<int:user_id>", methods=["GET"])
@jwt_required()
def get_user(user_id):
    """Retorna um usuário pelo ID (somente admin)."""
    err = _require_admin()
    if err:
        return err

    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"error": "Usuário não encontrado."}), 404
    return jsonify({"user": user.to_dict()}), 200


@user_bp.route("/<int:user_id>", methods=["DELETE"])
@jwt_required()
def delete_user(user_id):
    """Deleta um usuário pelo ID (somente admin)."""
    err = _require_admin()
    if err:
        return err

    user = db.session.get(User, user_id)
    if not user:
        return jsonify({"error": "Usuário não encontrado."}), 404

    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": f"Usuário ID {user_id} deletado com sucesso."}), 200
