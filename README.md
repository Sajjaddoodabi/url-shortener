# URL Shortener Service

A simple and efficient URL shortening service built with FastAPI and Redis.

## Features

- Fast URL shortening using Base62 encoding
- Maximum 5-character short codes
- Redis as primary storage and cache
- Atomic counter for unique ID generation
- RESTful API with automatic validation
- Docker support for easy deployment
- Comprehensive test coverage

## Technical Stack

- **Framework**: FastAPI
- **Storage**: Redis
- **Encoding**: Base62 (a-z, A-Z, 0-9)
- **Testing**: pytest + httpx
- **Containerization**: Docker + Docker Compose

## Project Structure

```
url_shortener/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration using pydantic-settings
│   ├── schemas.py           # Pydantic models for request/response
│   ├── services/
│   │   ├── __init__.py
│   │   ├── base62.py        # Base62 encoding/decoding
│   │   └── shortener.py     # URL shortening business logic
│   ├── repositories/
│   │   ├── __init__.py
│   │   └── redis_repo.py    # Redis data access layer
│   └── api/
│       ├── __init__.py
│       └── routes.py        # API endpoints
├── tests/
│   ├── __init__.py
│   ├── test_base62.py       # Base62 encoding tests
│   └── test_api.py          # API endpoint tests
├── docker-compose.yml       # Docker Compose configuration
├── Dockerfile               # Application container definition
├── requirements.txt         # Python dependencies
└── README.md
```

## Installation

### Using Docker (Recommended)

1. Clone the repository:
```bash
git clone <repository-url>
cd url-shortener
```

2. Start the services:
```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`

### Local Development

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Start Redis:
```bash
docker run -d -p 6379:6379 redis:7-alpine
```

3. Run the application:
```bash
uvicorn app.main:app --reload
```

## API Documentation

### Endpoints

#### 1. Shorten URL

**POST** `/shorten`

Create a shortened URL.

**Request Body:**
```json
{
  "original_url": "https://www.example.com"
}
```

**Response (201 Created):**
```json
{
  "short_code": "b",
  "short_url": "http://localhost:8000/b",
  "original_url": "https://www.example.com/"
}
```

**Error Responses:**
- `422 Unprocessable Entity`: Invalid URL format
- `503 Service Unavailable`: Redis connection error

#### 2. Redirect to Original URL

**GET** `/{short_code}`

Redirect to the original URL.

**Response:**
- `307 Temporary Redirect`: Redirects to original URL
- `404 Not Found`: Short code not found
- `503 Service Unavailable`: Redis connection error

#### 3. Health Check

**GET** `/`

Check if the service is running.

**Response (200 OK):**
```json
{
  "message": "URL Shortener API is running"
}
```

### Interactive API Documentation

Once the service is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Usage Examples

### Using cURL

**Shorten a URL:**
```bash
curl -X POST "http://localhost:8000/shorten" \
  -H "Content-Type: application/json" \
  -d '{"original_url": "https://www.example.com"}'
```

**Access shortened URL:**
```bash
curl -L "http://localhost:8000/b"
```

### Using Python

```python
import httpx

# Shorten a URL
response = httpx.post(
    "http://localhost:8000/shorten",
    json={"original_url": "https://www.example.com"}
)
data = response.json()
print(f"Short URL: {data['short_url']}")

# Access the short URL (will redirect)
redirect_response = httpx.get(data['short_url'], follow_redirects=True)
print(f"Redirected to: {redirect_response.url}")
```

## Configuration

Configuration is managed through environment variables or a `.env` file:

```env
REDIS_URL=redis://localhost:6379
BASE_URL=http://localhost:8000
```

## Running Tests

### All tests:
```bash
pytest
```

### With coverage:
```bash
pytest --cov=app tests/
```

### Specific test file:
```bash
pytest tests/test_base62.py -v
pytest tests/test_api.py -v
```

## How It Works

1. **ID Generation**: When a URL is shortened, Redis INCR atomically generates a unique sequential ID
2. **Base62 Encoding**: The numeric ID is encoded to Base62, creating a short alphanumeric code
3. **Storage**: The mapping between short code and original URL is stored in Redis with key pattern `url:{short_code}`
4. **Retrieval**: When accessing a short URL, the code is looked up in Redis and redirects to the original URL

### Base62 Encoding

Base62 uses characters: `abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789`

Examples:
- ID `0` → `a`
- ID `61` → `9`
- ID `62` → `ba`
- ID `916,132,832` → 5-character code (fits within maximum length)

With 5 characters, Base62 can encode up to 916,132,832 unique URLs.

## Error Handling

- **Invalid URL (422)**: Returns validation error with details
- **URL Not Found (404)**: Returns `{"detail": "URL not found"}`
- **Redis Unavailable (503)**: Returns `{"detail": "Service temporarily unavailable"}`

## Development

### Code Structure

- **config.py**: Centralized configuration using pydantic-settings
- **base62.py**: Pure functions for encoding/decoding
- **redis_repo.py**: Data access layer with async Redis operations
- **shortener.py**: Business logic for URL shortening
- **routes.py**: API endpoint definitions
- **main.py**: Application initialization and lifespan management

### Adding Features

To extend the service:
1. Add new repository methods in `redis_repo.py`
2. Implement business logic in `shortener.py`
3. Create new routes in `routes.py`
4. Add tests in `tests/`

## License

MIT License
