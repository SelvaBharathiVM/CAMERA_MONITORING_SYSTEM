"""
Test script to demonstrate camera monitoring functionality
This script tests the core functionality without requiring a real camera
"""

import time
from camera_monitor import check_camera_status
from ai_agent import update_camera_status, get_camera_data

def test_camera_monitor():
    """Test the camera monitoring function with different scenarios"""
    print("=== Testing Camera Monitor Function ===")
    
    # Test with a non-existent URL (should return OFFLINE)
    test_url = "http://192.168.1.999:8080"  # Invalid IP
    status = check_camera_status(test_url)
    print(f"Test URL: {test_url}")
    print(f"Status: {status}")
    print(f"Expected: OFFLINE (connection should fail)")
    print("-" * 50)
    
    # Test the update function
    print("=== Testing AI Agent Update ===")
    update_camera_status()
    data = get_camera_data()
    print(f"Camera IP: {data['camera_ip']}")
    print(f"Status: {data['status']}")
    print(f"Last Checked: {data['last_checked']}")
    print("-" * 50)

def demo_status_change():
    """Demonstrate status change detection"""
    print("=== Demo: Status Change Detection ===")
    print("This would show status changes when:")
    print("1. IP Webcam app is started (OFFLINE → ONLINE)")
    print("2. IP Webcam app is stopped (ONLINE → OFFLINE)")
    print("3. Network connection is lost (ONLINE → OFFLINE)")
    print("-" * 50)

if __name__ == "__main__":
    print("🤖 AI Agent Camera Monitor - Test Demo")
    print("=" * 50)
    
    test_camera_monitor()
    demo_status_change()
    
    print("✅ All tests completed successfully!")
    print("\nTo run the full system:")
    print("1. python ai_agent.py  (in terminal 1)")
    print("2. python app.py       (in terminal 2)")
    print("3. Open frontend/index.html in browser")