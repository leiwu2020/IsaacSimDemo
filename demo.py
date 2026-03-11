#!/usr/bin/env python3
"""
Demo script showing how to use the Isaac Robot Training Simulator programmatically
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000/api"

def demo_robot_training():
    """Demonstrate robot training scenarios"""
    print("🤖 Isaac Robot Training Simulator - Demo")
    print("=" * 50)
    
    # Start simulation
    print("\n🚀 Starting simulation...")
    requests.post(f"{BASE_URL}/start_simulation")
    time.sleep(1)
    
    # Scenario 1: Basic movement
    print("\n📋 Scenario 1: Basic Movement Training")
    print("   Teaching robot to move to different positions...")
    
    positions = [
        {"x": 2, "y": 2, "z": 0, "name": "Position A"},
        {"x": 5, "y": 3, "z": 0, "name": "Position B"},
        {"x": 3, "y": 6, "z": 0, "name": "Position C"},
        {"x": 1, "y": 1, "z": 0, "name": "Home Position"}
    ]
    
    for pos in positions:
        print(f"   Moving to {pos['name']} ({pos['x']}, {pos['y']}, {pos['z']})")
        
        # Execute move command
        task_data = {
            "task": "move_to",
            "parameters": {
                "x": pos["x"],
                "y": pos["y"],
                "z": pos["z"]
            }
        }
        response = requests.post(f"{BASE_URL}/execute_task", 
                               json=task_data,
                               headers={'Content-Type': 'application/json'})
        
        # Wait for movement to complete
        time.sleep(2)
        
        # Check current position
        pos_response = requests.get(f"{BASE_URL}/robot_position")
        current_pos = pos_response.json()["position"]
        print(f"   Current position: ({current_pos[0]:.2f}, {current_pos[1]:.2f}, {current_pos[2]:.2f})")
    
    # Scenario 2: Object manipulation
    print("\n📋 Scenario 2: Object Manipulation Training")
    print("   Teaching robot to pick and place objects...")
    
    # Pick an object
    print("   Picking object...")
    task_data = {
        "task": "pick_object",
        "parameters": {"object_id": "demo_object_1"}
    }
    requests.post(f"{BASE_URL}/execute_task", 
                 json=task_data,
                 headers={'Content-Type': 'application/json'})
    time.sleep(1)
    
    # Move to placement location
    print("   Moving to placement location...")
    task_data = {
        "task": "move_to",
        "parameters": {"x": 4, "y": 4, "z": 0}
    }
    requests.post(f"{BASE_URL}/execute_task", 
                 json=task_data,
                 headers={'Content-Type': 'application/json'})
    time.sleep(2)
    
    # Place the object
    print("   Placing object...")
    task_data = {
        "task": "place_object",
        "parameters": {
            "x": 4, "y": 4, "z": 0,
            "object_id": "demo_object_1"
        }
    }
    requests.post(f"{BASE_URL}/execute_task", 
                 json=task_data,
                 headers={'Content-Type': 'application/json'})
    time.sleep(1)
    
    # Scenario 3: Orientation training
    print("\n📋 Scenario 3: Orientation Training")
    print("   Teaching robot to rotate to different orientations...")
    
    orientations = [
        {"roll": 0, "pitch": 0, "yaw": 45, "name": "45° rotation"},
        {"roll": 0, "pitch": 0, "yaw": 90, "name": "90° rotation"},
        {"roll": 0, "pitch": 0, "yaw": 180, "name": "180° rotation"},
        {"roll": 0, "pitch": 0, "yaw": 0, "name": "Reset orientation"}
    ]
    
    for orient in orientations:
        print(f"   Rotating to {orient['name']}")
        
        task_data = {
            "task": "rotate",
            "parameters": {
                "roll": orient["roll"],
                "pitch": orient["pitch"],
                "yaw": orient["yaw"]
            }
        }
        requests.post(f"{BASE_URL}/execute_task", 
                     json=task_data,
                     headers={'Content-Type': 'application/json'})
        time.sleep(1)
    
    # Get final performance metrics
    print("\n📊 Final Performance Metrics")
    status_response = requests.get(f"{BASE_URL}/status")
    status = status_response.json()
    metrics = status["performance_metrics"]
    
    print(f"   Tasks completed: {metrics['tasks_completed']}")
    print(f"   Accuracy: {metrics['accuracy']:.1f}%")
    print(f"   Efficiency: {metrics['efficiency']:.1f}%")
    print(f"   Simulation time: {status['simulation_time']:.1f}s")
    
    # Stop simulation
    print("\n🛑 Stopping simulation...")
    requests.post(f"{BASE_URL}/stop_simulation")
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed successfully!")
    print("\n💡 Tips:")
    print("   - Open http://localhost:5000 in your browser for the web interface")
    print("   - Use the web interface to interact with the robot in real-time")
    print("   - Try different task combinations and parameters")
    print("   - Monitor the 3D visualization and activity log")

if __name__ == "__main__":
    demo_robot_training()
