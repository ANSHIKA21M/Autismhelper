from models import db, User, SocialScenario, CommunicationPhrase, Routine, RoutineTask, LearningProgress, Emotion
import json
from datetime import datetime, timedelta

def seed_database():
    """Populate database with initial data for AutismHelper"""
    
    print("🌱 Starting database seeding...")
    
    # Create sample social scenarios
    scenarios = [
        {
            'title': 'Greeting a New Person',
            'description': 'Practice introducing yourself to someone you meet for the first time',
            'category': 'conversation',
            'difficulty': 'beginner',
            'scenario_data': json.dumps({
                'steps': [
                    'Make eye contact and smile',
                    'Say "Hello" or "Hi"',
                    'Introduce yourself: "My name is..."',
                    'Ask "What is your name?"',
                    'Show interest: "Nice to meet you"'
                ],
                'tips': [
                    'Keep your voice clear and friendly',
                    'A genuine smile makes you approachable',
                    'It\'s okay to feel nervous - that\'s normal!'
                ]
            })
        },
        {
            'title': 'Asking for Help in Store',
            'description': 'Learn how to politely ask store employees for assistance',
            'category': 'daily_life',
            'difficulty': 'beginner',
            'scenario_data': json.dumps({
                'steps': [
                    'Find a store employee (look for name tag or uniform)',
                    'Approach politely: "Excuse me"',
                    'Ask your question clearly',
                    'Listen to their response',
                    'Thank them: "Thank you for your help"'
                ],
                'tips': [
                    'Employees are there to help you',
                    'Be specific about what you need',
                    'Don\'t be afraid to ask follow-up questions'
                ]
            })
        },
        {
            'title': 'Joining a Group Conversation',
            'description': 'Practice entering an ongoing conversation with multiple people',
            'category': 'conversation',
            'difficulty': 'intermediate',
            'scenario_data': json.dumps({
                'steps': [
                    'Wait for a natural pause',
                    'Make eye contact with the group',
                    'Say "May I join you?" or "Mind if I join?"',
                    'Listen before contributing',
                    'Add relevant comments when appropriate'
                ],
                'tips': [
                    'Read body language - are they welcoming?',
                    'Listen more than you speak at first',
                    'It\'s okay to just listen sometimes'
                ]
            })
        },
        {
            'title': 'Ordering Food at Restaurant',
            'description': 'Practice ordering food and interacting with restaurant staff',
            'category': 'daily_life',
            'difficulty': 'beginner',
            'scenario_data': json.dumps({
                'steps': [
                    'Look at the menu before the server comes',
                    'Make eye contact when ordering',
                    'Speak clearly: "I\'d like..." or "Can I have..."',
                    'Ask questions if needed: "What comes with that?"',
                    'Say "Thank you" when they take your order'
                ],
                'tips': [
                    'Take your time to decide',
                    'It\'s okay to ask about ingredients',
                    'Servers want to help you have a good meal'
                ]
            })
        },
        {
            'title': 'Making Small Talk',
            'description': 'Learn to have casual, friendly conversations',
            'category': 'conversation',
            'difficulty': 'intermediate',
            'scenario_data': json.dumps({
                'steps': [
                    'Start with a greeting',
                    'Comment on something shared (weather, event, etc.)',
                    'Ask open-ended questions',
                    'Share something about yourself',
                    'Listen actively and respond'
                ],
                'tips': [
                    'Safe topics: weather, local events, hobbies',
                    'Avoid personal or controversial topics',
                    'Show genuine interest in their responses'
                ]
            })
        },
        {
            'title': 'Dealing with Conflict',
            'description': 'Learn to handle disagreements calmly and respectfully',
            'category': 'workplace',
            'difficulty': 'advanced',
            'scenario_data': json.dumps({
                'steps': [
                    'Stay calm and take a deep breath',
                    'Listen to their perspective',
                    'Use "I" statements: "I feel..." or "I think..."',
                    'Find common ground',
                    'Suggest a solution together'
                ],
                'tips': [
                    'It\'s okay to take a break if emotions are high',
                    'Focus on the issue, not the person',
                    'Sometimes agreeing to disagree is okay'
                ]
            })
        },
        {
            'title': 'Job Interview Practice',
            'description': 'Prepare for job interviews with confidence',
            'category': 'workplace',
            'difficulty': 'advanced',
            'scenario_data': json.dumps({
                'steps': [
                    'Arrive 10 minutes early',
                    'Greet the interviewer with a firm handshake',
                    'Make eye contact and speak clearly',
                    'Answer questions honestly and positively',
                    'Ask thoughtful questions about the job',
                    'Thank them for their time'
                ],
                'tips': [
                    'Practice common interview questions beforehand',
                    'Dress professionally and appropriately',
                    'It\'s okay to take a moment to think before answering'
                ]
            })
        },
        {
            'title': 'Making a Phone Call',
            'description': 'Practice making phone calls for appointments or information',
            'category': 'daily_life',
            'difficulty': 'intermediate',
            'scenario_data': json.dumps({
                'steps': [
                    'Write down what you want to say beforehand',
                    'Dial the number carefully',
                    'Wait for them to answer and say hello',
                    'Introduce yourself: "Hi, this is [your name]"',
                    'State your reason for calling clearly',
                    'Listen carefully to their response',
                    'Thank them before hanging up'
                ],
                'tips': [
                    'Have a pen and paper ready to write notes',
                    'Speak slowly and clearly',
                    'It\'s okay to ask them to repeat something'
                ]
            })
        }
    ]
    
    for scenario_data in scenarios:
        if not SocialScenario.query.filter_by(title=scenario_data['title']).first():
            scenario = SocialScenario(**scenario_data)
            db.session.add(scenario)
            print(f"✅ Added social scenario: {scenario_data['title']}")
    
    # Create common communication phrases
    phrases = [
        {'phrase': 'I need help', 'category': 'help', 'emoji': '🆘'},
        {'phrase': 'I am hungry', 'category': 'needs', 'emoji': '🍽️'},
        {'phrase': 'I am thirsty', 'category': 'needs', 'emoji': '🥤'},
        {'phrase': 'I am tired', 'category': 'feelings', 'emoji': '😴'},
        {'phrase': 'I am happy', 'category': 'feelings', 'emoji': '😊'},
        {'phrase': 'I am sad', 'category': 'feelings', 'emoji': '😢'},
        {'phrase': 'I am angry', 'category': 'feelings', 'emoji': '😠'},
        {'phrase': 'I am confused', 'category': 'feelings', 'emoji': '😕'},
        {'phrase': 'I am anxious', 'category': 'feelings', 'emoji': '😰'},
        {'phrase': 'I am calm', 'category': 'feelings', 'emoji': '😌'},
        {'phrase': 'I am excited', 'category': 'feelings', 'emoji': '🤩'},
        {'phrase': 'Thank you', 'category': 'politeness', 'emoji': '🙏'},
        {'phrase': 'Please', 'category': 'politeness', 'emoji': '🤲'},
        {'phrase': 'You\'re welcome', 'category': 'politeness', 'emoji': '😊'},
        {'phrase': 'Excuse me', 'category': 'politeness', 'emoji': '🙋'},
        {'phrase': 'I\'m sorry', 'category': 'politeness', 'emoji': '😔'},
        {'phrase': 'I love you', 'category': 'emotions', 'emoji': '❤️'},
        {'phrase': 'I miss you', 'category': 'emotions', 'emoji': '💙'},
        {'phrase': 'Good morning', 'category': 'greetings', 'emoji': '🌅'},
        {'phrase': 'Good afternoon', 'category': 'greetings', 'emoji': '☀️'},
        {'phrase': 'Good evening', 'category': 'greetings', 'emoji': '🌆'},
        {'phrase': 'Good night', 'category': 'greetings', 'emoji': '🌙'},
        {'phrase': 'Hello', 'category': 'greetings', 'emoji': '👋'},
        {'phrase': 'Goodbye', 'category': 'greetings', 'emoji': '👋'},
        {'phrase': 'See you later', 'category': 'greetings', 'emoji': '👋'},
        {'phrase': 'I want to play', 'category': 'activities', 'emoji': '🎮'},
        {'phrase': 'I want to read', 'category': 'activities', 'emoji': '📚'},
        {'phrase': 'I want to watch TV', 'category': 'activities', 'emoji': '📺'},
        {'phrase': 'I want to go outside', 'category': 'activities', 'emoji': '🚶'},
        {'phrase': 'I want to rest', 'category': 'activities', 'emoji': '🛏️'},
        {'phrase': 'I need a break', 'category': 'self_care', 'emoji': '⏸️'},
        {'phrase': 'I am overwhelmed', 'category': 'self_care', 'emoji': '😰'},
        {'phrase': 'I need quiet time', 'category': 'self_care', 'emoji': '🤫'},
        {'phrase': 'I need space', 'category': 'self_care', 'emoji': '🌌'},
        {'phrase': 'I understand', 'category': 'communication', 'emoji': '✅'},
        {'phrase': 'I don\'t understand', 'category': 'communication', 'emoji': '❓'},
        {'phrase': 'Can you repeat that?', 'category': 'communication', 'emoji': '🔄'},
        {'phrase': 'Can you speak slower?', 'category': 'communication', 'emoji': '🐌'},
        {'phrase': 'I need more time', 'category': 'communication', 'emoji': '⏰'},
        {'phrase': 'Yes', 'category': 'responses', 'emoji': '✅'},
        {'phrase': 'No', 'category': 'responses', 'emoji': '❌'},
        {'phrase': 'Maybe', 'category': 'responses', 'emoji': '🤔'},
        {'phrase': 'I don\'t know', 'category': 'responses', 'emoji': '🤷'},
    ]
    
    for phrase_data in phrases:
        if not CommunicationPhrase.query.filter_by(phrase=phrase_data['phrase']).first():
            phrase = CommunicationPhrase(**phrase_data)
            db.session.add(phrase)
            print(f"✅ Added communication phrase: {phrase_data['phrase']}")
    
    # Create sample routines
    sample_routines = [
        {
            'title': 'Morning Routine',
            'description': 'Start your day with structure and calm',
            'time': '07:00',
            'days': 'daily',
            'tasks': [
                'Wake up and stretch',
                'Brush teeth',
                'Wash face',
                'Get dressed',
                'Eat breakfast',
                'Take medications if needed',
                'Check the weather',
                'Prepare for the day'
            ]
        },
        {
            'title': 'Evening Routine',
            'description': 'Wind down peacefully for better sleep',
            'time': '20:00',
            'days': 'daily',
            'tasks': [
                'Put away daytime items',
                'Take a shower or bath',
                'Brush teeth',
                'Put on comfortable clothes',
                'Read a book or listen to music',
                'Practice deep breathing',
                'Get into bed',
                'Think of three good things from today'
            ]
        },
        {
            'title': 'School Preparation',
            'description': 'Get ready for school with confidence',
            'time': '07:30',
            'days': 'weekdays',
            'tasks': [
                'Check school schedule',
                'Pack backpack with books',
                'Pack lunch or lunch money',
                'Bring water bottle',
                'Check homework is complete',
                'Say goodbye to family',
                'Leave for school on time'
            ]
        },
        {
            'title': 'Weekend Self-Care',
            'description': 'Take care of yourself on weekends',
            'time': '10:00',
            'days': 'weekends',
            'tasks': [
                'Sleep in a little longer',
                'Do something you enjoy',
                'Spend time in nature',
                'Connect with friends or family',
                'Work on a hobby',
                'Prepare for the upcoming week',
                'Relax and recharge'
            ]
        },
        {
            'title': 'Meal Preparation',
            'description': 'Prepare healthy meals independently',
            'time': '12:00',
            'days': 'daily',
            'tasks': [
                'Wash hands thoroughly',
                'Check what ingredients are available',
                'Choose a simple, healthy meal',
                'Follow recipe step by step',
                'Clean up as you cook',
                'Set the table nicely',
                'Enjoy your meal mindfully',
                'Clean dishes after eating'
            ]
        }
    ]
    
    for routine_data in sample_routines:
        if not Routine.query.filter_by(title=routine_data['title']).first():
            # Create routine
            routine = Routine(
                title=routine_data['title'],
                description=routine_data['description'],
                time=routine_data['time'],
                days=routine_data['days']
            )
            db.session.add(routine)
            db.session.flush()  # Get the ID
            
            # Add tasks
            for i, task_text in enumerate(routine_data['tasks']):
                task = RoutineTask(
                    routine_id=routine.id,
                    task=task_text,
                    order=i
                )
                db.session.add(task)
            
            print(f"✅ Added routine: {routine_data['title']} with {len(routine_data['tasks'])} tasks")
    
    # Create sample learning progress entries
    sample_progress = [
        {
            'lesson_id': 'comm_001',
            'lesson_title': 'Basic Greetings',
            'category': 'communication',
            'is_completed': True,
            'score': 85,
            'attempts': 2
        },
        {
            'lesson_id': 'comm_002',
            'lesson_title': 'Asking for Help',
            'category': 'communication',
            'is_completed': True,
            'score': 92,
            'attempts': 1
        },
        {
            'lesson_id': 'social_001',
            'lesson_title': 'Making Friends',
            'category': 'social',
            'is_completed': False,
            'score': 65,
            'attempts': 3
        },
        {
            'lesson_id': 'daily_001',
            'lesson_title': 'Morning Routine',
            'category': 'daily_skills',
            'is_completed': True,
            'score': 88,
            'attempts': 1
        },
        {
            'lesson_id': 'social_002',
            'lesson_title': 'Sharing and Taking Turns',
            'category': 'social',
            'is_completed': False,
            'score': 70,
            'attempts': 2
        }
    ]
    
    for progress_data in sample_progress:
        if not LearningProgress.query.filter_by(lesson_id=progress_data['lesson_id']).first():
            progress = LearningProgress(**progress_data)
            db.session.add(progress)
            print(f"✅ Added learning progress: {progress_data['lesson_title']}")
    
    # Create sample emotion entries for the past week
    sample_emotions = [
        {'emotion': 'happy', 'intensity': 8, 'notes': 'Had a great day with friends!'},
        {'emotion': 'anxious', 'intensity': 6, 'notes': 'Worried about the test tomorrow'},
        {'emotion': 'calm', 'intensity': 7, 'notes': 'Enjoyed some quiet reading time'},
        {'emotion': 'excited', 'intensity': 9, 'notes': 'Looking forward to the weekend!'},
        {'emotion': 'sad', 'intensity': 4, 'notes': 'Missing my family today'},
        {'emotion': 'happy', 'intensity': 7, 'notes': 'Completed my morning routine successfully'},
        {'emotion': 'confused', 'intensity': 5, 'notes': 'Didn\'t understand the instructions'},
        {'emotion': 'proud', 'intensity': 8, 'notes': 'Finished my project on time'},
        {'emotion': 'tired', 'intensity': 6, 'notes': 'Long day, need to rest'},
        {'emotion': 'grateful', 'intensity': 9, 'notes': 'Thankful for all the support I receive'}
    ]
    
    # Add emotions from the past week
    for i, emotion_data in enumerate(sample_emotions):
        # Create timestamps spread over the past week
        days_ago = 7 - (i % 7)
        timestamp = datetime.utcnow() - timedelta(days=days_ago, hours=i*2)
        
        emotion = Emotion(
            emotion=emotion_data['emotion'],
            intensity=emotion_data['intensity'],
            notes=emotion_data['notes'],
            timestamp=timestamp
        )
        db.session.add(emotion)
    
    print(f"✅ Added {len(sample_emotions)} sample emotion entries")
    
    # Commit all changes
    try:
        db.session.commit()
        print("🎉 Database seeding completed successfully!")
        print("\n📊 Summary:")
        print(f"   • {len(scenarios)} Social Scenarios")
        print(f"   • {len(phrases)} Communication Phrases")
        print(f"   • {len(sample_routines)} Sample Routines")
        print(f"   • {len(sample_progress)} Learning Progress Entries")
        print(f"   • {len(sample_emotions)} Emotion Entries")
        print("\n✨ Your AutismHelper database is ready to use!")
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error during seeding: {e}")
        raise

def clear_database():
    """Clear all data from database (use with caution!)"""
    print("🗑️ Clearing database...")
    
    # Delete all records (in correct order due to foreign keys)
    Emotion.query.delete()
    RoutineTask.query.delete()
    Routine.query.delete()
    LearningProgress.query.delete()
    SocialScenario.query.delete()
    CommunicationPhrase.query.delete()
    
    # Keep the default user
    users = User.query.all()
    for user in users[1:]:  # Keep first user, delete others
        db.session.delete(user)
    
    db.session.commit()
    print("✅ Database cleared!")

if __name__ == '__main__':
    from app import app
    
    with app.app_context():
        # Uncomment the next line if you want to clear existing data first
        # clear_database()
        
        seed_database()
