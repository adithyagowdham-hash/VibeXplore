"""
Tests for authentication endpoints
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db
from app.models import User

# Test database URL (use SQLite for testing)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_database():
    """Setup and teardown test database"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_root_endpoint():
    """Test root endpoint returns correct response"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to VibeXplore API"
    assert response.json()["status"] == "healthy"


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_user_signup():
    """Test user signup with valid credentials"""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "test@example.com",
            "password": "password123"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["role"] == "user"
    assert "id" in data


def test_duplicate_signup():
    """Test signup with existing email fails"""
    # First signup
    client.post(
        "/api/auth/signup",
        json={
            "email": "duplicate@example.com",
            "password": "password123"
        }
    )
    
    # Try duplicate signup
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "duplicate@example.com",
            "password": "password456"
        }
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]


def test_user_login():
    """Test user login with valid credentials"""
    # First signup
    client.post(
        "/api/auth/signup",
        json={
            "email": "login@example.com",
            "password": "password123"
        }
    )
    
    # Then login
    response = client.post(
        "/api/auth/login",
        json={
            "email": "login@example.com",
            "password": "password123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_credentials():
    """Test login with invalid credentials fails"""
    # Signup first
    client.post(
        "/api/auth/signup",
        json={
            "email": "user@example.com",
            "password": "correctpassword"
        }
    )
    
    # Try login with wrong password
    response = client.post(
        "/api/auth/login",
        json={
            "email": "user@example.com",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]


def test_login_nonexistent_user():
    """Test login with non-existent email fails"""
    response = client.post(
        "/api/auth/login",
        json={
            "email": "nonexistent@example.com",
            "password": "password123"
        }
    )
    assert response.status_code == 401


def test_admin_signup():
    """Test admin signup"""
    response = client.post(
        "/api/auth/admin/signup",
        json={
            "email": "admin@example.com",
            "password": "adminpass123"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "admin@example.com"
    assert data["role"] == "admin"


def test_weak_password():
    """Test signup with weak password fails validation"""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "weak@example.com",
            "password": "123"  # Too short
        }
    )
    assert response.status_code == 422  # Validation error


def test_invalid_email():
    """Test signup with invalid email fails validation"""
    response = client.post(
        "/api/auth/signup",
        json={
            "email": "not-an-email",
            "password": "password123"
        }
    )
    assert response.status_code == 422  # Validation error