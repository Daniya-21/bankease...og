import re
import json
from datetime import datetime
from collections import Counter

class BankingAIAnalyzer:
    def __init__(self):
        self.domains = {
            'digital-banking': {
                'keywords': ['app', 'mobile', 'online', 'website', 'digital', 'login', 'password', 
                           'transaction', 'transfer', 'upi', 'internet banking', 'mobile banking'],
                'team': 'IT Support'
            },
            'customer-service': {
                'keywords': ['service', 'support', 'representative', 'agent', 'call', 'response', 
                           'wait', 'time', 'help', 'assistance', 'executive'],
                'team': 'Customer Support'
            },
            'account-management': {
                'keywords': ['account', 'balance', 'statement', 'withdrawal', 'deposit', 'savings', 
                           'current', 'overdraft', 'minimum balance', 'account opening'],
                'team': 'Operations'
            },
            'cards': {
                'keywords': ['card', 'debit', 'credit', 'atm', 'pin', 'transaction', 'block', 
                           'replacement', 'limit', 'reward points', 'card payment'],
                'team': 'Card Services'
            },
            'loans': {
                'keywords': ['loan', 'interest', 'emi', 'mortgage', 'personal loan', 'home loan', 
                           'car loan', 'approval', 'disbursement', 'repayment'],
                'team': 'Loan Department'
            },
            'fraud-security': {
                'keywords': ['fraud', 'security', 'unauthorized', 'hack', 'theft', 'suspect', 
                           'block', 'security', 'otp', 'verification', 'suspicious'],
                'team': 'Fraud Investigation'
            },
            'charges-fees': {
                'keywords': ['fee', 'charge', 'cost', 'payment', 'maintenance', 'penalty', 
                           'service charge', 'annual fee', 'hidden charges', 'refund'],
                'team': 'Billing Department'
            }
        }
        
        self.sentiment_words = {
            'positive': ['good', 'great', 'excellent', 'awesome', 'amazing', 'happy', 'satisfied',
                        'thanks', 'thank you', 'helpful', 'easy', 'fast', 'quick', 'smooth',
                        'efficient', 'professional', 'outstanding', 'impressed', 'recommend'],
            'negative': ['bad', 'terrible', 'awful', 'horrible', 'angry', 'frustrated', 'disappointed',
                        'slow', 'difficult', 'problem', 'issue', 'error', 'failed', 'poor',
                        'useless', 'worst', 'avoid', 'complaint', 'disgusting']
        }
    
    def preprocess_text(self, text):
        """Preprocess text for analysis"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
        text = re.sub(r'\d+', '', text)      # Remove numbers
        return text
    
    def analyze_sentiment(self, text):
        """Advanced sentiment analysis"""
        text = self.preprocess_text(text)
        words = text.split()
        
        # Rule-based scoring
        positive_score = sum(1 for word in words if word in self.sentiment_words['positive'])
        negative_score = sum(1 for word in words if word in self.sentiment_words['negative'])
        
        # Determine sentiment
        if positive_score > negative_score:
            sentiment = 'positive'
            confidence = min(100, (positive_score / (positive_score + negative_score + 1)) * 100)
        elif negative_score > positive_score:
            sentiment = 'negative'
            confidence = min(100, (negative_score / (positive_score + negative_score + 1)) * 100)
        else:
            sentiment = 'neutral'
            confidence = 50
        
        return {
            'sentiment': sentiment,
            'confidence': round(confidence),
            'positive_keywords': [word for word in words if word in self.sentiment_words['positive']],
            'negative_keywords': [word for word in words if word in self.sentiment_words['negative']]
        }
    
    def categorize_domain(self, text):
        """Categorize feedback into banking domains"""
        text = self.preprocess_text(text)
        domain_scores = {}
        
        for domain, info in self.domains.items():
            score = 0
            matched_keywords = []
            
            for keyword in info['keywords']:
                if keyword in text:
                    score += 1
                    matched_keywords.append(keyword)
            
            domain_scores[domain] = {
                'score': score,
                'keywords': matched_keywords,
                'team': info['team']
            }
        
        # Find domain with highest score
        if domain_scores:
            best_domain = max(domain_scores.items(), key=lambda x: x[1]['score'])
            if best_domain[1]['score'] > 0:
                return {
                    'domain': best_domain[0],
                    'confidence': min(100, (best_domain[1]['score'] / len(best_domain[1]['keywords'])) * 100),
                    'matched_keywords': best_domain[1]['keywords'],
                    'suggested_team': best_domain[1]['team']
                }
        
        return {
            'domain': 'general',
            'confidence': 0,
            'matched_keywords': [],
            'suggested_team': 'General Support'
        }
    
    def comprehensive_analysis(self, feedback_text, customer_info=None):
        """Perform comprehensive AI analysis on feedback"""
        # Sentiment analysis
        sentiment_result = self.analyze_sentiment(feedback_text)
        
        # Domain categorization
        domain_result = self.categorize_domain(feedback_text)
        
        # Priority calculation
        priority = self.calculate_priority(sentiment_result, domain_result)
        
        # Generate insights
        insights = self.generate_insights(sentiment_result, domain_result)
        
        return {
            'timestamp': datetime.now().isoformat(),
            'customer_info': customer_info or {},
            'text_analysis': {
                'original_text': feedback_text,
                'word_count': len(feedback_text.split()),
                'character_count': len(feedback_text)
            },
            'sentiment_analysis': sentiment_result,
            'domain_categorization': domain_result,
            'priority_level': priority,
            'ai_insights': insights,
            'recommended_actions': self.generate_recommendations(sentiment_result, domain_result)
        }
    
    def calculate_priority(self, sentiment_result, domain_result):
        """Calculate priority level based on sentiment and domain"""
        priority_score = 0
        
        # Sentiment impact
        if sentiment_result['sentiment'] == 'negative':
            priority_score += 3
        elif sentiment_result['sentiment'] == 'positive':
            priority_score += 1
        
        # Domain criticality
        critical_domains = ['fraud-security', 'digital-banking', 'cards']
        if domain_result['domain'] in critical_domains:
            priority_score += 2
        
        # Determine priority level
        if priority_score >= 4:
            return 'high'
        elif priority_score >= 2:
            return 'medium'
        else:
            return 'low'
    
    def generate_insights(self, sentiment_result, domain_result):
        """Generate AI insights from analysis"""
        insights = []
        
        # Sentiment insights
        if sentiment_result['sentiment'] == 'negative':
            insights.append("Customer expressed dissatisfaction requiring immediate attention")
        elif sentiment_result['sentiment'] == 'positive':
            insights.append("Positive feedback indicating good customer experience")
        
        # Domain-specific insights
        if domain_result['domain'] == 'fraud-security':
            insights.append("Security-related issue detected - high priority")
        elif domain_result['domain'] == 'digital-banking':
            insights.append("Digital platform feedback - valuable for UX improvements")
        
        # Keyword insights
        if sentiment_result['positive_keywords']:
            insights.append(f"Positive aspects: {', '.join(sentiment_result['positive_keywords'])}")
        if sentiment_result['negative_keywords']:
            insights.append(f"Areas of concern: {', '.join(sentiment_result['negative_keywords'])}")
        
        return insights
    
    def generate_recommendations(self, sentiment_result, domain_result):
        """Generate actionable recommendations"""
        recommendations = []
        
        if sentiment_result['sentiment'] == 'negative':
            recommendations.append("Consider immediate follow-up with customer")
            recommendations.append("Review related processes for improvement")
        
        if domain_result['domain'] in ['fraud-security', 'cards']:
            recommendations.append("Escalate to specialized team for investigation")
        
        return recommendations

# Example usage and API
class FeedbackAPI:
    def __init__(self):
        self.analyzer = BankingAIAnalyzer()
        self.feedbacks_db = []
    
    def submit_feedback(self, feedback_data):
        """Submit new feedback for AI analysis"""
        analysis = self.analyzer.comprehensive_analysis(
            feedback_data['text'],
            feedback_data.get('customer_info', {})
        )
        
        feedback_record = {
            'id': f"FB{len(self.feedbacks_db) + 1:06d}",
            'timestamp': datetime.now().isoformat(),
            'customer_info': feedback_data.get('customer_info', {}),
            'text': feedback_data['text'],
            'analysis': analysis,
            'status': 'analyzed'
        }
        
        self.feedbacks_db.append(feedback_record)
        return feedback_record
    
    def get_domain_insights(self, domain=None):
        """Get insights for specific domain or all domains"""
        if domain:
            domain_feedbacks = [fb for fb in self.feedbacks_db 
                              if fb['analysis']['domain_categorization']['domain'] == domain]
        else:
            domain_feedbacks = self.feedbacks_db
        
        return self.generate_analytics_report(domain_feedbacks)
    
    def generate_analytics_report(self, analyzed_feedbacks):
        """Generate comprehensive analytics report"""
        if not analyzed_feedbacks:
            return {}
        
        # Simple analytics
        sentiment_count = {'positive': 0, 'negative': 0, 'neutral': 0}
        domain_count = {}
        
        for feedback in analyzed_feedbacks:
            sentiment = feedback['analysis']['sentiment_analysis']['sentiment']
            domain = feedback['analysis']['domain_categorization']['domain']
            
            sentiment_count[sentiment] = sentiment_count.get(sentiment, 0) + 1
            domain_count[domain] = domain_count.get(domain, 0) + 1
        
        return {
            'summary': {
                'total_feedbacks': len(analyzed_feedbacks),
                'positive_count': sentiment_count['positive'],
                'negative_count': sentiment_count['negative'],
                'neutral_count': sentiment_count['neutral'],
                'domains_covered': len(domain_count)
            },
            'sentiment_distribution': sentiment_count,
            'domain_distribution': domain_count
        }

# Example usage
if __name__ == "__main__":
    # Initialize API
    api = FeedbackAPI()
    
    # Sample feedback
    sample_feedback = {
        "customer_info": {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "customer_type": "premium"
        },
        "text": "I'm very disappointed with the mobile banking app. It's very slow and transactions are failing frequently. This is causing me a lot of inconvenience."
    }
    
    # Analyze feedback
    result = api.submit_feedback(sample_feedback)
    print("=== AI ANALYSIS RESULT ===")
    print(f"Sentiment: {result['analysis']['sentiment_analysis']['sentiment']} ({result['analysis']['sentiment_analysis']['confidence']}%)")
    print(f"Domain: {result['analysis']['domain_categorization']['domain']}")
    print(f"Priority: {result['analysis']['priority_level']}")
    print(f"Suggested Team: {result['analysis']['domain_categorization']['suggested_team']}")
    print("\nAI Insights:")
    for insight in result['analysis']['ai_insights']:
        print(f"- {insight}")