from flask import Flask, request, jsonify
from flask_cors import CORS
from ai_analyzer import FeedbackAPI
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize the AI analyzer
api = FeedbackAPI()

@app.route('/api/ai/analyze', methods=['POST'])
def analyze_feedback():
    """Analyze feedback with AI"""
    try:
        data = request.json
        if not data or 'text' not in data:
            return jsonify({'error': 'Missing feedback text'}), 400
        
        result = api.submit_feedback(data)
        return jsonify({
            'success': True,
            'data': result
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai/insights', methods=['GET'])
def get_insights():
    """Get domain insights"""
    try:
        domain = request.args.get('domain')
        insights = api.get_domain_insights(domain)
        return jsonify({
            'success': True,
            'data': insights
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai/feedbacks', methods=['GET'])
def get_feedbacks():
    """Get all analyzed feedbacks"""
    try:
        return jsonify({
            'success': True,
            'data': api.feedbacks_db
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/ai/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'OK',
        'service': 'BankEase AI API',
        'timestamp': '2024-01-15T10:00:00Z'
    })

if __name__ == '__main__':
    port = int(os.environ.get('AI_PORT', 5001))
    
    print(f"🚀 BankEase AI API Server Started!")
    print(f"📍 Running on: http://localhost:{port}")
    print(f"📊 AI Analysis: http://localhost:{port}/api/ai/analyze")
    print(f"💡 Insights: http://localhost:{port}/api/ai/insights")
    
    app.run(port=port, debug=True)