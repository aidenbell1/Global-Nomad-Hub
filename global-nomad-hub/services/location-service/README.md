# Location Service

A microservice for managing location data in the Global Nomad Hub platform. This service handles CRUD operations for locations, including geographical data, cost of living information, and digital nomad-specific metrics.

## Features

- RESTful API for location management
- Integration with external APIs (Nomad List, Numbeo)
- Geospatial queries and filtering
- Caching for improved performance
- Comprehensive documentation with OpenAPI/Swagger
- Containerized with Docker
- Database migrations with Alembic
- Monitoring and metrics

## Prerequisites

- Python 3.8+
- PostgreSQL 13+
- Redis 6+
- Docker and Docker Compose (for containerized development)

## Getting Started

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/global-nomad-hub.git
   cd global-nomad-hub/services/location-service
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start services with Docker Compose**
   ```bash
   docker-compose up -d
   ```

4. **Run database migrations**
   ```bash
   # Inside the container
   docker-compose exec location-service alembic upgrade head
   ```

5. **Access the API**
   - API Docs: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health
   - pgAdmin: http://localhost:5050

### Local Development (Without Docker)

1. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the development server**
   ```bash
   uvicorn src.main:app --reload
   ```

## API Documentation

Once the service is running, you can access the following endpoints:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Environment Variables

See [.env.example](.env.example) for a complete list of environment variables.

## Testing

Run the test suite with:

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src --cov-report=term-missing
```

## Database Migrations

This project uses Alembic for database migrations.

- Create a new migration:
  ```bash
  alembic revision --autogenerate -m "description of changes"
  ```

- Apply migrations:
  ```bash
  alembic upgrade head
  ```

## Deployment

### Docker

Build and run the production Docker image:

```bash
docker build -t location-service .
docker run -d -p 8000:8000 --env-file .env location-service
```

### Kubernetes

See the `k8s/` directory for Kubernetes deployment manifests.

## Monitoring

- **Prometheus Metrics**: http://localhost:8000/metrics
- **Grafana Dashboard**: http://localhost:3000 (if enabled in docker-compose)

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## TODO

- [ ] Add more comprehensive tests
- [ ] Implement rate limiting
- [ ] Add caching with Redis
- [ ] Set up CI/CD pipeline
- [ ] Add more location data sources
- [ ] Implement search functionality
- [ ] Add user authentication and authorization
