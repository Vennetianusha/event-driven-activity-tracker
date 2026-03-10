# API Documentation

## Base URL

http://localhost:3000

---

## Health Check

### GET /health

Check if API is running.

Response:

{
 "status": "ok"
}

---

## Create Activity

### POST /api/v1/activities

Description:

Ingests a user activity event and sends it to RabbitMQ queue.

### Request Body

{
 "userId": "123",
 "eventType": "login",
 "timestamp": "2024-01-01T10:00:00Z",
 "payload": {
   "ipAddress": "127.0.0.1",
   "device": "desktop",
   "browser": "Chrome"
 }
}

### Responses

202 Accepted  
Event successfully queued.

400 Bad Request  
Invalid input.

429 Too Many Requests  
Rate limit exceeded.