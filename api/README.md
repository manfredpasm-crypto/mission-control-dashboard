# Dashboard API

Backend API dla dashboardu - Python + Flask.

## Endpoints

### 1. GET /api/agents
Zwraca statusy wszystkich agentów.

**Response:**
```json
{
  "success": true,
  "count": 4,
  "data": [
    {
      "id": "agent-001",
      "name": "Main Agent",
      "status": "online",
      "last_seen": "2026-02-02T10:30:00",
      "tasks_completed": 42,
      "tasks_pending": 3,
      "uptime_hours": 168.5
    }
  ],
  "timestamp": "2026-02-02T10:30:00"
}
```

### 2. GET /api/tasks
Zwraca listę wszystkich zadań ze statystykami.

**Response:**
```json
{
  "success": true,
  "count": 6,
  "data": [...],
  "stats": {
    "total": 6,
    "completed": 2,
    "in_progress": 2,
    "pending": 1,
    "failed": 1
  },
  "timestamp": "2026-02-02T10:30:00"
}
```

### 3. GET /api/feed
Zwraca ostatnie aktywności (posortowane od najnowszych).

**Response:**
```json
{
  "success": true,
  "count": 7,
  "data": [
    {
      "id": "feed-001",
      "type": "task_completed",
      "message": "Task 'Check emails' completed by Email Worker",
      "agent_id": "agent-002",
      "task_id": "task-001",
      "timestamp": "2026-02-02T09:30:00",
      "metadata": {...}
    }
  ],
  "timestamp": "2026-02-02T10:30:00"
}
```

## Uruchomienie

```bash
# Instalacja zależności
pip install -r requirements.txt

# Uruchomienie serwera
python app.py
```

Serwer startuje na `http://localhost:5000`

## Dodatkowe endpointy

- `GET /` - lista dostępnych endpointów
- `GET /api/health` - health check
- `GET /api/agents/<id>` - szczegóły agenta
- `GET /api/tasks/<id>` - szczegóły zadania
