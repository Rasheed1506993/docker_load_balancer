#!/bin/bash
# Quick Start Script for Load Balancer Project (Linux/Mac)

echo "========================================"
echo "Load Balancer Project - Quick Start"
echo "========================================"
echo ""

show_menu() {
    echo "Please select an option:"
    echo ""
    echo "1. Install Python dependencies"
    echo "2. Start Docker servers (3 containers)"
    echo "3. Start Load Balancer"
    echo "4. Run client test (100 requests)"
    echo "5. Stop all Docker containers"
    echo "6. View Docker logs"
    echo "7. Check server health"
    echo "8. Open login page in browser"
    echo "9. Exit"
    echo ""
}

while true; do
    show_menu
    read -p "Enter your choice (1-9): " choice
    
    case $choice in
        1)
            echo ""
            echo "Installing Python dependencies..."
            pip install -r server/requirements.txt
            pip install -r requirements.txt
            echo ""
            echo "Dependencies installed successfully!"
            echo ""
            read -p "Press Enter to continue..."
            ;;
        2)
            echo ""
            echo "Starting Docker containers..."
            docker-compose up -d --build
            echo ""
            echo "Waiting for containers to be ready..."
            sleep 10
            echo ""
            echo "Docker containers started!"
            echo "- Server-1: http://localhost:5001"
            echo "- Server-2: http://localhost:5002"
            echo "- Server-3: http://localhost:5003"
            echo ""
            read -p "Press Enter to continue..."
            ;;
        3)
            echo ""
            echo "Starting Load Balancer on port 8080..."
            echo "Press Ctrl+C to stop"
            echo ""
            python load_balancer.py
            ;;
        4)
            echo ""
            echo "Running client test (100 requests)..."
            echo ""
            python client.py
            echo ""
            read -p "Press Enter to continue..."
            ;;
        5)
            echo ""
            echo "Stopping Docker containers..."
            docker-compose down
            echo ""
            echo "Containers stopped successfully!"
            echo ""
            read -p "Press Enter to continue..."
            ;;
        6)
            echo ""
            echo "Docker container logs:"
            echo ""
            docker-compose logs --tail=50
            echo ""
            read -p "Press Enter to continue..."
            ;;
        7)
            echo ""
            echo "Checking server health..."
            echo ""
            echo "Load Balancer:"
            curl -s http://localhost:8080/health | python -m json.tool
            echo ""
            echo "Server-1:"
            curl -s http://localhost:5001/health | python -m json.tool
            echo ""
            echo "Server-2:"
            curl -s http://localhost:5002/health | python -m json.tool
            echo ""
            echo "Server-3:"
            curl -s http://localhost:5003/health | python -m json.tool
            echo ""
            read -p "Press Enter to continue..."
            ;;
        8)
            echo ""
            echo "Opening login page in browser..."
            if [[ "$OSTYPE" == "darwin"* ]]; then
                open http://localhost:8080
            else
                xdg-open http://localhost:8080
            fi
            echo ""
            read -p "Press Enter to continue..."
            ;;
        9)
            echo ""
            echo "Thank you for using Load Balancer Project!"
            echo ""
            exit 0
            ;;
        *)
            echo "Invalid choice. Please try again."
            echo ""
            ;;
    esac
done
