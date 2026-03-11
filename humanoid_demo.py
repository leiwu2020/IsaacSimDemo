#!/usr/bin/env python3
"""
Humanoid Robot Training Demo - Showcases advanced humanoid capabilities
"""

import requests
import json
import time

BASE_URL = "http://localhost:5000/api"

def humanoid_demo():
    """Demonstrate humanoid robot training scenarios"""
    print("🤖 Isaac Humanoid Robot Training Simulator - Advanced Demo")
    print("=" * 60)
    
    # Start simulation
    print("\n🚀 Starting humanoid simulation...")
    requests.post(f"{BASE_URL}/start_simulation")
    time.sleep(1)
    
    # Scenario 1: Humanoid Walking
    print("\n📋 Scenario 1: Humanoid Walking Training")
    print("   Teaching robot to walk with natural humanoid gait...")
    
    walking_positions = [
        {"x": 2, "y": 2, "z": 0, "name": "Position A"},
        {"x": 4, "y": 3, "z": 0, "name": "Position B"},
        {"x": 6, "y": 5, "z": 0, "name": "Position C"},
        {"x": 3, "y": 7, "z": 0, "name": "Position D"},
        {"x": 1, "y": 1, "z": 0, "name": "Home Position"}
    ]
    
    for pos in walking_positions:
        print(f"   Walking to {pos['name']} ({pos['x']}, {pos['y']}, {pos['z']})")
        
        # Execute walk command
        task_data = {
            "task": "walk",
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
        time.sleep(3)
        
        # Check current position
        pos_response = requests.get(f"{BASE_URL}/robot_position")
        current_pos = pos_response.json()["position"]
        print(f"   Current position: ({current_pos[0]:.2f}, {current_pos[1]:.2f}, {current_pos[2]:.2f})")
    
    # Scenario 2: Gesture Training
    print("\n📋 Scenario 2: Gesture Recognition Training")
    print("   Teaching robot various human-like gestures...")
    
    gestures = [
        {"task": "wave_hand", "params": {"hand": "right", "intensity": 1.0}, "name": "Right Hand Wave"},
        {"task": "wave_hand", "params": {"hand": "left", "intensity": 0.8}, "name": "Left Hand Wave"},
        {"task": "bow", "params": {"intensity": 0.6}, "name": "Polite Bow"},
        {"task": "point_at", "params": {"x": 5, "y": 5, "z": 1}, "name": "Point at Target"},
        {"task": "look_at", "params": {"x": 3, "y": 3, "z": 2}, "name": "Look at Object"}
    ]
    
    for gesture in gestures:
        print(f"   Performing: {gesture['name']}")
        
        task_data = {
            "task": gesture["task"],
            "parameters": gesture["params"]
        }
        requests.post(f"{BASE_URL}/execute_task", 
                     json=task_data,
                     headers={'Content-Type': 'application/json'})
        time.sleep(2)
    
    # Scenario 3: Posture Control
    print("\n📋 Scenario 3: Posture Control Training")
    print("   Teaching robot different body postures...")
    
    postures = [
        {"task": "sit_down", "params": {}, "name": "Sit Down"},
        {"task": "stand_up", "params": {}, "name": "Stand Up"},
        {"task": "pose", "params": {"pose_name": "standing"}, "name": "Standing Pose"},
        {"task": "balance", "params": {"duration": 3.0}, "name": "Balance Training"}
    ]
    
    for posture in postures:
        print(f"   Executing: {posture['name']}")
        
        task_data = {
            "task": posture["task"],
            "parameters": posture["params"]
        }
        requests.post(f"{BASE_URL}/execute_task", 
                     json=task_data,
                     headers={'Content-Type': 'application/json'})
        time.sleep(2)
    
    # Scenario 4: Complex Movement Sequence
    print("\n📋 Scenario 4: Complex Movement Sequence")
    print("   Teaching robot coordinated multi-limb movements...")
    
    sequence = [
        {"task": "look_at", "params": {"x": 4, "y": 4, "z": 1}, "name": "Look at target"},
        {"task": "walk", "params": {"x": 4, "y": 4, "z": 0}, "name": "Walk to target"},
        {"task": "point_at", "params": {"x": 6, "y": 6, "z": 1}, "name": "Point to next target"},
        {"task": "wave_hand", "params": {"hand": "right", "intensity": 1.0}, "name": "Wave hello"},
        {"task": "bow", "params": {"intensity": 0.8}, "name": "Bow respectfully"},
        {"task": "walk", "params": {"x": 1, "y": 1, "z": 0}, "name": "Return home"}
    ]
    
    for step in sequence:
        print(f"   Step: {step['name']}")
        
        task_data = {
            "task": step["task"],
            "parameters": step["params"]
        }
        requests.post(f"{BASE_URL}/execute_task", 
                     json=task_data,
                     headers={'Content-Type': 'application/json'})
        time.sleep(2)
    
    # Get final performance metrics
    print("\n📊 Final Performance Metrics")
    status_response = requests.get(f"{BASE_URL}/status")
    status = status_response.json()
    metrics = status["performance_metrics"]
    
    print(f"   Tasks completed: {metrics['tasks_completed']}")
    print(f"   Accuracy: {metrics['accuracy']:.1f}%")
    print(f"   Efficiency: {metrics['efficiency']:.1f}%")
    print(f"   Simulation time: {status['simulation_time']:.1f}s")
    
    # Get humanoid model data
    print("\n🤖 Humanoid Model Status")
    model_response = requests.get(f"{BASE_URL}/humanoid_model")
    model = model_response.json()
    
    print(f"   Robot type: {model['robot_type']}")
    print(f"   Current pose: {model['current_pose']}")
    print(f"   Walking cycle: {model['walking_cycle']:.2f}")
    print(f"   Gesture state: {model['gesture_state']}")
    
    # Show joint angles
    print("\n🦴 Joint Angles (degrees)")
    for joint, angles in model['joint_angles'].items():
        angle_str = ", ".join([f"{axis}: {angle:.1f}°" for axis, angle in angles.items()])
        print(f"   {joint}: {angle_str}")
    
    # Stop simulation
    print("\n🛑 Stopping simulation...")
    requests.post(f"{BASE_URL}/stop_simulation")
    
    print("\n" + "=" * 60)
    print("🎉 Humanoid Robot Training Demo completed!")
    print("\n💡 Advanced Features Demonstrated:")
    print("   ✅ Humanoid walking with natural gait")
    print("   ✅ Gesture recognition and execution")
    print("   ✅ Posture control and balance")
    print("   ✅ Multi-limb coordination")
    print("   ✅ Real-time joint angle tracking")
    print("   ✅ 3D visualization with body parts")
    print("\n🌐 Open http://localhost:5000 in your browser")
    print("   to see the interactive humanoid simulation!")

if __name__ == "__main__":
    humanoid_demo()
