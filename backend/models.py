from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, default="User")
    preferences = db.Column(db.Text, default='{}')  # JSON string
    communication_level = db.Column(db.String(50), default="beginner")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    emotions = db.relationship('Emotion', backref='user', lazy=True)
    routines = db.relationship('Routine', backref='user', lazy=True)
    progress = db.relationship('LearningProgress', backref='user', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'preferences': json.loads(self.preferences) if self.preferences else {},
            'communication_level': self.communication_level,
            'created_at': self.created_at.isoformat()
        }

class Emotion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, default=1)
    emotion = db.Column(db.String(50), nullable=False)
    intensity = db.Column(db.Integer, default=5)  # 1-10 scale
    notes = db.Column(db.Text)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'emotion': self.emotion,
            'intensity': self.intensity,
            'notes': self.notes,
            'timestamp': self.timestamp.isoformat()
        }

class Routine(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, default=1)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    time = db.Column(db.String(10))  # HH:MM format
    days = db.Column(db.String(20), default="daily")  # daily, weekdays, weekends, custom
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to tasks
    tasks = db.relationship('RoutineTask', backref='routine', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'time': self.time,
            'days': self.days,
            'is_active': self.is_active,
            'tasks': [task.to_dict() for task in self.tasks],
            'created_at': self.created_at.isoformat()
        }

class RoutineTask(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    routine_id = db.Column(db.Integer, db.ForeignKey('routine.id'), nullable=False)
    task = db.Column(db.String(200), nullable=False)
    order = db.Column(db.Integer, default=0)
    is_completed = db.Column(db.Boolean, default=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'task': self.task,
            'order': self.order,
            'is_completed': self.is_completed
        }

class LearningProgress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, default=1)
    lesson_id = db.Column(db.String(50), nullable=False)
    lesson_title = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), default="general")
    is_completed = db.Column(db.Boolean, default=False)
    score = db.Column(db.Integer, default=0)  # 0-100
    attempts = db.Column(db.Integer, default=0)
    last_attempt = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'lesson_id': self.lesson_id,
            'lesson_title': self.lesson_title,
            'category': self.category,
            'is_completed': self.is_completed,
            'score': self.score,
            'attempts': self.attempts,
            'last_attempt': self.last_attempt.isoformat()
        }

class SocialScenario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), default="conversation")
    difficulty = db.Column(db.String(20), default="beginner")  # beginner, intermediate, advanced
    scenario_data = db.Column(db.Text)  # JSON string with conversation flow
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'category': self.category,
            'difficulty': self.difficulty,
            'scenario_data': json.loads(self.scenario_data) if self.scenario_data else {}
        }

class CommunicationPhrase(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    phrase = db.Column(db.String(200), nullable=False)
    category = db.Column(db.String(50), default="general")
    emoji = db.Column(db.String(10))
    usage_count = db.Column(db.Integer, default=0)
    
    def to_dict(self):
        return {
            'id': self.id,
            'phrase': self.phrase,
            'category': self.category,
            'emoji': self.emoji,
            'usage_count': self.usage_count
        }
