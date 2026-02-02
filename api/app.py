#!/usr/bin/env python3
"""
Dashboard API - Flask backend
Endpoints:
  - GET /api/agents    -> Statusy agentów
  - GET /api/tasks     -> Lista zadań
  - GET /api/feed      -> Ostatnie aktywności
"""

from flask import Flask, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta
import random

app = Flask(__name__)
CORS(app)

# Mock data - Agents
AGENTS = [
    {
        "id": "agent-001",
        "name": "Main Agent",
        "status": "online",
        "last_seen": datetime.now().isoformat(),
        "tasks_completed": 42,
        "tasks_pending": 3,
        "uptime_hours": 168.5
    },
    {
        "id": "agent-002",
        "name": "Email Worker",
        "status": "online",
        "last_seen": datetime.now().isoformat(),
        "tasks_completed": 156,
        "tasks_pending": 0,
        "uptime_hours": 72.3
    },
    {
        "id": "agent-003",
        "name": "Scheduler",
        "status": "busy",
        "last_seen": (datetime.now() - timedelta(minutes=2)).isoformat(),
        "tasks_completed": 89,
        "tasks_pending": 5,
        "uptime_hours": 168.5,
        "current_task": "Processing cron jobs"
    },
    {
        "id": "agent-004",
        "name": "Backup Agent",
        "status": "offline",
        "last_seen": (datetime.now() - timedelta(hours=3)).isoformat(),
        "tasks_completed": 12,
        "tasks_pending": 0,
        "uptime_hours": 0
    }
]

# Mock data - Tasks
TASKS = [
    {
        "id": "task-001",
        "title": "Check emails",
        "status": "completed",
        "priority": "high",
        "agent_id": "agent-002",
        "created_at": (datetime.now() - timedelta(hours=2)).isoformat(),
        "completed_at": (datetime.now() - timedelta(hours=1)).isoformat(),
        "duration_minutes": 15
    },
    {
        "id": "task-002",
        "title": "Generate daily report",
        "status": "in_progress",
        "priority": "medium",
        "agent_id": "agent-001",
        "created_at": (datetime.now() - timedelta(minutes=30)).isoformat(),
        "completed_at": None,
        "duration_minutes": None,
        "progress": 65
    },
    {
        "id": "task-003",
        "title": "Backup database",
        "status": "pending",
        "priority": "high",
        "agent_id": None,
        "created_at": (datetime.now() - timedelta(minutes=10)).isoformat(),
        "completed_at": None,
        "duration_minutes": None
    },
    {
        "id": "task-004",
        "title": "Clean old logs",
        "status": "completed",
        "priority": "low",
        "agent_id": "agent-003",
        "created_at": (datetime.now() - timedelta(hours=5)).isoformat(),
        "completed_at": (datetime.now() - timedelta(hours=4)).isoformat(),
        "duration_minutes": 45
    },
    {
        "id": "task-005",
        "title": "Update dependencies",
        "status": "failed",
        "priority": "medium",
        "agent_id": "agent-001",
        "created_at": (datetime.now() - timedelta(hours=1)).isoformat(),
        "completed_at": (datetime.now() - timedelta(minutes=50)).isoformat(),
        "duration_minutes": 10,
        "error": "Network timeout"
    },
    {
        "id": "task-006",
        "title": "Sync calendar",
        "status": "in_progress",
        "priority": "medium",
        "agent_id": "agent-003",
        "created_at": (datetime.now() - timedelta(minutes=5)).isoformat(),
        "completed_at": None,
        "duration_minutes": None,
        "progress": 30
    }
]

