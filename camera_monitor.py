import requests
from requests.exceptions import RequestException, Timeout, ConnectionError
import time

def check_camera_status(camera_url):
    """
    Check camera status by sending HTTP GET request
    Returns "ONLINE" if status code 200, "OFFLINE" otherwise
    """
    try:
        # Send HTTP GET request with 3 second timeout
        response = requests.get(camera_url, timeout=3)
        
        # If status code is 200, camera is online
        if response.status_code == 200:
            return "ONLINE"
        else:
            return "OFFLINE"
            
    except (RequestException, Timeout, ConnectionError):
        # Any connection error means camera is offline
        return "OFFLINE"
    except Exception:
        # Any other exception means camera is offline
        return "OFFLINE"

def check_multiple_cameras(camera_urls):
    """
    Check status for multiple cameras
    Returns dictionary with camera URL as key and status as value
    """
    statuses = {}
    for url in camera_urls:
        statuses[url] = check_camera_status(url)
    return statuses

def discover_cameras_on_network():
    """
    Dummy function for network discovery - returns empty list
    This is a placeholder for the original functionality
    """
    print("Network discovery not implemented in this version")
    return []

# Test function (can be removed in production)
if __name__ == "__main__":
    # Example usage
    test_url = "http://192.168.46.73:8080"
    status = check_camera_status(test_url)
    print(f"Camera status: {status}")
    
    # Test multiple cameras
    test_urls = ["http://192.168.1.100:8080", "http://192.168.1.101:8080", "http://192.168.1.102:8080"]
    statuses = check_multiple_cameras(test_urls)
    print(f"Multiple camera statuses: {statuses}")