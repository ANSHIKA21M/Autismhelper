import re
from datetime import datetime
import random

class IntentProcessor:
    def __init__(self):
        self.emotion_keywords = {
            'happy': ['happy', 'joy', 'excited', 'good', 'great', 'awesome', 'wonderful', 'glad', 'cheerful'],
            'sad': ['sad', 'down', 'upset', 'crying', 'depressed', 'blue', 'unhappy', 'miserable'],
            'angry': ['angry', 'mad', 'frustrated', 'annoyed', 'furious', 'irritated', 'rage'],
            'anxious': ['anxious', 'worried', 'nervous', 'scared', 'afraid', 'panic', 'stress'],
            'calm': ['calm', 'peaceful', 'relaxed', 'serene', 'tranquil', 'quiet', 'still'],
            'confused': ['confused', 'lost', 'puzzled', 'uncertain', 'unclear', 'bewildered'],
            'tired': ['tired', 'exhausted', 'sleepy', 'weary', 'fatigue', 'drained'],
            'excited': ['excited', 'thrilled', 'enthusiastic', 'eager', 'pumped']
        }
        
        self.help_keywords = ['help', 'assist', 'support', 'need', 'stuck', 'problem', 'issue']
        self.greeting_keywords = ['hello', 'hi', 'hey', 'good morning', 'good afternoon', 'greetings']
        self.routine_keywords = ['routine', 'schedule', 'time', 'when', 'daily', 'morning', 'evening']
        self.learning_keywords = ['learn', 'practice', 'lesson', 'study', 'teach', 'education']
        self.social_keywords = ['social', 'friends', 'talk', 'conversation', 'people', 'interact']
        
    def detect_emotion(self, text):
        """Detect emotion from text input"""
        if not text:
            return 'neutral'
            
        text_lower = text.lower()
        detected_emotions = []
        
        for emotion, keywords in self.emotion_keywords.items():
            for keyword in keywords:
                if keyword in text_lower:
                    detected_emotions.append(emotion)
                    break
        
        return detected_emotions[0] if detected_emotions else 'neutral'
    
    def detect_intent(self, text):
        """Detect user intent from text"""
        if not text:
            return 'general_conversation'
            
        text_lower = text.lower()
        
        # Check for help requests
        if any(word in text_lower for word in self.help_keywords):
            return 'help_request'
        
        # Check for greetings
        if any(word in text_lower for word in self.greeting_keywords):
            return 'greeting'
        
        # Check for emotion expression
        emotion = self.detect_emotion(text)
        if emotion != 'neutral':
            return 'emotion_expression'
        
        # Check for routine/schedule related
        if any(word in text_lower for word in self.routine_keywords):
            return 'routine_query'
        
        # Check for learning related
        if any(word in text_lower for word in self.learning_keywords):
            return 'learning_request'
            
        # Check for social related
        if any(word in text_lower for word in self.social_keywords):
            return 'social_request'
        
        return 'general_conversation'
    
    def generate_response(self, intent, emotion=None, context=None):
        """Generate appropriate response based on intent and emotion"""
        responses = {
            'help_request': [
                "I'm here to help! What do you need assistance with?",
                "How can I support you today?",
                "Let me help you with that! What's going on?",
                "I'm ready to assist. Tell me what you need."
            ],
            'greeting': [
                "Hello! How are you feeling today?",
                "Hi there! I'm happy to see you!",
                "Good to see you! What would you like to do?",
                "Hello! I'm ARIA, your autism support assistant. How can I help?"
            ],
            'emotion_expression': {
                'happy': [
                    "That's wonderful! I'm so happy for you!", 
                    "Great to hear you're feeling good!",
                    "Your happiness makes me happy too!",
                    "That's fantastic! Keep that positive energy!"
                ],
                'sad': [
                    "I'm sorry you're feeling sad. Would you like to try some calming activities?", 
                    "It's okay to feel sad sometimes. I'm here for you.",
                    "Let's work through this together. Would you like to talk about it?",
                    "Sad feelings are normal. Would you like some coping strategies?"
                ],
                'angry': [
                    "I understand you're feeling angry. Let's try some breathing exercises.", 
                    "Take a deep breath. Would you like to go to the Calm Corner?",
                    "Anger is a normal emotion. Let's find healthy ways to express it.",
                    "I can help you manage these feelings. Try counting to 10 with me."
                ],
                'anxious': [
                    "I can help you feel calmer. Would you like to try some relaxation techniques?", 
                    "Let's take this one step at a time.",
                    "Anxiety can be overwhelming. Let's practice some breathing together.",
                    "You're safe here. Would you like to try a calming exercise?"
                ],
                'calm': [
                    "That's great that you're feeling calm and peaceful!", 
                    "Wonderful! A calm mind is a happy mind.",
                    "I'm glad you're feeling serene. That's a beautiful state to be in.",
                    "Calmness is a superpower. You're doing great!"
                ],
                'tired': [
                    "It sounds like you need some rest. Would you like to take a break?",
                    "Being tired is tough. Maybe a quiet activity or a nap would help."
                ],
                'excited': [
                    "That's so exciting! I'm happy you're feeling this way!",
                    "Your excitement is contagious! What are you excited about?"
                ],
                'confused': [
                    "I understand you're confused. Can you tell me more about what's unclear?",
                    "Let's break it down together. What part is confusing you?"
                ]
            },
            'routine_query': [
                "Let me help you with your routine! Check the Routine Helper.",
                "Your schedule is important. Let's look at what's coming up.",
                "Routines help us feel secure. What would you like to plan?",
                "I can help you organize your day. What routine are you thinking about?"
            ],
            'learning_request': [
                "Great! Learning new things is exciting. Check out the Learning Mode!",
                "I love that you want to learn! Let's explore some lessons together.",
                "Learning is a wonderful journey. What would you like to learn about?",
                "There are so many interesting things to discover. What interests you?"
            ],
            'social_request': [
                "Social skills are important! Let's practice in the Social Guide.",
                "Making friends and talking to people can be fun. Want to practice?",
                "I can help you with social situations. What would you like to work on?",
                "Social interactions are skills we can learn and improve together."
            ],
            'general_conversation': [
                "That's interesting! Tell me more.",
                "I'm listening. How can I help you today?",
                "Thanks for sharing that with me!",
                "I'm here to support you. What's on your mind?",
                "Every conversation with you teaches me something new."
            ]
        }
        
        if intent == 'emotion_expression' and emotion and emotion in responses[intent]:
            return random.choice(responses[intent][emotion])
        elif intent in responses:
            if isinstance(responses[intent], list):
                return random.choice(responses[intent])
            else:
                return random.choice(responses['general_conversation'])
        else:
            return random.choice(responses['general_conversation'])
    
    def extract_routine_time(self, text):
        """Extract time from routine-related text"""
        time_pattern = r'(\d{1,2}):(\d{2})|(\d{1,2})\s*(am|pm|AM|PM)'
        match = re.search(time_pattern, text)
        if match:
            return match.group(0)
        return None
    
    def simplify_text(self, text):
        """Simplify complex text for easier understanding"""
        replacements = {
            'utilize': 'use',
            'commence': 'start',
            'terminate': 'end',
            'acquire': 'get',
            'assistance': 'help',
            'difficult': 'hard',
            'excellent': 'great',
            'immediately': 'now',
            'approximately': 'about',
            'subsequently': 'then',
            'therefore': 'so',
            'however': 'but',
            'furthermore': 'also'
        }
        
        simplified = text
        for complex_word, simple_word in replacements.items():
            simplified = simplified.replace(complex_word, simple_word)
        
        return simplified
    
    def get_coping_strategy(self, emotion):
        """Get specific coping strategies for different emotions"""
        strategies = {
            'anxious': [
                "Try the 5-4-3-2-1 technique: Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste.",
                "Take slow, deep breaths. Breathe in for 4 counts, hold for 4, breathe out for 4.",
                "Try progressive muscle relaxation: tense and then relax each muscle group.",
                "Go to a quiet space and listen to calming music."
            ],
            'angry': [
                "Count to 10 slowly before responding.",
                "Try physical exercise like jumping jacks or walking.",
                "Use 'I' statements to express your feelings: 'I feel angry when...'",
                "Take a break from the situation and return when you feel calmer."
            ],
            'sad': [
                "It's okay to feel sad. Talk to someone you trust about your feelings.",
                "Try doing something you enjoy, like listening to music or drawing.",
                "Remember that sad feelings will pass. You won't feel this way forever.",
                "Watch a favorite movie or read a comforting book."
            ],
            'confused': [
                "Let's break it down into smaller steps. What is the first thing we need to understand?",
                "Can you tell me what part is unclear? I can try to explain it differently.",
                "It's okay to ask questions. Let's find the information you need."
            ],
            'tired': [
                "It sounds like you need some rest. Sometimes a break is exactly what you need.",
                "Listen to your body. Maybe a short nap or a quiet activity would help.",
                "Try to relax in a comfortable place for a few minutes."
            ]
        }
        
        return random.choice(strategies.get(emotion, ["Take a deep breath and remember that you're doing great. I'm here to support you."]))
