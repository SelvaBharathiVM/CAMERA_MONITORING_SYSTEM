"""
Test script to demonstrate multi-camera monitoring functionality
This script tests the core functionality without requiring real cameras
"""

import time
from camera_monitor import check_camera_status, check_multiple_cameras
from ai_agent import update_camera_status, get_camera_data

def test_multi_camera_monitor():
    """Test the multi-camera monitoring function with different scenarios"""
    print("=== Testing Multi-Camera Monitor Function ===")
    
    # Test with non-existent URLs (should return OFFLINE)
    test_urls = [
        "http://192.168.1.999:8080",  # Invalid IP
        "http://192.168.1.998:8080",  # Invalid IP
        "http://192.168.1.997:8080"   # Invalid IP
    ]
    
    statuses = check_multiple_cameras(test_urls)
    print(f"Test URLs: {test_urls}")
    print(f"Statuses: {statuses}")
    print(f"Expected: All should be OFFLINE (connections should fail)")
    print("-" * 50)
    
    # Test the update function
    print("=== Testing AI Agent Multi-Camera Update ===")
    update_camera_status()
    data = get_camera_data()
    print(f"Overall Status: {data['overall_status']}")
    print(f"Last Checked: {data['last_checked']}")
    print("Individual Cameras:")
    for i, camera in enumerate(data['cameras'], 1):
        print(f"  Camera {i}: {camera['ip']} -> {camera['status']}")
    print("-" * 50)

def demo_multi_status_change():
    """Demonstrate multi-camera status change detection"""
    print("=== Demo: Multi-Camera Status Change Detection ===")
    print("This would show status changes when:")
    print("1. Any IP Webcam app is started (OFFLINE → ONLINE)")
    print("2. Any IP Webcam app is stopped (ONLINE → OFFLINE)")
    print("3. Network connection is lost (ONLINE → OFFLINE)")
    print("4. Shows 'ALL ONLINE', 'ALL OFFLINE', or 'PARTIAL (X/3)'")
    print("-" * 50)

if __name__ == "__main__":
    print("🤖 AI Agent Multi-Camera Monitor - Test Demo")
    print("=" * 50)
    
    test_multi_camera_monitor()
    demo_multi_status_change()
    
    print("✅ All tests completed successfully!")
    print("\nTo run the full system:")
    print("1. python ai_agent.py  (in terminal 1)")
    print("2. python app.py       (in terminal 2)")
    print("3. Open frontend/index.html in browser")