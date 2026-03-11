from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import numpy as np
import json
import time
import threading
import random
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Global simulation state
simulation_state = {
    'is_running': False,
    'robot_position': [0, 0, 0],
    'robot_orientation': [0, 0, 0],
    'target_position': [5, 5, 0],
    'current_task': None,
    'simulation_time': 0,
    'performance_metrics': {
        'tasks_completed': 0,
        'accuracy': 0.0,
        'efficiency': 0.0
    },
    'robot_status': 'idle',
    'robot_type': 'humanoid',  # 'humanoid' or 'simple'
    'joint_angles': {
        'head': {'yaw': 0, 'pitch': 0},
        'left_shoulder': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'right_shoulder': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'left_elbow': {'pitch': 0},
        'right_elbow': {'pitch': 0},
        'left_wrist': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'right_wrist': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'torso': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'left_hip': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'right_hip': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'left_knee': {'pitch': 0},
        'right_knee': {'pitch': 0},
        'left_ankle': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'right_ankle': {'roll': 0, 'pitch': 0, 'yaw': 0}
    },
    'current_pose': 'standing',
    'walking_cycle': 0.0,
    'gesture_state': 'neutral'
}

# Available robot tasks
ROBOT_TASKS = {
    'move_to': {
        'description': 'Move robot to specified coordinates',
        'parameters': ['x', 'y', 'z']
    },
    'pick_object': {
        'description': 'Pick up an object at current location',
        'parameters': ['object_id']
    },
    'place_object': {
        'description': 'Place object at specified location',
        'parameters': ['x', 'y', 'z', 'object_id']
    },
    'rotate': {
        'description': 'Rotate robot to specified orientation',
        'parameters': ['roll', 'pitch', 'yaw']
    },
    'follow_path': {
        'description': 'Follow a predefined path',
        'parameters': ['path_id']
    },
    'grasp': {
        'description': 'Grasp an object with specified force',
        'parameters': ['force']
    },
    'release': {
        'description': 'Release currently grasped object',
        'parameters': []
    },
    # Humanoid-specific tasks
    'walk': {
        'description': 'Walk to specified location using humanoid gait',
        'parameters': ['x', 'y', 'z']
    },
    'wave_hand': {
        'description': 'Wave hand gesture',
        'parameters': ['hand', 'intensity']
    },
    'point_at': {
        'description': 'Point at specified target',
        'parameters': ['x', 'y', 'z']
    },
    'bow': {
        'description': 'Perform bowing gesture',
        'parameters': ['intensity']
    },
    'sit_down': {
        'description': 'Sit down from standing position',
        'parameters': []
    },
    'stand_up': {
        'description': 'Stand up from sitting position',
        'parameters': []
    },
    'dance': {
        'description': 'Perform dance sequence',
        'parameters': ['style']
    },
    'balance': {
        'description': 'Maintain balance while moving',
        'parameters': ['duration']
    },
    'gesture': {
        'description': 'Perform specific gesture',
        'parameters': ['gesture_type', 'intensity']
    },
    'look_at': {
        'description': 'Turn head to look at target',
        'parameters': ['x', 'y', 'z']
    },
    'pose': {
        'description': 'Set specific pose configuration',
        'parameters': ['pose_name']
    }
}

def simulate_robot_movement(target_pos, current_pos, duration=2.0):
    """Simulate smooth robot movement from current to target position"""
    steps = int(duration * 10)  # 10 steps per second
    positions = []
    
    for i in range(steps + 1):
        t = i / steps
        # Linear interpolation with slight curve
        pos = [
            current_pos[0] + (target_pos[0] - current_pos[0]) * t,
            current_pos[1] + (target_pos[1] - current_pos[1]) * t,
            current_pos[2] + (target_pos[2] - current_pos[2]) * t
        ]
        positions.append(pos)
        time.sleep(0.1)
    
    return positions

