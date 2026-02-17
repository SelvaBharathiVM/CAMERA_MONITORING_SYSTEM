import time
import json
from datetime import datetime
from camera_monitor import check_camera_status, check_multiple_cameras, discover_cameras_on_network

# Global variable to store camera status data
# This will be shared with Flask backend
camera_data = {
    "cameras": [
        {"ip": "http://192.168.46.73:8080", "location": "B Block Corridor", "status": "UNKNOWN", "last_status": "UNKNOWN", "last_checked": ""},
        {"ip": "http://192.168.36.247:8080", "location": "A Block Steps 1st Floor Entrance", "status": "UNKNOWN", "last_status": "UNKNOWN", "last_checked": ""},
        {"ip": "http://192.0.0.4:8080", "location": "Main Gate", "status": "UNKNOWN", "last_status": "UNKNOWN", "last_checked": ""}
    ],
    "overall_status": "UNKNOWN",
    "last_checked": ""
}

def update_camera_status():
    """
    AI Agent function to continuously monitor camera status
    """
    global camera_data
    
    # Get current timestamp
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    camera_data["last_checked"] = current_time
    
    # Check status for all cameras
    for camera in camera_data["cameras"]:
        # Store previous status for change detection
        camera["last_status"] = camera["status"]
        
        # Get current camera status
        current_status = check_camera_status(camera["ip"])
        camera["status"] = current_status
        camera["last_checked"] = current_time
        
        # Detect status change
        if camera["last_status"] != camera["status"]:
            print(f"[{current_time}] Camera {camera['ip']} status changed: {camera['last_status']} → {camera['status']}")
        else:
            print(f"[{current_time}] Camera {camera['ip']}: {current_status}")
    
    # Calculate overall status
    online_count = sum(1 for cam in camera_data["cameras"] if cam["status"] == "ONLINE")
    total_count = len(camera_data["cameras"])
    
    if online_count == total_count:
        overall_status = "ALL ONLINE"
    elif online_count == 0:
        overall_status = "ALL OFFLINE"
    else:
        overall_status = f"PARTIAL ({online_count}/{total_count})"
    
    camera_data["overall_status"] = overall_status
    print(f"[{current_time}] Overall Status: {overall_status}")

def get_camera_data():
    """
    Function for Flask backend to get current camera data
    """
    global camera_data
    return camera_data

def set_camera_urls(urls):
    """
    Function to update camera URLs
    """
    global camera_data
    if len(urls) >= 3:
        for i in range(3):
            camera_data["cameras"][i]["ip"] = urls[i]
        print(f"Camera URLs updated to: {urls[:3]}")
    else:
        print(f"Need at least 3 URLs, only {len(urls)} provided")

def discover_and_update_cameras():
    """
    Discover cameras on network and update camera data
    """
    global camera_data
    print("Starting camera discovery...")
    
    discovered_cameras = discover_cameras_on_network()
    
    if discovered_cameras:
        print(f"Found {len(discovered_cameras)} cameras on network")
        
        # Update camera data with discovered cameras
        for i, camera in enumerate(discovered_cameras[:3]):  # Limit to 3 cameras
            if i < len(camera_data["cameras"]):
                camera_data["cameras"][i]["ip"] = f"http://{camera['ip']}:{camera['port']}"
                camera_data["cameras"][i]["location"] = camera["location"]
                camera_data["cameras"][i]["status"] = camera["status"]
                camera_data["cameras"][i]["last_checked"] = camera["last_checked"]
                
        print("Camera data updated with discovered cameras")
        return True
    else:
        print("No cameras found on network")
        return False

def main():
    """
    Main AI Agent monitoring loop
    """
    print("=== AI Agent Camera Monitor Started ===")
    camera_ips = [cam["ip"] for cam in camera_data["cameras"]]
    print(f"Monitoring {len(camera_data['cameras'])} cameras:")
    for i, ip in enumerate(camera_ips, 1):
        print(f"  Camera {i}: {ip}")
    print("Checking status every 5 seconds...")
    print("Press Ctrl+C to stop")
    print("-" * 40)
    
    try:
        while True:
            # Update camera status
            update_camera_status()
            
            # Wait 5 seconds before next check
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\nAI Agent stopped by user")

# Test the agent
if __name__ == "__main__":
    main()