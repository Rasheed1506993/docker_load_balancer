import requests
import time
from datetime import datetime
from collections import Counter
import json

# Configuration
LOAD_BALANCER_URL = 'http://localhost:8080/login'
STATS_URL = 'http://localhost:8080/stats'
NUM_REQUESTS = 100

# Test credentials
TEST_CREDENTIALS = {
    'username': 'testuser',
    'password': 'testpass123'
}

def print_header():
    """Print header"""
    print("\n" + "="*70)
    print("📤 LOAD BALANCER CLIENT - Sending 100 Requests")
    print("="*70)
    print(f"🎯 Target: {LOAD_BALANCER_URL}")
    print(f"📊 Number of requests: {NUM_REQUESTS}")
    print(f"👤 Username: {TEST_CREDENTIALS['username']}")
    print("="*70 + "\n")

def send_request(request_num):
    """Send a single login request"""
    try:
        response = requests.post(
            LOAD_BALANCER_URL,
            json=TEST_CREDENTIALS,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            server = data.get('server', 'Unknown')
            port = data.get('port', 'Unknown')
            return {
                'success': True,
                'server': server,
                'port': port,
                'request_num': request_num
            }
        else:
            return {
                'success': False,
                'error': response.text,
                'request_num': request_num
            }
    except Exception as e:
        return {
            'success': False,
            'error': str(e),
            'request_num': request_num
        }

def get_statistics():
    """Get statistics from load balancer"""
    try:
        response = requests.get(STATS_URL, timeout=5)
        if response.status_code == 200:
            return response.json()
        return None
    except:
        return None

def print_progress_bar(current, total, server_name='', width=50):
    """Print progress bar"""
    percentage = current / total
    filled = int(width * percentage)
    bar = '█' * filled + '░' * (width - filled)
    print(f"\r[{bar}] {current}/{total} ({percentage*100:.1f}%) - {server_name}", end='', flush=True)

def main():
    """Main function to send requests"""
    print_header()
    
    results = []
    start_time = time.time()
    
    print("🚀 Starting to send requests...\n")
    
    # Send requests
    for i in range(1, NUM_REQUESTS + 1):
        result = send_request(i)
        results.append(result)
        
        if result['success']:
            server_name = f"{result['server']}:{result['port']}"
            print_progress_bar(i, NUM_REQUESTS, server_name)
        else:
            print(f"\n❌ Request #{i} failed: {result.get('error', 'Unknown error')}")
        
        # Small delay to avoid overwhelming the server
        time.sleep(0.05)
    
    print("\n\n✅ All requests completed!\n")
    
    end_time = time.time()
    duration = end_time - start_time
    
    # Analyze results
    successful_requests = [r for r in results if r['success']]
    failed_requests = [r for r in results if not r['success']]
    
    server_distribution = Counter([r['server'] for r in successful_requests])
    
    # Print results
    print("="*70)
    print("📊 RESULTS SUMMARY")
    print("="*70)
    print(f"⏱️  Total time: {duration:.2f} seconds")
    print(f"📈 Requests per second: {NUM_REQUESTS/duration:.2f}")
    print(f"✅ Successful requests: {len(successful_requests)}")
    print(f"❌ Failed requests: {len(failed_requests)}")
    print(f"📊 Success rate: {len(successful_requests)/NUM_REQUESTS*100:.1f}%")
    print("="*70 + "\n")
    
    # Print server distribution
    print("="*70)
    print("🖥️  SERVER DISTRIBUTION")
    print("="*70)
    
    total_successful = len(successful_requests)
    for server, count in sorted(server_distribution.items()):
        percentage = (count / total_successful * 100) if total_successful > 0 else 0
        bar_length = int(percentage / 2)  # Scale to 50 chars max
        bar = '█' * bar_length
        print(f"{server:15} | {bar:50} | {count:3} requests ({percentage:5.1f}%)")
    
    print("="*70 + "\n")
    
    # Get and display load balancer statistics
    print("📈 Fetching load balancer statistics...\n")
    stats = get_statistics()
    
    if stats:
        print("="*70)
        print("📊 LOAD BALANCER STATISTICS")
        print("="*70)
        print(f"Total requests processed: {stats['total_requests']}")
        print(f"Uptime: {stats['uptime_seconds']:.2f} seconds")
        print("\nServer breakdown:")
        for server_stat in stats['servers']:
            print(f"  {server_stat['name']:15} | Weight: {server_stat['weight']} | "
                  f"Requests: {server_stat['requests']:3} ({server_stat['percentage']:.1f}%)")
        print("="*70 + "\n")
    
    # Verify Weighted Round Robin distribution
    print("="*70)
    print("🔍 WEIGHTED ROUND ROBIN VERIFICATION")
    print("="*70)
    print("Expected distribution based on weights:")
    print("  Server-1 (Weight 3): 50.0% (3/6)")
    print("  Server-2 (Weight 2): 33.3% (2/6)")
    print("  Server-3 (Weight 1): 16.7% (1/6)")
    print("\nActual distribution:")
    for server, count in sorted(server_distribution.items()):
        percentage = (count / total_successful * 100) if total_successful > 0 else 0
        print(f"  {server:15}: {percentage:5.1f}%")
    print("="*70 + "\n")
    
    # Save results to file
    results_file = 'client_results.json'
    with open(results_file, 'w', encoding='utf-8') as f:
        json.dump({
            'timestamp': datetime.now().isoformat(),
            'total_requests': NUM_REQUESTS,
            'successful_requests': len(successful_requests),
            'failed_requests': len(failed_requests),
            'duration_seconds': duration,
            'requests_per_second': NUM_REQUESTS/duration,
            'server_distribution': dict(server_distribution),
            'load_balancer_stats': stats
        }, f, ensure_ascii=False, indent=2)
    
    print(f"💾 Results saved to: {results_file}\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n\n❌ Error: {str(e)}")