def calculate_walking_pose(cycle_progress, speed=1.0):
    """Calculate joint angles for walking animation"""
    import math
    
    # Walking cycle parameters
    step_height = 0.1
    step_length = 0.3
    hip_sway = 0.05
    
    # Calculate phase for each leg (opposite phases)
    left_phase = cycle_progress * 2 * math.pi
    right_phase = left_phase + math.pi
    
    # Hip movement (swaying)
    hip_roll = math.sin(cycle_progress * 2 * math.pi) * hip_sway
    
    # Leg movement
    left_hip_pitch = math.sin(left_phase) * 0.3
    right_hip_pitch = math.sin(right_phase) * 0.3
    
    left_knee_pitch = max(0, math.sin(left_phase) * 0.6)
    right_knee_pitch = max(0, math.sin(right_phase) * 0.6)
    
    # Arm swinging (opposite to legs)
    left_shoulder_pitch = math.sin(left_phase) * 0.4
    right_shoulder_pitch = math.sin(right_phase) * 0.4
    
    return {
        'left_hip': {'roll': hip_roll, 'pitch': left_hip_pitch, 'yaw': 0},
        'right_hip': {'roll': -hip_roll, 'pitch': right_hip_pitch, 'yaw': 0},
        'left_knee': {'pitch': left_knee_pitch},
        'right_knee': {'pitch': right_knee_pitch},
        'left_shoulder': {'roll': 0, 'pitch': left_shoulder_pitch, 'yaw': 0},
        'right_shoulder': {'roll': 0, 'pitch': right_shoulder_pitch, 'yaw': 0}
    }

def calculate_wave_gesture(intensity=1.0, hand='right'):
    """Calculate joint angles for waving gesture"""
    import math
    
    base_angle = 0.5 * intensity
    wave_angle = math.sin(simulation_state['simulation_time'] * 3) * 0.3 * intensity
    
    if hand == 'right':
        return {
            'right_shoulder': {'roll': 0, 'pitch': base_angle, 'yaw': 0.5},
            'right_elbow': {'pitch': base_angle + wave_angle},
            'right_wrist': {'roll': 0, 'pitch': 0, 'yaw': wave_angle * 0.5}
        }
    else:
        return {
            'left_shoulder': {'roll': 0, 'pitch': base_angle, 'yaw': -0.5},
            'left_elbow': {'pitch': base_angle + wave_angle},
            'left_wrist': {'roll': 0, 'pitch': 0, 'yaw': wave_angle * 0.5}
        }

def calculate_bow_pose(intensity=1.0):
    """Calculate joint angles for bowing gesture"""
    bow_angle = 0.8 * intensity
    
    return {
        'torso': {'roll': 0, 'pitch': bow_angle, 'yaw': 0},
        'head': {'yaw': 0, 'pitch': -bow_angle * 0.3},
        'left_shoulder': {'roll': 0, 'pitch': bow_angle * 0.2, 'yaw': 0},
        'right_shoulder': {'roll': 0, 'pitch': bow_angle * 0.2, 'yaw': 0}
    }

def calculate_sitting_pose():
    """Calculate joint angles for sitting position"""
    return {
        'left_hip': {'roll': 0, 'pitch': 1.2, 'yaw': 0},
        'right_hip': {'roll': 0, 'pitch': 1.2, 'yaw': 0},
        'left_knee': {'pitch': 1.5},
        'right_knee': {'pitch': 1.5},
        'torso': {'roll': 0, 'pitch': 0.1, 'yaw': 0}
    }

def calculate_standing_pose():
    """Calculate joint angles for standing position"""
    return {
        'left_hip': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'right_hip': {'roll': 0, 'pitch': 0, 'yaw': 0},
        'left_knee': {'pitch': 0},
        'right_knee': {'pitch': 0},
        'torso': {'roll': 0, 'pitch': 0, 'yaw': 0}
    }

def calculate_look_at_pose(target_x, target_y, target_z):
    """Calculate head orientation to look at target"""
    import math
    
    # Calculate direction vector
    dx = target_x - simulation_state['robot_position'][0]
    dy = target_y - simulation_state['robot_position'][1]
    dz = target_z - simulation_state['robot_position'][2]
    
    # Calculate yaw (horizontal rotation)
    yaw = math.atan2(dy, dx)
    
    # Calculate pitch (vertical rotation)
    distance = math.sqrt(dx*dx + dy*dy)
    pitch = math.atan2(-dz, distance)
    
    return {
        'head': {'yaw': yaw, 'pitch': pitch}
    }

