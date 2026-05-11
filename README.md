# Social Feed & Media Metadata Microservice

A high-performance backend microservice built using FastAPI, PostgreSQL, Redis, and AWS S3 Presigned URLs for managing social feed posts and media uploads.

---

# Features

- Create Posts
- Get Posts
- Delete Posts
- Trending Feed Endpoint
- Search Posts
- Pagination Support
- Redis Caching
- AWS S3 Presigned Upload URL
- File Validation
- Dockerized Setup
- Swagger API Documentation

---

# Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Redis
- AWS S3 (Boto3)
- Docker
- Docker Compose

---

# Project Structure

```bash
social-feed-microservice/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   │
│   ├─── schemas.py
│   │
│   ├── router.py
│   │── upload_router.py
│   │── search_router.py
│   │--── s3_service.py
│   │--── cache_service.py
│   │
│   └──── validator.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md