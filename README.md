# Secure HealthGraph

A secure healthcare prediction system using Graph Neural Networks (GNNs) with end-to-end encryption and comprehensive audit logging.

## Features

- **Graph Neural Networks**: Uses GraphSAGE for patient risk prediction based on heterogeneous health graphs
- **End-to-End Encryption**: AES encryption for records, RSA for authentication and key management
- **Audit Logging**: SHA-256 hashed audit logs for all system activities
- **Role-Based Access**: Separate interfaces for doctors and administrators
- **RESTful API**: Flask-based backend with JWT authentication
- **Modern Frontend**: React-based user interface

## Architecture

The system consists of three main components:

1. **Data Layer**: Synthetic health data generation and graph preprocessing
2. **Backend**: Flask API with cryptography and GNN modules
3. **Frontend**: React application for user interaction

## Quick Start

### Prerequisites

- Docker and Docker Compose
- Python 3.11+
- Node.js 18+

### Installation

1. Clone the repository:

```bash
git clone <repository-url>
cd secure-healthgraph
```

2. Start the system using Docker Compose:

```bash
docker-compose -f docker/docker-compose.yml up --build
```

3. Access the application:

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

### Manual Setup

#### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

#### Frontend Setup

```bash
cd frontend
npm install
npm start
```

#### Data Preparation

```bash
cd data
python generate_synthetic_data.py
python graph_preprocessing.py
```

## API Documentation

### Authentication

- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user

### Records

- `POST /api/records` - Create encrypted record
- `GET /api/records/{id}` - Get decrypted record
- `PUT /api/records/{id}` - Update record
- `DELETE /api/records/{id}` - Delete record

### Predictions

- `POST /api/predict/{patient_id}` - Get risk prediction

### Audit Logs

- `GET /api/logs` - Get audit logs (admin only)

## Security Features

- **AES-256 Encryption**: All patient records are encrypted at rest
- **RSA Digital Signatures**: JWT tokens are signed with RSA
- **SHA-256 Hashing**: All audit logs include cryptographic hashes
- **Role-Based Access Control**: Separate permissions for doctors and admins

## Data Model

The system uses a heterogeneous graph with three node types:

- **Patients**: Age, gender, risk score
- **Diseases**: Severity, category
- **Medications**: Dosage, frequency

Edges represent patient-disease and patient-medication relationships.

## Development

### Project Structure

```
secure-healthgraph/
├── backend/           # Flask API server
├── frontend/          # React application
├── data/             # Data generation and preprocessing
├── docker/           # Docker configuration
└── README.md
```

### Testing

Run backend tests:

```bash
cd backend
python -m pytest
```

Run frontend tests:

```bash
cd frontend
npm test
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This is a demonstration system using synthetic data. Not intended for production healthcare use without proper validation and regulatory compliance.
