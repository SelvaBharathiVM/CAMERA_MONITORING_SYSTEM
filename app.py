from flask import Flask, jsonify
from flask_cors import CORS
import threading
import time
from ai_agent import update_camera_status, get_camera_data, discover_and_update_cameras

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/camera-status', methods=['GET'])
def get_camera_status():
    """
    API endpoint to get current camera status
    """
    data = get_camera_data()
    return jsonify(data)

def run_ai_agent():
    """
    Function to run the AI agent in a separate thread
    """
    print("=== Flask Backend Server Starting ===")
    print("Server running at: http://127.0.0.1:5000")
    print("API endpoint: http://127.0.0.1:5000/camera-status")
    print("Monitoring 3 cameras simultaneously")
    print("Press Ctrl+C to stop")
    print("----------------------------------------")
    print("Starting AI Agent background monitoring...")
    while True:
        update_camera_status()
        time.sleep(5)  # Check every 5 seconds

if __name__ == '__main__':
    # Start AI agent in a separate thread
    agent_thread = threading.Thread(target=run_ai_agent, daemon=True)
    agent_thread.start()
    
    # Run Flask app
    app.run(debug=False, host='127.0.0.1', port=5000)
