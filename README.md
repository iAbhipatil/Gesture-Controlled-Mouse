# Gesture Controlled Mouse

Gesture Controlled Mouse is a computer vision–based application that enables users to control mouse movement and presentation slides using hand gestures captured through a webcam.

The project demonstrates practical use of **Computer Vision**, **Human–Computer Interaction**, and **Automation** using Python. It is designed to provide a touchless and intuitive way to interact with a computer, especially useful for presentations and accessibility-focused applications.


## Key Features

- Real-time mouse movement using index finger tracking
- Slide navigation using hand gestures
  - Open palm → Next slide / page
  - Fist → Previous slide / page
- Real-time hand landmark detection and visualization
- On-screen gesture status display
- Emergency mouse failsafe for safe execution


## Technologies Used

- **Python 3.10**
- **OpenCV** – video capture and frame processing
- **MediaPipe** – real-time hand landmark detection
- **PyAutoGUI** – mouse and keyboard automation
- **NumPy** – numerical operations


## Project Structure

gesture-controlled-mouse/
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── assets/



## How It Works

- The webcam captures live video input.
- MediaPipe detects 21 hand landmarks in real time.
- Finger positions are analyzed to identify gestures.
- Recognized gestures are mapped to mouse or keyboard actions using PyAutoGUI.
- Visual feedback is displayed on the screen to indicate detected gestures.


## How to Run the Project

# Step 1: Clone the repository

git clone https://github.com/iAbhipatil/gesture-controlled-mouse.git
cd gesture-controlled-mouse

# Step 2: Install dependencies
pip install -r requirements.txt

# Step 3: Run the application
python main.py




# Gesture Controls
![alt text](assets/image.png)

# Usage Guidelines

Ensure the target application (PDF, PowerPoint, browser) has focus.
Use the application in a well-lit environment for better accuracy.
The built-in PyAutoGUI failsafe allows the program to be stopped instantly by moving the mouse to the top-left corner of the screen.

# Applications

Presentation control
Touchless computer interaction
Accessibility-focused input systems
Computer vision learning projects
Human–computer interaction demonstrations

# Future Enhancements

Click, drag, and scroll gestures
Gesture-based mode switching (mouse / presentation)
Visual gesture icons
Improved gesture smoothing and accuracy
Multi-hand support

# Author

Abhishek Vijay Patil