def update_simulation():
    """Background thread to update simulation state"""
    global simulation_state
    
    while True:
        if simulation_state['is_running']:
            simulation_state['simulation_time'] += 0.1
            
            # Update walking cycle for humanoid
            if simulation_state['robot_type'] == 'humanoid':
                simulation_state['walking_cycle'] = (simulation_state['walking_cycle'] + 0.1) % 1.0
                
                # Update joint angles based on current task and pose
                if simulation_state['current_task'] == 'walk':
                    walking_pose = calculate_walking_pose(simulation_state['walking_cycle'])
                    for joint, angles in walking_pose.items():
                        simulation_state['joint_angles'][joint].update(angles)
                
                elif simulation_state['current_task'] == 'wave_hand':
                    hand = simulation_state.get('wave_hand', 'right')
                    intensity = simulation_state.get('wave_intensity', 1.0)
                    wave_pose = calculate_wave_gesture(intensity, hand)
                    for joint, angles in wave_pose.items():
                        simulation_state['joint_angles'][joint].update(angles)
                
                elif simulation_state['current_task'] == 'bow':
                    intensity = simulation_state.get('bow_intensity', 1.0)
                    bow_pose = calculate_bow_pose(intensity)
                    for joint, angles in bow_pose.items():
                        simulation_state['joint_angles'][joint].update(angles)
                
                elif simulation_state['current_task'] == 'sit_down':
                    sit_pose = calculate_sitting_pose()
                    for joint, angles in sit_pose.items():
                        simulation_state['joint_angles'][joint].update(angles)
                    simulation_state['current_pose'] = 'sitting'
                
                elif simulation_state['current_task'] == 'stand_up':
                    stand_pose = calculate_standing_pose()
                    for joint, angles in stand_pose.items():
                        simulation_state['joint_angles'][joint].update(angles)
                    simulation_state['current_pose'] = 'standing'
                
                elif simulation_state['current_task'] == 'look_at':
                    target = simulation_state.get('look_target', [0, 0, 0])
                    look_pose = calculate_look_at_pose(target[0], target[1], target[2])
                    for joint, angles in look_pose.items():
                        simulation_state['joint_angles'][joint].update(angles)
            
            # Simulate robot movement towards target
            if simulation_state['current_task'] and simulation_state['current_task'] in ['move_to', 'walk']:
                current_pos = simulation_state['robot_position']
                target_pos = simulation_state['target_position']
                
                # Move towards target with faster movement
                move_speed = 0.2  # Increased speed
                if abs(current_pos[0] - target_pos[0]) > 0.05:
                    simulation_state['robot_position'][0] += (target_pos[0] - current_pos[0]) * move_speed
                if abs(current_pos[1] - target_pos[1]) > 0.05:
                    simulation_state['robot_position'][1] += (target_pos[1] - current_pos[1]) * move_speed
                if abs(current_pos[2] - target_pos[2]) > 0.05:
                    simulation_state['robot_position'][2] += (target_pos[2] - current_pos[2]) * move_speed
                
                # Check if task is complete
                if (abs(current_pos[0] - target_pos[0]) < 0.05 and 
                    abs(current_pos[1] - target_pos[1]) < 0.05 and 
                    abs(current_pos[2] - target_pos[2]) < 0.05):
                    simulation_state['current_task'] = None
                    simulation_state['robot_status'] = 'idle'
                    simulation_state['performance_metrics']['tasks_completed'] += 1
                    simulation_state['performance_metrics']['accuracy'] = min(100, 
                        simulation_state['performance_metrics']['accuracy'] + random.uniform(5, 15))
        
        time.sleep(0.1)

