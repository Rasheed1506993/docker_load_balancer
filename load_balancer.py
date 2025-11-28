from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from datetime import datetime
import threading

app = Flask(__name__)
CORS(app)

# Define backend servers with their weights
SERVERS = [
    {'url': 'http://localhost:5001/login', 'name': 'Server-1', 'weight': 3, 'port': 5001},
    {'url': 'http://localhost:5002/login', 'name': 'Server-2', 'weight': 2, 'port': 5002},
    {'url': 'http://localhost:5003/login', 'name': 'Server-3', 'weight': 1, 'port': 5003},
]

# Statistics
stats = {
    'total_requests': 0,
    'server_requests': {server['name']: 0 for server in SERVERS},
    'start_time': datetime.now()
}
stats_lock = threading.Lock()

class WeightedRoundRobin:
    """Weighted Round Robin load balancing algorithm"""
    
    def __init__(self, servers):
        self.servers = servers
        self.current_index = 0
        self.current_weight = 0
        self.max_weight = max(server['weight'] for server in servers)
        self.gcd_weight = self._gcd_of_weights()
        
    def _gcd(self, a, b):
        """Calculate Greatest Common Divisor"""
        while b:
            a, b = b, a % b
        return a
    
    def _gcd_of_weights(self):
        """Calculate GCD of all server weights"""
        weights = [server['weight'] for server in self.servers]
        result = weights[0]
        for weight in weights[1:]:
            result = self._gcd(result, weight)
        return result
    
    def get_next_server(self):
        """Get next server based on Weighted Round Robin algorithm"""
        while True:
            self.current_index = (self.current_index + 1) % len(self.servers)
            
            if self.current_index == 0:
                self.current_weight = self.current_weight - self.gcd_weight
                if self.current_weight <= 0:
                    self.current_weight = self.max_weight
            
            if self.servers[self.current_index]['weight'] >= self.current_weight:
                return self.servers[self.current_index]

# Initialize load balancer
load_balancer = WeightedRoundRobin(SERVERS)

@app.route('/login', methods=['POST'])
def login():
    """Forward login request to backend server using Weighted Round Robin"""
    try:
        # Get the next server based on Weighted Round Robin
        server = load_balancer.get_next_server()
        
        # Update statistics
        with stats_lock:
            stats['total_requests'] += 1
            stats['server_requests'][server['name']] += 1
        
        # Get request data
        data = request.get_json()
        
        # Log the request
        request_num = stats['total_requests']
        print(f"[Request #{request_num}] Forwarding to {server['name']} ({server['url']}) - Weight: {server['weight']}")
        
        # Forward request to selected server
        try:
            response = requests.post(
                server['url'],
                json=data,
                timeout=5
            )
            
            # Return the response from backend server
            return jsonify(response.json()), response.status_code
            
        except requests.exceptions.ConnectionError:
            print(f"❌ Error: Could not connect to {server['name']}")
            return jsonify({
                'error': f'فشل الاتصال بالخادم {server["name"]}',
                'server': server['name'],
                'success': False
            }), 503
            
        except requests.exceptions.Timeout:
            print(f"⏱️ Error: Timeout connecting to {server['name']}")
            return jsonify({
                'error': f'انتهت مهلة الاتصال بالخادم {server["name"]}',
                'server': server['name'],
                'success': False
            }), 504
            
    except Exception as e:
        print(f"❌ Load Balancer Error: {str(e)}")
        return jsonify({
            'error': 'حدث خطأ في موزع الأحمال',
            'success': False
        }), 500

@app.route('/stats', methods=['GET'])
def get_stats():
    """Get load balancer statistics"""
    with stats_lock:
        uptime = (datetime.now() - stats['start_time']).total_seconds()
        
        return jsonify({
            'total_requests': stats['total_requests'],
            'server_requests': stats['server_requests'],
            'uptime_seconds': uptime,
            'servers': [
                {
                    'name': server['name'],
                    'weight': server['weight'],
                    'requests': stats['server_requests'][server['name']],
                    'percentage': (stats['server_requests'][server['name']] / stats['total_requests'] * 100) 
                                  if stats['total_requests'] > 0 else 0
                }
                for server in SERVERS
            ]
        }), 200

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Load Balancer',
        'algorithm': 'Weighted Round Robin',
        'servers_count': len(SERVERS),
        'timestamp': datetime.now().isoformat()
    }), 200

@app.route('/reset-stats', methods=['POST'])
def reset_stats():
    """Reset statistics"""
    with stats_lock:
        stats['total_requests'] = 0
        stats['server_requests'] = {server['name']: 0 for server in SERVERS}
        stats['start_time'] = datetime.now()
    
    return jsonify({
        'message': 'تم إعادة تعيين الإحصائيات',
        'success': True
    }), 200

def print_banner():
    """Print startup banner"""
    print("\n" + "="*70)
    print("🔄 LOAD BALANCER - Weighted Round Robin Algorithm")
    print("="*70)
    print(f"📊 Algorithm: Weighted Round Robin")
    print(f"🖥️  Servers: {len(SERVERS)}")
    for server in SERVERS:
        print(f"   - {server['name']}: {server['url']} (Weight: {server['weight']})")
    print(f"🌐 Load Balancer URL: http://localhost:8080")
    print(f"📈 Statistics URL: http://localhost:8080/stats")
    print(f"🏥 Health Check URL: http://localhost:8080/health")
    print("="*70 + "\n")

if __name__ == '__main__':
    print_banner()
    
    app.run(
        host='0.0.0.0',
        port=8080,
        debug=True
    )
