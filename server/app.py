from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import socket
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Get server information
SERVER_NAME = os.environ.get('SERVER_NAME', socket.gethostname())
SERVER_PORT = int(os.environ.get('SERVER_PORT', 5000))

@app.route('/')
def index():
    """Serve the login page"""
    return send_from_directory('../web', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files (CSS, JS)"""
    return send_from_directory('../web', path)

@app.route('/login', methods=['POST'])
def login():
    """Handle login requests"""
    try:
        # Get JSON data from request
        data = request.get_json()
        
        if not data:
            return jsonify({
                'error': 'لم يتم إرسال بيانات',
                'success': False
            }), 400
        
        username = data.get('username', '')
        password = data.get('password', '')
        
        # Validate inputs
        if not username or not password:
            return jsonify({
                'error': 'اسم المستخدم وكلمة المرور مطلوبان',
                'success': False
            }), 400
        
        # Simple validation (accept any non-empty credentials for demo)
        if len(username) < 3:
            return jsonify({
                'error': 'اسم المستخدم يجب أن يكون 3 أحرف على الأقل',
                'success': False
            }), 400
        
        if len(password) < 4:
            return jsonify({
                'error': 'كلمة المرور يجب أن تكون 4 أحرف على الأقل',
                'success': False
            }), 400
        
        # Success response
        response_data = {
            'success': True,
            'message': f'مرحباً {username}! تم تسجيل الدخول بنجاح',
            'username': username,
            'server': SERVER_NAME,
            'port': SERVER_PORT,
            'timestamp': datetime.now().isoformat()
        }
        
        # Log the request
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Login request from {username} - Server: {SERVER_NAME}:{SERVER_PORT}")
        
        return jsonify(response_data), 200
        
    except Exception as e:
        print(f"Error processing login: {str(e)}")
        return jsonify({
            'error': 'حدث خطأ في الخادم',
            'success': False
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'server': SERVER_NAME,
        'port': SERVER_PORT,
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/info', methods=['GET'])
def info():
    """Server information endpoint"""
    return jsonify({
        'server': SERVER_NAME,
        'port': SERVER_PORT,
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    }), 200

if __name__ == '__main__':
    print(f"🚀 Starting Flask server: {SERVER_NAME} on port {SERVER_PORT}")
    print(f"📍 Access the application at: http://localhost:{SERVER_PORT}")
    print(f"🏥 Health check at: http://localhost:{SERVER_PORT}/health")
    print("-" * 60)
    
    app.run(
        host='0.0.0.0',
        port=SERVER_PORT,
        debug=True
    )
