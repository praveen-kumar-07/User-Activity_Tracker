# User Activity Tracker – Event-Driven Backend System

## 📌 Project Overview

This project implements a **robust, event-driven backend system** to track user activities such as **login, logout, and page views**.  
The system is designed using **asynchronous, decoupled microservices** that communicate via **RabbitMQ**, ensuring scalability, resilience, and responsiveness.

The architecture consists of:
- A **Producer API** that receives user activity events and publishes them to a message queue.
- A **Consumer Service** that processes events asynchronously and stores them in a **MySQL** database.

This project demonstrates real-world backend engineering concepts used in modern distributed systems.

---

## 🏗️ Architecture Overview

Client (Postman / App)
|
v
Producer API (FastAPI)
|
v
RabbitMQ (Message Queue)
|
v
Consumer Service
|
v
MySQL Database


### Key Architectural Principles
- **Event-Driven Architecture**
- **Loose coupling between services**
- **Asynchronous processing**
- **Fault tolerance and retry mechanisms**
- **Containerized microservices**

---

## 🧰 Technology Stack

| Component | Technology |
|---------|------------|
| API Framework | FastAPI (Python) |
| Message Broker | RabbitMQ |
| Database | MySQL 8 |
| Containerization | Docker & Docker Compose |
| Messaging Library | pika |
| DB Driver | mysql-connector-python |

---

## 📂 Project Structure

.
├── producer-service/
│ ├── Dockerfile
│ ├── requirements.txt
│ └── src/
│ └── main.py
│
├── consumer-service/
│ ├── Dockerfile
│ ├── requirements.txt
│ └── src/
│ └── consumer.py
│
├── db/
│ └── init.sql
│
├── docker-compose.yml
├── .env.example
├── README.md
└── tests/ (optional but recommended)


---

## 🚀 How to Run the Project

### Prerequisites
- Docker
- Docker Compose
- Postman (or curl)

---

### 🔧 Start All Services

From the project root:

```bash
docker-compose up --build
This will start:

RabbitMQ (with management UI)

MySQL database

Producer API

Consumer service

🔗 Service URLs
Service	URL
Producer API	http://localhost:8000
Producer Health	http://localhost:8000/health
RabbitMQ UI	http://localhost:15672
RabbitMQ Login	guest / guest
📡 API Documentation
Endpoint: Track User Activity
POST /api/v1/events/track

Request Body
{
  "user_id": 7,
  "event_type": "login",
  "timestamp": "2023-10-27T10:00:00Z",
  "metadata": {
    "device": "chrome"
  }
}
Responses
Status Code	Description
202	Event accepted and published
400	Invalid request payload
🗄️ Database Schema
CREATE TABLE IF NOT EXISTS user_activities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    event_type VARCHAR(50) NOT NULL,
    timestamp DATETIME NOT NULL,
    metadata JSON
);
🧪 Testing the System
1️⃣ Send Event (Postman)
Method: POST

URL: http://localhost:8000/api/v1/events/track

Body: JSON (see example above)

2️⃣ Verify Consumer Logs
docker-compose logs -f consumer-service
Expected output:

📩 Message received
✅ Parsed event
💾 Saved to DB

3️⃣ Verify Database
docker exec -it user-activity-tracker-mysql-1 mysql -u root -p
USE user_activity_db;
SELECT * FROM user_activities;