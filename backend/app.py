from flask import Flask, request, jsonify
from flask_cors import CORS
from models import db, User, Emotion, Routine, RoutineTask, LearningProgress, SocialScenario, CommunicationPhrase
from intents import IntentProcessor
from datetime import datetime, timedelta
import json
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///autismhelper.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'autism-helper-secret-key-2025'

# Initialize extensions
db.init_app(app)
CORS(app)

# Initialize NLP processor
intent_processor = IntentProcessor()

# Create database tables
with app.app_context():
    db.create_all()
    
    # Create default user if not exists
    if not User.query.first():
        default_user = User(name="ARIA User", communication_level="beginner")
        db.session.add(default_user)
        db.session.commit()
        print("✅ Default user created")

# ============== COMMUNICATION APIS ==============

@app.route('/api/communication/speak', methods=['POST'])
def text_to_speech():
    try:
        data = request.json
        text = data.get('text', '')
        
        if not text:
            return jsonify({'success': False, 'error': 'No text provided'}), 400
        
        # Simplify text for better understanding
        simplified_text = intent_processor.simplify_text(text)
        
        # Detect intent and emotion
        intent = intent_processor.detect_intent(text)
        emotion = intent_processor.detect_emotion(text)
        
        # Generate AI response
        ai_response = intent_processor.generate_response(intent, emotion)
        
        # Log communication phrase usage
        phrase = CommunicationPhrase.query.filter_by(phrase=text).first()
        if phrase:
            phrase.usage_count += 1
        else:
            # Add new phrase
            new_phrase = CommunicationPhrase(phrase=text, category='user_generated')
            db.session.add(new_phrase)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'original_text': text,
            'simplified_text': simplified_text,
            'intent': intent,
            'emotion': emotion,
            'ai_response': ai_response,
            'message': 'Text processed successfully'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/communication/phrases', methods=['GET'])