# Mock data - Activity Feed
FEED = [
    {
        "id": "feed-001",
        "type": "task_completed",
        "message": "Task 'Check emails' completed by Email Worker",
        "agent_id": "agent-002",
        "task_id": "task-001",
        "timestamp": (datetime.now() - timedelta(hours=1)).isoformat(),
        "metadata": {
            "emails_processed": 23,
            "emails_important": 3
        }
    },
    {
        "id": "feed-002",
        "type": "agent_online",
        "message": "Agent 'Scheduler' is now online",
        "agent_id": "agent-003",
        "task_id": None,
        "timestamp": (datetime.now() - timedelta(hours=2)).isoformat(),
        "metadata": {}
    },
    {
        "id": "feed-003",
        "type": "task_failed",
        "message": "Task 'Update dependencies' failed: Network timeout",
        "agent_id": "agent-001",
        "task_id": "task-005",
        "timestamp": (datetime.now() - timedelta(minutes=50)).isoformat(),
        "metadata": {
            "retry_count": 2,
            "next_retry": (datetime.now() + timedelta(minutes=10)).isoformat()
        }
    },
    {
        "id": "feed-004",
        "type": "task_started",
        "message": "Task 'Generate daily report' started by Main Agent",
        "agent_id": "agent-001",
        "task_id": "task-002",
        "timestamp": (datetime.now() - timedelta(minutes=30)).isoformat(),
        "metadata": {
            "estimated_duration": "20 minutes"
        }
    },
    {
        "id": "feed-005",
        "type": "system",
        "message": "Daily backup completed successfully",
        "agent_id": None,
        "task_id": None,
        "timestamp": (datetime.now() - timedelta(hours=6)).isoformat(),
        "metadata": {
            "backup_size": "2.4 GB",
            "files_backed_up": 1543
        }
    },
    {
        "id": "feed-006",
        "type": "agent_offline",
        "message": "Agent 'Backup Agent' went offline",
        "agent_id": "agent-004",
        "task_id": None,
        "timestamp": (datetime.now() - timedelta(hours=3)).isoformat(),
        "metadata": {
            "reason": "Maintenance window"
        }
    },
    {
        "id": "feed-007",
        "type": "task_created",
        "message": "New task 'Backup database' created",
        "agent_id": None,
        "task_id": "task-003",
        "timestamp": (datetime.now() - timedelta(minutes=10)).isoformat(),
        "metadata": {
            "priority": "high",
            "scheduled_for": (datetime.now() + timedelta(hours=1)).isoformat()
        }
    }
]


@app.route('/api/agents', methods=['GET'])
def get_agents():
    """Return list of all agents with their statuses"""
    return jsonify({
        "success": True,
        "count": len(AGENTS),
        "data": AGENTS,
        "timestamp": datetime.now().isoformat()
    })


@app.route('/api/agents/<agent_id>', methods=['GET'])
def get_agent(agent_id):
    """Return specific agent details"""
    agent = next((a for a in AGENTS if a["id"] == agent_id), None)
    if agent:
        return jsonify({
            "success": True,
            "data": agent,
            "timestamp": datetime.now().isoformat()
        })
    return jsonify({
        "success": False,
        "error": "Agent not found",
        "timestamp": datetime.now().isoformat()
    }), 404


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Return list of all tasks"""
    status_filter = None  # Could add query param filtering
    tasks = TASKS
    
    return jsonify({
        "success": True,
        "count": len(tasks),
        "data": tasks,
        "stats": {
            "total": len(tasks),
            "completed": len([t for t in tasks if t["status"] == "completed"]),
            "in_progress": len([t for t in tasks if t["status"] == "in_progress"]),
            "pending": len([t for t in tasks if t["status"] == "pending"]),
            "failed": len([t for t in tasks if t["status"] == "failed"])
        },
        "timestamp": datetime.now().isoformat()
    })


@app.route('/api/tasks/<task_id>', methods=['GET'])
def get_task(task_id):
    """Return specific task details"""
    task = next((t for t in TASKS if t["id"] == task_id), None)
    if task:
        return jsonify({
            "success": True,
            "data": task,
            "timestamp": datetime.now().isoformat()
        })
    return jsonify({
        "success": False,
        "error": "Task not found",
        "timestamp": datetime.now().isoformat()
    }), 404


@app.route('/api/feed', methods=['GET'])
def get_feed():
    """Return recent activity feed"""
    limit = 20  # Could add query param
    
    # Sort by timestamp descending (newest first)
    sorted_feed = sorted(FEED, key=lambda x: x["timestamp"], reverse=True)[:limit]
    
    return jsonify({
        "success": True,
        "count": len(sorted_feed),
        "data": sorted_feed,
        "timestamp": datetime.now().isoformat()
    })


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "dashboard-api",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    })


@app.route('/', methods=['GET'])
def index():
    """API root - list available endpoints"""
    return jsonify({
        "service": "Dashboard API",
        "version": "1.0.0",
        "endpoints": {
            "agents": {
                "list": "/api/agents",
                "detail": "/api/agents/<agent_id>"
            },
            "tasks": {
                "list": "/api/tasks",
                "detail": "/api/tasks/<task_id>"
            },
            "feed": {
                "list": "/api/feed"
            },
            "health": "/api/health"
        },
        "timestamp": datetime.now().isoformat()
    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
