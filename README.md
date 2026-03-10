# Event Driven User Activity Service

## Overview

This project implements an event-driven user activity tracking system using FastAPI, RabbitMQ, MongoDB, and Docker.

The system ingests user activity events through an API, publishes them to a RabbitMQ queue, processes them asynchronously with a consumer worker, and stores them in MongoDB.

---

## Architecture

Client
 ↓
FastAPI API
 ↓
RabbitMQ Queue
 ↓
Consumer Worker
 ↓
MongoDB Database

---

## Tech Stack

- FastAPI
- RabbitMQ
- MongoDB
- Docker
- Python

---

## Features

- Event-driven architecture
- Asynchronous event processing
- RabbitMQ message queue
- Rate limiting (50 requests per minute per IP)
- Dockerized microservices
- MongoDB storage

---

## Running the Project

### Start all services

docker compose up --build

Services started:

- API → http://localhost:3000
- RabbitMQ Dashboard → http://localhost:15672
- MongoDB → localhost:27017

RabbitMQ login:

guest / guest

---

## Testing API

POST

http://localhost:3000/api/v1/activities

Example request:

{
 "userId": "123",
 "eventType": "login",
 "timestamp": "2024-01-01T10:00:00Z",
 "payload": {
   "ipAddress": "127.0.0.1",
   "device": "desktop"
 }
}

---

## Rate Limiting

Limit:

50 requests per 60 seconds per IP.

If exceeded:

429 Too Many Requests