def get_communication_phrases():
    try:
        category = request.args.get('category', 'all')
        
        if category == 'all':
            phrases = CommunicationPhrase.query.order_by(CommunicationPhrase.usage_count.desc()).all()
        else:
            phrases = CommunicationPhrase.query.filter_by(category=category).order_by(CommunicationPhrase.usage_count.desc()).all()
        
        return jsonify({
            'success': True,
            'phrases': [phrase.to_dict() for phrase in phrases]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/communication/respond', methods=['POST'])
def generate_response():
    try:
        data = request.json
        user_text = data.get('text', '')
        
        if not user_text:
            return jsonify({'success': False, 'error': 'No text provided'}), 400
        
        # Process user input
        intent = intent_processor.detect_intent(user_text)
        emotion = intent_processor.detect_emotion(user_text)
        
        # Generate appropriate response
        response = intent_processor.generate_response(intent, emotion)
        
        # Get coping strategy if needed
        coping_strategy = None
        if emotion in ['anxious', 'angry', 'sad']:
            coping_strategy = intent_processor.get_coping_strategy(emotion)
        
        return jsonify({
            'success': True,
            'user_text': user_text,
            'detected_intent': intent,
            'detected_emotion': emotion,
            'response': response,
            'coping_strategy': coping_strategy
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== EMOTION TRACKING APIS ==============

@app.route('/api/emotions/log', methods=['POST'])
def log_emotion():
    try:
        data = request.json
        emotion = data.get('emotion')
        notes = data.get('notes', '')
        intensity = data.get('intensity', 5)
        
        if not emotion:
            return jsonify({'success': False, 'error': 'Emotion is required'}), 400
        
        # Create new emotion log
        new_emotion = Emotion(
            emotion=emotion,
            notes=notes,
            intensity=intensity,
            timestamp=datetime.utcnow()
        )
        
        db.session.add(new_emotion)
        db.session.commit()
        
        # Generate supportive response
        supportive_response = intent_processor.generate_response('emotion_expression', emotion)
        
        return jsonify({
            'success': True,
            'message': 'Emotion logged successfully',
            'emotion': new_emotion.to_dict(),
            'supportive_response': supportive_response
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/emotions', methods=['GET'])
def get_emotions():
    try:
        # Get query parameters
        days = request.args.get('days', 7, type=int)
        emotion_type = request.args.get('type', 'all')
        
        # Calculate date range
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(days=days)
        
        # Build query
        query = Emotion.query.filter(Emotion.timestamp >= start_date)
        
        if emotion_type != 'all':
            query = query.filter(Emotion.emotion == emotion_type)
        
        emotions = query.order_by(Emotion.timestamp.desc()).all()
        
        # Calculate emotion statistics
        emotion_counts = {}
        total_emotions = len(emotions)
        
        for emotion in emotions:
            emotion_counts[emotion.emotion] = emotion_counts.get(emotion.emotion, 0) + 1
        
        return jsonify({
            'success': True,
            'emotions': [emotion.to_dict() for emotion in emotions],
            'statistics': {
                'total_entries': total_emotions,
                'emotion_counts': emotion_counts,
                'date_range': {
                    'start': start_date.isoformat(),
                    'end': end_date.isoformat()
                }
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/emotions/summary', methods=['GET'])
def get_emotion_summary():
    try:
        # Get emotions from last 30 days
        thirty_days_ago = datetime.utcnow() - timedelta(days=30)
        emotions = Emotion.query.filter(Emotion.timestamp >= thirty_days_ago).all()
        
        # Calculate patterns
        daily_emotions = {}
        emotion_trends = {}
        
        for emotion in emotions:
            date_key = emotion.timestamp.strftime('%Y-%m-%d')
            if date_key not in daily_emotions:
                daily_emotions[date_key] = []
            daily_emotions[date_key].append(emotion.emotion)
            
            # Track emotion trends
            emotion_trends[emotion.emotion] = emotion_trends.get(emotion.emotion, 0) + 1
        
        # Find most common emotions
        sorted_emotions = sorted(emotion_trends.items(), key=lambda x: x[1], reverse=True)
        
        return jsonify({
            'success': True,
            'summary': {
                'total_entries': len(emotions),
                'most_common_emotions': sorted_emotions[:5],
                'daily_patterns': daily_emotions,
                'period': '30 days'
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== ROUTINE MANAGEMENT APIS ==============

@app.route('/api/routines', methods=['GET'])
def get_routines():
    try:
        active_only = request.args.get('active', 'true').lower() == 'true'
        
        if active_only:
            routines = Routine.query.filter_by(is_active=True).order_by(Routine.time).all()
        else:
            routines = Routine.query.order_by(Routine.created_at.desc()).all()
        
        return jsonify({
            'success': True,
            'routines': [routine.to_dict() for routine in routines]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/routines', methods=['POST'])
def create_routine():
    try:
        data = request.json
        title = data.get('title')
        description = data.get('description', '')
        time = data.get('time')
        days = data.get('days', 'daily')
        tasks = data.get('tasks', [])
        
        if not title:
            return jsonify({'success': False, 'error': 'Title is required'}), 400
        
        # Create new routine
        new_routine = Routine(
            title=title,
            description=description,
            time=time,
            days=days
        )
        
        db.session.add(new_routine)
        db.session.flush()  # Get the ID without committing
        
        # Add tasks
        for i, task_text in enumerate(tasks):
            if task_text.strip():
                task = RoutineTask(
                    routine_id=new_routine.id,
                    task=task_text.strip(),
                    order=i
                )
                db.session.add(task)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Routine created successfully',
            'routine': new_routine.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/routines/<int:routine_id>', methods=['PUT'])
def update_routine(routine_id):
    try:
        routine = Routine.query.get_or_404(routine_id)
        data = request.json
        
        # Update routine fields
        if 'title' in data:
            routine.title = data['title']
        if 'description' in data:
            routine.description = data['description']
        if 'time' in data:
            routine.time = data['time']
        if 'days' in data:
            routine.days = data['days']
        if 'is_active' in data:
            routine.is_active = data['is_active']
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Routine updated successfully',
            'routine': routine.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/routines/<int:routine_id>/tasks/<int:task_id>/complete', methods=['POST'])
def complete_task(routine_id, task_id):
    try:
        task = RoutineTask.query.filter_by(id=task_id, routine_id=routine_id).first_or_404()
        
        task.is_completed = not task.is_completed  # Toggle completion
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Task {"completed" if task.is_completed else "uncompleted"}',
            'task': task.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== LEARNING PROGRESS APIS ==============

@app.route('/api/learning/progress', methods=['GET'])
def get_learning_progress():
    try:
        category = request.args.get('category', 'all')
        
        if category == 'all':
            progress = LearningProgress.query.order_by(LearningProgress.last_attempt.desc()).all()
        else:
            progress = LearningProgress.query.filter_by(category=category).order_by(LearningProgress.last_attempt.desc()).all()
        
        # Calculate overall statistics
        total_lessons = len(progress)
        completed_lessons = len([p for p in progress if p.is_completed])
        average_score = sum([p.score for p in progress]) / total_lessons if total_lessons > 0 else 0
        
        return jsonify({
            'success': True,
            'progress': [p.to_dict() for p in progress],
            'statistics': {
                'total_lessons': total_lessons,
                'completed_lessons': completed_lessons,
                'completion_rate': (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0,
                'average_score': round(average_score, 1)
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/learning/progress', methods=['POST'])
def update_learning_progress():
    try:
        data = request.json
        lesson_id = data.get('lesson_id')
        lesson_title = data.get('lesson_title')
        category = data.get('category', 'general')
        is_completed = data.get('completed', False)
        score = data.get('score', 0)
        
        if not lesson_id or not lesson_title:
            return jsonify({'success': False, 'error': 'Lesson ID and title are required'}), 400
        
        # Find existing progress or create new
        progress = LearningProgress.query.filter_by(lesson_id=lesson_id).first()
        
        if progress:
            # Update existing progress
            progress.is_completed = is_completed
            progress.score = max(progress.score, score)  # Keep highest score
            progress.attempts += 1
            progress.last_attempt = datetime.utcnow()
        else:
            # Create new progress entry
            progress = LearningProgress(
                lesson_id=lesson_id,
                lesson_title=lesson_title,
                category=category,
                is_completed=is_completed,
                score=score,
                attempts=1
            )
            db.session.add(progress)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Progress updated successfully',
            'progress': progress.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/learning/lessons', methods=['GET'])
def get_available_lessons():
    try:
        # Sample lesson data (in a real app, this might come from a database)
        lessons = {
            'communication': [
                {'id': 'comm_001', 'title': 'Basic Greetings', 'difficulty': 'beginner'},
                {'id': 'comm_002', 'title': 'Asking for Help', 'difficulty': 'beginner'},
                {'id': 'comm_003', 'title': 'Expressing Feelings', 'difficulty': 'intermediate'},
                {'id': 'comm_004', 'title': 'Making Requests', 'difficulty': 'intermediate'},
                {'id': 'comm_005', 'title': 'Phone Conversations', 'difficulty': 'advanced'},
            ],
            'social': [
                {'id': 'social_001', 'title': 'Making Friends', 'difficulty': 'beginner'},
                {'id': 'social_002', 'title': 'Sharing and Taking Turns', 'difficulty': 'beginner'},
                {'id': 'social_003', 'title': 'Understanding Body Language', 'difficulty': 'intermediate'},
                {'id': 'social_004', 'title': 'Group Conversations', 'difficulty': 'advanced'},
                {'id': 'social_005', 'title': 'Conflict Resolution', 'difficulty': 'advanced'},
            ],
            'daily_skills': [
                {'id': 'daily_001', 'title': 'Morning Routine', 'difficulty': 'beginner'},
                {'id': 'daily_002', 'title': 'Preparing Simple Meals', 'difficulty': 'intermediate'},
                {'id': 'daily_003', 'title': 'Using Public Transportation', 'difficulty': 'advanced'},
                {'id': 'daily_004', 'title': 'Managing Money', 'difficulty': 'advanced'},
                {'id': 'daily_005', 'title': 'Job Interview Skills', 'difficulty': 'advanced'},
            ]
        }
        
        return jsonify({
            'success': True,
            'lessons': lessons
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== SOCIAL GUIDE APIS ==============

@app.route('/api/social/scenarios', methods=['GET'])
def get_social_scenarios():
    try:
        difficulty = request.args.get('difficulty', 'all')
        category = request.args.get('category', 'all')
        
        query = SocialScenario.query
        
        if difficulty != 'all':
            query = query.filter_by(difficulty=difficulty)
        if category != 'all':
            query = query.filter_by(category=category)
        
        scenarios = query.all()
        
        return jsonify({
            'success': True,
            'scenarios': [scenario.to_dict() for scenario in scenarios]
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/social/practice', methods=['POST'])
def practice_social_scenario():
    try:
        data = request.json
        scenario_id = data.get('scenario_id')
        user_response = data.get('user_response', '')
        
        if not scenario_id:
            return jsonify({'success': False, 'error': 'Scenario ID is required'}), 400
        
        scenario = SocialScenario.query.get_or_404(scenario_id)
        
        # Process user response and provide feedback
        intent = intent_processor.detect_intent(user_response)
        emotion = intent_processor.detect_emotion(user_response)
        
        # Generate contextual feedback
        feedback = intent_processor.generate_response(intent, emotion, context='social_practice')
        
        return jsonify({
            'success': True,
            'scenario': scenario.to_dict(),
            'user_response': user_response,
            'feedback': feedback,
            'detected_intent': intent,
            'detected_emotion': emotion
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== USER MANAGEMENT APIS ==============

@app.route('/api/user/profile', methods=['GET'])
def get_user_profile():
    try:
        user = User.query.first()
        if not user:
            return jsonify({'success': False, 'error': 'User not found'}), 404
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/user/profile', methods=['PUT'])
def update_user_profile():
    try:
        user = User.query.first()
        if not user:
            return jsonify({'success': False, 'error': 'User not found'}), 404
            
        data = request.json
        
        if 'name' in data:
            user.name = data['name']
        if 'communication_level' in data:
            user.communication_level = data['communication_level']
        if 'preferences' in data:
            user.preferences = json.dumps(data['preferences'])
            
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Profile updated successfully',
            'user': user.to_dict()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== HEALTH CHECK API ==============

@app.route('/api/health', methods=['GET'])
def health_check():
    try:
        # Check database connection
        user_count = User.query.count()
        
        return jsonify({
            'success': True,
            'status': 'healthy',
            'database': 'connected',
            'users': user_count,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# ============== VIRTUAL ASSISTANT API ==============

@app.route('/api/assistant/chat', methods=['POST'])
def chat_with_assistant():
    try:
        data = request.json
        user_message = data.get('message', '')
        
        if not user_message:
            return jsonify({'success': False, 'error': 'Message is required'}), 400
        
        # Process with NLP
        intent = intent_processor.detect_intent(user_message)
        emotion = intent_processor.detect_emotion(user_message)
        
        # Generate ARIA response
        ai_response = intent_processor.generate_response(intent, emotion)
        
        # Add helpful suggestions based on intent
        suggestions = []
        if intent == 'help_request':
            suggestions = [
                "Try the Communication Aid for expressing needs",
                "Check your Routine Helper for daily structure",
                "Explore the Learning Mode for new skills"
            ]
        elif intent == 'emotion_expression':
            suggestions = [
                "ARIA can help you explore emotions further",
                "Try some calming techniques through chat",
                "Talk to someone you trust about how you're feeling"
            ]
        elif intent == 'social_request':
            suggestions = [
                "Practice social scenarios in the Social Guide",
                "Try some conversation starters",
                "Remember that making friends takes time"
            ]
        elif intent == 'routine_query':
             suggestions = [
                "Visit the Routines section to manage your schedule",
                "ARIA can help you plan your next routine",
                "Ask me about setting a new reminder"
            ]
        elif intent == 'learning_request':
             suggestions = [
                "Explore lessons in the Learning Mode",
                "Ask me about a specific skill you want to learn",
                "Let's find a new lesson together"
            ]
        
        return jsonify({
            'success': True,
            'user_message': user_message,
            'ai_response': ai_response,
            'detected_intent': intent,
            'detected_emotion': emotion,
            'suggestions': suggestions,
            'timestamp': datetime.utcnow().isoformat()
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# Run the application
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
