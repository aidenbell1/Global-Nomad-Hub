# 🌍 Global Nomad Hub

A comprehensive platform for digital nomads to discover, share, and connect with the best locations around the world. Built with a microservices architecture for scalability and maintainability.

## 🚀 Features

- **Location Discovery**: Find and explore digital nomad hotspots worldwide
- **Cost of Living**: Up-to-date information on living expenses in different cities
- **Community Insights**: Real experiences and reviews from fellow nomads
- **Event Management**: Find and organize meetups and networking events
- **Weather Data**: Climate information to help plan your next destination
- **Visa Information**: Up-to-date visa requirements for digital nomads

## 🏗️ Architecture

The application follows a microservices architecture with the following components:

### Core Services
- **API Gateway**: Single entry point for all client requests
- **User Service**: Authentication, authorization, and user profiles
- **Location Service**: Location data and information
- **Weather Service**: Weather data and forecasts
- **Event Service**: Event management and RSVPs
- **Notification Service**: Email and push notifications
- **Analytics Service**: Data analysis and insights

### Infrastructure
- **PostgreSQL**: Primary database
- **Redis**: Caching and message brokering
- **Traefik**: Reverse proxy and load balancer
- **Prometheus & Grafana**: Monitoring and observability
- **Jaeger**: Distributed tracing

## 🛠️ Development Setup

### Prerequisites

- Docker and Docker Compose
- Python 3.8+
- Node.js 16+ (for frontend development)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/global-nomad-hub.git
   cd global-nomad-hub
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start the development environment**
   ```bash
   docker-compose up -d
   ```

4. **Access the services**
   - API Gateway: http://localhost:8000
   - Traefik Dashboard: http://localhost:8080
   - pgAdmin: http://localhost:5050
   - Prometheus: http://localhost:9090
   - Grafana: http://localhost:3000
   - Jaeger UI: http://localhost:16686

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
./scripts/test.sh

# Run tests for a specific service
cd services/<service-name>
pytest
```

## 🚀 Deployment

### Production

1. Set up a Kubernetes cluster
2. Configure Helm charts in the `k8s` directory
3. Deploy using the deployment script:
   ```bash
   ./scripts/deploy.sh production
   ```

### Staging

```bash
./scripts/deploy.sh staging
```

## 📚 Documentation

- [API Documentation](https://api.globalnomadhub.com/docs) (available after starting the services)
- [Architecture Decision Records](./docs/architecture/decisions)
- [Development Guidelines](./docs/development)
- [Deployment Guide](./docs/deployment)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Inspired by Nomad List, Remote OK, and other digital nomad communities
- Built with FastAPI, React, and other amazing open-source projects

## 📬 Contact

For questions or support, please email: support@globalnomadhub.com