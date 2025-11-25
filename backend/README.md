# VibeXplore Backend API

FastAPI backend for VibeXplore - A personalized travel and reservation system for pilgrims and cultural tourists.

## Tech Stack

- **Framework**: FastAPI
- **Database**: MySQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (JSON Web Tokens) with bcrypt
- **Python Version**: 3.8+

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database configuration and session
│   ├── models.py            # SQLAlchemy database models
│   ├── schemas.py           # Pydantic schemas for validation
│   ├── auth.py              # Authentication utilities (JWT, password hashing)
│   └── routers/
│       ├── __init__.py
│       └── auth.py          # Authentication routes (signup, login)
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
└── README.md               # This file
```

## Database Schema

### Users Table
- `id`: Primary key
- `email`: Unique email address
- `password_hash`: Bcrypt hashed password
- `role`: Enum (user/admin)
- `preferences`: JSON field for user preferences
- `failed_login_attempts`: Counter for security
- `account_locked`: Boolean flag for account locking
- `created_at`, `updated_at`: Timestamps

### Locations Table
- `id`: Primary key
- `name`: Location name
- `type`: Enum (temple/tourist)
- `description`: Text description
- `latitude`, `longitude`: GPS coordinates
- `opening_hours`: Operating hours
- `entry_fees`: Entry cost
- `significance`: Historical/cultural significance
- `city`, `state`: Location details
- `image_url`: Image reference
- `created_at`, `updated_at`: Timestamps

### Itineraries Table
- `id`: Primary key
- `user_id`: Foreign key to Users
- `title`: Itinerary name
- `total_budget`: Budget amount
- `created_at`, `updated_at`: Timestamps

### Itinerary Items Table
- `id`: Primary key
- `itinerary_id`: Foreign key to Itineraries
- `location_id`: Foreign key to Locations
- `planned_time`: Scheduled visit time
- `sequence_order`: Order in itinerary
- `notes`: Additional notes
- `created_at`: Timestamp

### Bookings Table
- `id`: Primary key
- `user_id`: Foreign key to Users
- `service_type`: Enum (transport/hotel/tour)
- `service_name`: Service name
- `service_details`: JSON field for details
- `total_amount`: Booking cost
- `status`: Enum (pending/confirmed/cancelled/completed)
- `payment_ref`: Razorpay payment reference
- `booking_date`: Scheduled date
- `created_at`, `updated_at`: Timestamps

## Setup Instructions

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE vibexplore CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 3. Environment Configuration

Copy the example environment file and configure:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

```env
DATABASE_URL=mysql+mysqlconnector://username:password@localhost:3306/vibexplore
SECRET_KEY=your-secure-secret-key-here
FRONTEND_URL=http://localhost:3000
GOOGLE_MAPS_API_KEY=your-google-maps-api-key
RAZORPAY_KEY_ID=your-razorpay-key-id
RAZORPAY_KEY_SECRET=your-razorpay-key-secret
```

### 4. Run the Application

```bash
# From the backend directory
python -m app.main

# Or using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

### 5. Access API Documentation

FastAPI provides automatic interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Authentication

#### POST `/api/auth/signup`
Register a new user account.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "role": "user",
  "preferences": {},
  "created_at": "2024-01-01T00:00:00"
}
```

#### POST `/api/auth/login`
Authenticate and receive JWT token.

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Features:**
- Account locking after 5 failed login attempts
- JWT token with 24-hour expiration
- Role-based access control (user/admin)

#### POST `/api/auth/admin/signup`
Register a new admin account (for development only).

### Health Check

#### GET `/`
API root endpoint.

#### GET `/health`
Health check endpoint for monitoring.

## Authentication Flow

1. **Signup**: User creates account with email and password
2. **Password Hashing**: Password is hashed using bcrypt before storage
3. **Login**: User provides credentials
4. **Validation**: System verifies credentials
5. **Token Generation**: JWT token generated with user info and role
6. **Authorization**: Token included in subsequent requests as Bearer token

### Using JWT Token

Include the token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Security Features

- **Password Hashing**: Bcrypt with automatic salt generation
- **JWT Tokens**: Secure token-based authentication
- **Account Locking**: Automatic lock after 5 failed login attempts
- **Role-Based Access**: User and Admin roles
- **CORS Configuration**: Controlled cross-origin access
- **Environment Variables**: Sensitive data in .env file

## Development

### Running Tests

```bash
pytest
```

### Database Migrations

Using Alembic for database migrations:

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

## Phase 1 Completion

Phase 1 implements:
- ✅ FastAPI project structure
- ✅ MySQL database connection with SQLAlchemy
- ✅ User authentication module with:
  - Email and password input
  - Credential verification
  - JWT token generation
  - Account locking after 5 failed attempts
  - Role differentiation (user/admin)
- ✅ Complete database schema for all entities
- ✅ Password encryption with bcrypt
- ✅ CORS configuration for frontend integration

## Next Phases

- **Phase 2**: Location management and search APIs
- **Phase 3**: Route planning with Google Maps integration
- **Phase 4**: Frontend React components
- **Phase 5**: Razorpay payment integration

## Support

For issues or questions, please refer to the project documentation or contact the development team.