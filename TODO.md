# TODO List for Secure HealthGraph Project

## Phase 1: Project Setup

- [x] Create project directory structure (backend, frontend, data, docker, etc.)
- [x] Initialize Python virtual environment for backend
- [x] Initialize Node.js project for frontend

## Phase 2: Data Preparation

- [x] Create synthetic data generation script (patients, diseases, medications)
- [x] Implement graph preprocessing (nodes, edges)
- [x] Save synthetic data to CSV/JSON

## Phase 3: Cryptography Module

- [x] Implement AES encryption/decryption for records
- [x] Implement RSA key generation and management
- [x] Implement SHA-256 hashing for audit logs

## Phase 4: GNN Module

- [x] Install PyTorch Geometric
- [x] Create GraphSAGE model for risk prediction
- [x] Train model on synthetic graph data
- [x] Save trained model

## Phase 5: Backend Development

- [x] Set up Flask app with blueprints
- [x] Implement authentication (JWT with RSA)
- [x] Implement records API (CRUD with encryption)
- [x] Implement predictions API (GNN inference)
- [x] Implement logs API (audit retrieval)
- [x] Integrate crypto and GNN modules

## Phase 6: Frontend Development

- [x] Set up React app
- [x] Create login page
- [x] Create doctor dashboard (patient selection, predictions)
- [x] Create admin panel (logs, key management)
- [x] Integrate with backend APIs

## Phase 7: Deployment

- [x] Create Dockerfile for backend
- [x] Create Dockerfile for frontend
- [x] Create docker-compose.yml for full stack

## Phase 8: Documentation and Testing

- [x] Write README.md with setup and run instructions
- [x] Test all APIs and frontend functionality
- [x] Ensure encryption and security features work

## Phase 9: Finalization

- [x] Run full system integration test
- [x] Update README with any final notes
