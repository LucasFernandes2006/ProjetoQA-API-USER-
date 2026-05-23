import requests
import uuid

BASE_URL = "http://localhost:5000"


def test_register_novo_usuario():
    """
    Verifica se a API cadastra um novo usuário corretamente
    e retorna status 201 com os dados esperados.
    """
    email_unico = f"teste_{uuid.uuid4().hex[:8]}@exemplo.com"

    payload = {
        "name": "Usuário de Teste",
        "email": email_unico,
        "password": "senha123",
        "role": "user"
    }

    response = requests.post(f"{BASE_URL}/api/auth/register", json=payload)


    assert response.status_code == 201, f"Esperado 201, recebeu {response.status_code}"

    data = response.json()
    assert "message" in data, "Resposta não contém o campo 'message'"
    assert "user" in data, "Resposta não contém o campo 'user'"
    assert data["user"]["email"] == email_unico, "E-mail retornado não confere"
    assert data["user"]["name"] == "Usuário de Teste", "Nome retornado não confere"
    assert data["user"]["role"] == "user", "Role retornado não confere"

    print(f"✅ Teste 1 passou — Usuário '{email_unico}' cadastrado com sucesso!")



def test_login_usuario():
    """
    Registra um usuário e em seguida faz login,
    verificando se a API retorna status 200 e um token JWT válido.
    """

    email_unico = f"login_{uuid.uuid4().hex[:8]}@exemplo.com"

    requests.post(f"{BASE_URL}/api/auth/register", json={
        "name": "Usuário Login",
        "email": email_unico,
        "password": "minhasenha123",
    })


    payload_login = {
        "email": email_unico,
        "password": "minhasenha123"
    }

    response = requests.post(f"{BASE_URL}/api/auth/login", json=payload_login)


    assert response.status_code == 200, f"Esperado 200, recebeu {response.status_code}"


    data = response.json()
    assert "access_token" in data, "Resposta não contém 'access_token'"
    assert "user" in data, "Resposta não contém o campo 'user'"
    assert data["token_type"] == "Bearer", "Tipo de token deveria ser 'Bearer'"
    assert len(data["access_token"]) > 0, "Token JWT está vazio"

    print(f"✅ Teste 2 passou — Login de '{email_unico}' realizado, token JWT recebido")


if __name__ == "__main__":
    test_register_novo_usuario()
    test_login_usuario()
    print("\n🎉 Todos os testes passaram!")