# Start simulation thread
simulation_thread = threading.Thread(target=update_simulation, daemon=True)
simulation_thread.start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status', methods=['GET'])
def get_status():
    """Get current simulation status"""
    return jsonify(simulation_state)

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get available robot tasks"""
    return jsonify(ROBOT_TASKS)

@app.route('/api/execute_task', methods=['POST'])
def execute_task():
    """Execute a robot task"""
    global simulation_state
    
    data = request.get_json()
    task_name = data.get('task')
    parameters = data.get('parameters', {})
    
    if task_name not in ROBOT_TASKS:
        return jsonify({'error': 'Invalid task'}), 400
    
    # Update robot status
    simulation_state['robot_status'] = 'executing'
    simulation_state['current_task'] = task_name
    
    # Process different tasks
    if task_name == 'move_to':
        x = parameters.get('x', 0)
        y = parameters.get('y', 0)
        z = parameters.get('z', 0)
        simulation_state['target_position'] = [x, y, z]
        
    elif task_name == 'walk':
        x = parameters.get('x', 0)
        y = parameters.get('y', 0)
        z = parameters.get('z', 0)
        simulation_state['target_position'] = [x, y, z]
        simulation_state['robot_status'] = 'walking'
        
    elif task_name == 'wave_hand':
        hand = parameters.get('hand', 'right')
        intensity = parameters.get('intensity', 1.0)
        simulation_state['wave_hand'] = hand
        simulation_state['wave_intensity'] = intensity
        simulation_state['robot_status'] = 'gesturing'
        
    elif task_name == 'point_at':
        x = parameters.get('x', 0)
        y = parameters.get('y', 0)
        z = parameters.get('z', 0)
        simulation_state['look_target'] = [x, y, z]
        simulation_state['robot_status'] = 'pointing'
        
    elif task_name == 'bow':
        intensity = parameters.get('intensity', 1.0)
        simulation_state['bow_intensity'] = intensity
        simulation_state['robot_status'] = 'bowing'
        
    elif task_name == 'sit_down':
        simulation_state['robot_status'] = 'sitting'
        
    elif task_name == 'stand_up':
        simulation_state['robot_status'] = 'standing'
        
    elif task_name == 'dance':
        style = parameters.get('style', 'basic')
        simulation_state['dance_style'] = style
        simulation_state['robot_status'] = 'dancing'
        
    elif task_name == 'balance':
        duration = parameters.get('duration', 5.0)
        simulation_state['balance_duration'] = duration
        simulation_state['robot_status'] = 'balancing'
        
    elif task_name == 'gesture':
        gesture_type = parameters.get('gesture_type', 'wave')
        intensity = parameters.get('intensity', 1.0)
        simulation_state['gesture_type'] = gesture_type
        simulation_state['gesture_intensity'] = intensity
        simulation_state['robot_status'] = 'gesturing'
        
    elif task_name == 'look_at':
        x = parameters.get('x', 0)
        y = parameters.get('y', 0)
        z = parameters.get('z', 0)
        simulation_state['look_target'] = [x, y, z]
        simulation_state['robot_status'] = 'looking'
        
    elif task_name == 'pose':
        pose_name = parameters.get('pose_name', 'standing')
        simulation_state['current_pose'] = pose_name
        simulation_state['robot_status'] = 'posing'
        
    elif task_name == 'pick_object':
        object_id = parameters.get('object_id', 'default')
        simulation_state['robot_status'] = 'grasping'
        
    elif task_name == 'place_object':
        x = parameters.get('x', 0)
        y = parameters.get('y', 0)
        z = parameters.get('z', 0)
        object_id = parameters.get('object_id', 'default')
        simulation_state['target_position'] = [x, y, z]
        simulation_state['robot_status'] = 'placing'
        
    elif task_name == 'rotate':
        roll = parameters.get('roll', 0)
        pitch = parameters.get('pitch', 0)
        yaw = parameters.get('yaw', 0)
        simulation_state['robot_orientation'] = [roll, pitch, yaw]
        
    elif task_name == 'grasp':
        force = parameters.get('force', 10)
        simulation_state['robot_status'] = 'grasping'
        
    elif task_name == 'release':
        simulation_state['robot_status'] = 'releasing'
    
    return jsonify({'message': f'Task {task_name} started', 'status': 'success'})

@app.route('/api/start_simulation', methods=['POST'])
def start_simulation():
    """Start the simulation"""
    global simulation_state
    simulation_state['is_running'] = True
    simulation_state['robot_status'] = 'ready'
    return jsonify({'message': 'Simulation started', 'status': 'success'})

@app.route('/api/stop_simulation', methods=['POST'])
def stop_simulation():
    """Stop the simulation"""
    global simulation_state
    simulation_state['is_running'] = False
    simulation_state['robot_status'] = 'idle'
    simulation_state['current_task'] = None
    return jsonify({'message': 'Simulation stopped', 'status': 'success'})

@app.route('/api/reset_simulation', methods=['POST'])
def reset_simulation():
    """Reset simulation to initial state"""
    global simulation_state
    simulation_state.update({
        'is_running': False,
        'robot_position': [0, 0, 0],
        'robot_orientation': [0, 0, 0],
        'target_position': [5, 5, 0],
        'current_task': None,
        'simulation_time': 0,
        'performance_metrics': {
            'tasks_completed': 0,
            'accuracy': 0.0,
            'efficiency': 0.0
        },
        'robot_status': 'idle'
    })
    return jsonify({'message': 'Simulation reset', 'status': 'success'})

@app.route('/api/robot_position', methods=['GET'])
def get_robot_position():
    """Get current robot position for visualization"""
    return jsonify({
        'position': simulation_state['robot_position'],
        'orientation': simulation_state['robot_orientation'],
        'target': simulation_state['target_position']
    })

@app.route('/api/humanoid_model', methods=['GET'])
def get_humanoid_model():
    """Get humanoid robot model data for 3D visualization"""
    return jsonify({
        'robot_type': simulation_state['robot_type'],
        'position': simulation_state['robot_position'],
        'orientation': simulation_state['robot_orientation'],
        'joint_angles': simulation_state['joint_angles'],
        'current_pose': simulation_state['current_pose'],
        'walking_cycle': simulation_state['walking_cycle'],
        'gesture_state': simulation_state['gesture_state']
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
