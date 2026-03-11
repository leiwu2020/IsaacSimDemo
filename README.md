# Isaac Robot Training Simulator

A web-based interactive robot simulation platform that allows users to give instructions to a virtual robot and visualize its performance in real-time. Built with Flask backend and modern web technologies for 3D visualization.

## Features

- **Interactive Robot Control**: Give natural language instructions to the robot
- **Real-time 3D Visualization**: Watch the robot move and perform tasks in 3D space
- **Humanoid Robot Simulation**: Advanced humanoid robot with joints, limbs, and realistic movements
- **Multiple Task Types**: Move, pick, place, rotate, grasp, and release operations
- **Humanoid-Specific Tasks**: Walking, gestures, posture control, and balance training
- **Performance Metrics**: Track accuracy, efficiency, and task completion
- **Live Activity Log**: Monitor all robot actions and system events
- **Responsive Design**: Modern, mobile-friendly interface
- **Dual Robot Modes**: Switch between simple and humanoid robot models

## Available Robot Tasks

### Basic Tasks
1. **Move To**: Move robot to specified coordinates (x, y, z)
2. **Pick Object**: Pick up an object at current location
3. **Place Object**: Place object at specified location
4. **Rotate**: Rotate robot to specified orientation (roll, pitch, yaw)
5. **Follow Path**: Follow a predefined path
6. **Grasp**: Grasp an object with specified force
7. **Release**: Release currently grasped object

### Humanoid-Specific Tasks
8. **Walk**: Walk to specified location using humanoid gait
9. **Wave Hand**: Perform waving gesture (left/right hand, intensity)
10. **Point At**: Point at specified target coordinates
11. **Bow**: Perform bowing gesture with intensity control
12. **Sit Down**: Transition from standing to sitting position
13. **Stand Up**: Transition from sitting to standing position
14. **Dance**: Perform dance sequence (various styles)
15. **Balance**: Maintain balance while moving
16. **Gesture**: Perform specific gesture (type, intensity)
17. **Look At**: Turn head to look at target coordinates
18. **Pose**: Set specific pose configuration

## Installation

### Prerequisites

- Python 3.11
- Conda package manager

### Setup

1. **Create and activate the conda environment:**
   ```bash
   conda create -n isaac python=3.11 -y
   conda activate isaac
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

### Demo Scripts

Run the included demo scripts to see the simulator in action:

```bash
# Basic robot simulation demo
python demo.py

# Advanced humanoid robot demo
python humanoid_demo.py

# API testing
python test_api.py
```

## Usage

### Getting Started

1. **Start the Simulation**: Click the "Start Simulation" button to initialize the robot
2. **Select a Task**: Choose from the available robot tasks in the dropdown
3. **Set Parameters**: Enter the required parameters for the selected task
4. **Execute**: Click "Execute Task" to send the instruction to the robot
5. **Monitor**: Watch the 3D visualization and activity log to see the robot's progress

### Control Panel

- **Start/Stop Simulation**: Control the overall simulation state
- **Reset**: Return the robot to initial position and clear metrics
- **Robot Status**: Real-time status indicator (idle, ready, executing, etc.)

### 3D Visualization

The visualization shows:
- **Blue Diamond**: Current robot position
- **Red Circle**: Target position
- **Green Dashed Line**: Path from current to target
- **Gray Dotted Line**: Workspace boundaries

### Performance Metrics

- **Accuracy**: Percentage of tasks completed successfully
- **Efficiency**: Overall performance rating
- **Tasks Completed**: Total number of tasks executed

## API Endpoints

- `GET /api/status` - Get current simulation status
- `GET /api/tasks` - Get available robot tasks
- `POST /api/execute_task` - Execute a robot task
- `POST /api/start_simulation` - Start the simulation
- `POST /api/stop_simulation` - Stop the simulation
- `POST /api/reset_simulation` - Reset simulation to initial state
- `GET /api/robot_position` - Get current robot position for visualization

## Project Structure

```
IsaacSimDemo/
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML template
└── static/
    └── js/
        └── app.js        # Frontend JavaScript
```

## Technology Stack

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Visualization**: Plotly.js for 3D graphics
- **UI Framework**: Bootstrap 5
- **Icons**: Font Awesome 6

## Development

### Adding New Tasks

To add new robot tasks, modify the `ROBOT_TASKS` dictionary in `app.py`:

```python
ROBOT_TASKS['new_task'] = {
    'description': 'Description of the new task',
    'parameters': ['param1', 'param2']
}
```

Then implement the task logic in the `execute_task()` function.

### Customizing Visualization

The 3D visualization can be customized by modifying the `createVisualizationData()` method in `static/js/app.js`.

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port in `app.py` (line 150)
2. **CORS errors**: Ensure Flask-CORS is properly installed
3. **Visualization not loading**: Check browser console for JavaScript errors

### Debug Mode

The application runs in debug mode by default. To disable:
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Future Enhancements

- Integration with actual Isaac Sim physics engine
- Machine learning-based task optimization
- Multi-robot simulation support
- Advanced path planning algorithms
- Voice command interface
- Mobile app version
