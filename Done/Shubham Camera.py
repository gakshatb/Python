import cv2
import mediapipe as mp
import serial
import time
import numpy as np
import threading
import pyvirtualcam
from collections import deque
from scipy.ndimage import gaussian_filter1d

# ========== INITIALIZATION ==========
# Serial Communication
try:
    arduino = serial.Serial('COM5', 115200, timeout=0.1)
    time.sleep(1)
except serial.SerialException as e:
    print(f"Error opening serial port: {e}")
    arduino = None

# Face Detection
mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(
    model_selection=1,
    min_detection_confidence=0.80
)

# Camera Setup
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
if not cap.isOpened():
    print("Error: Could not open USB camera.")
    exit()

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)
cap.set(cv2.CAP_PROP_AUTOFOCUS, 0)
cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 1)
cap.set(cv2.CAP_PROP_EXPOSURE, 100)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# ========== TRACKING PARAMETERS ==========
selected_face = None
selected_face_id = None
face_buffer = 80
last_seen_time = 0
face_lost_threshold = 1.5
selection_confirmed = False
selection_time = 0
click_point = None

# Smoothing
SMOOTHING_WINDOW_SIZE = 5
x_history = deque(maxlen=SMOOTHING_WINDOW_SIZE)
y_history = deque(maxlen=SMOOTHING_WINDOW_SIZE)

# Dynamic parameters
initial_deadzone = 30
stable_deadzone = 15
current_deadzone = initial_deadzone

initial_smoothing = 0.8
stable_smoothing = 0.4
current_smoothing = initial_smoothing

MAX_SPEED = 150
last_sent_x, last_sent_y = 0, 0
last_send_time = time.time()

# ========== VISUAL SETTINGS ==========
# Colors
COLOR_DETECTED = (0, 255, 0)  # Green for detected faces
COLOR_TRACKING = (0, 215, 255)  # Gold for tracking
COLOR_SELECTION = (255, 0, 255)  # Magenta for selection
COLOR_TEXT = (10, 10, 10)  # Dark for text background
COLOR_TEXT_FG = (255, 255, 255)  # White for text

# Animation
selection_animation_start = 0
selection_animation_duration = 1.0
tracking_indicator_size = 0  # For pulsing effect

# Thread-safe lock
serial_lock = threading.Lock()


# ========== FUNCTIONS ==========
def select_face(event, x, y, flags, param):
    global selected_face, selected_face_id, selection_confirmed, selection_time, click_point
    if event == cv2.EVENT_LBUTTONDOWN:
        selected_face = (x, y)
        selected_face_id = None
        selection_confirmed = False
        selection_time = time.time()
        selection_animation_start = time.time()
        click_point = (x, y)
        x_history.clear()
        y_history.clear()


def calculate_selection_confidence(face_bbox, click_point):
    x, y, w, h, cx, cy = face_bbox
    distance = np.sqrt((cx - click_point[0]) ** 2 + (cy - click_point[1]) ** 2)
    size_factor = min(w, h)
    distance_score = max(0, 1 - distance / face_buffer)
    size_score = min(1, size_factor / 100)
    return 0.7 * distance_score + 0.3 * size_score


def apply_adaptive_smoothing(cx, cy):
    global current_smoothing, current_deadzone

    tracking_duration = time.time() - selection_time
    transition_factor = min(1.0, tracking_duration / 2.0)

    current_smoothing = initial_smoothing - (initial_smoothing - stable_smoothing) * transition_factor
    current_deadzone = initial_deadzone - (initial_deadzone - stable_deadzone) * transition_factor

    if not x_history:
        smoothed_x, smoothed_y = cx, cy
    else:
        smoothed_x = current_smoothing * x_history[-1] + (1 - current_smoothing) * cx
        smoothed_y = current_smoothing * y_history[-1] + (1 - current_smoothing) * cy

    x_history.append(smoothed_x)
    y_history.append(smoothed_y)

    return smoothed_x, smoothed_y


def send_to_arduino(cx, cy):
    global arduino, last_sent_x, last_sent_y, last_send_time, current_deadzone

    if not arduino or not selection_confirmed:
        return

    current_time = time.time()
    time_elapsed = current_time - last_send_time

    dx = cx - last_sent_x
    dy = cy - last_sent_y

    if abs(dx) > current_deadzone or abs(dy) > current_deadzone:
        if time_elapsed > 0:
            speed = np.sqrt(dx ** 2 + dy ** 2) / time_elapsed
            if speed > MAX_SPEED:
                scale = MAX_SPEED / speed
                dx *= scale
                dy *= scale

        new_x = last_sent_x + dx
        new_y = last_sent_y + dy

        command = f"X{int(new_x)}Y{int(new_y)}\n"
        with serial_lock:
            arduino.write(command.encode())

        last_sent_x, last_sent_y = new_x, new_y
        last_send_time = current_time
        print(f"Sent to Arduino: {command.strip()} (Deadzone: {int(current_deadzone)})")


def draw_selection_animation(frame, progress):
    if click_point:
        radius = int(30 * (1 - progress))
        thickness = max(1, int(3 * (1 - progress)))
        cv2.circle(frame, click_point, radius, COLOR_SELECTION, thickness)
        cv2.circle(frame, click_point, 2, COLOR_SELECTION, -1)


def draw_tracking_status(frame, x, y, w, h):
    global tracking_indicator_size

    # Pulsing effect for the tracking box
    tracking_indicator_size = (tracking_indicator_size + 0.1) % 1.0
    pulse_factor = 0.8 + 0.2 * np.sin(tracking_indicator_size * 2 * np.pi)

    # Main tracking rectangle with pulsing effect
    thickness = int(2 * pulse_factor)
    cv2.rectangle(frame, (x, y), (x + w, y + h), COLOR_TRACKING, thickness)

    # Corner markers with pulsing effect
    corner_size = min(30, w // 4, h // 4)
    corner_thickness = int(2 * pulse_factor)

    # Top-left
    cv2.line(frame, (x, y), (x + corner_size, y), COLOR_TRACKING, corner_thickness)
    cv2.line(frame, (x, y), (x, y + corner_size), COLOR_TRACKING, corner_thickness)
    # Top-right
    cv2.line(frame, (x + w, y), (x + w - corner_size, y), COLOR_TRACKING, corner_thickness)
    cv2.line(frame, (x + w, y), (x + w, y + corner_size), COLOR_TRACKING, corner_thickness)
    # Bottom-left
    cv2.line(frame, (x, y + h), (x + corner_size, y + h), COLOR_TRACKING, corner_thickness)
    cv2.line(frame, (x, y + h), (x, y + h - corner_size), COLOR_TRACKING, corner_thickness)
    # Bottom-right
    cv2.line(frame, (x + w, y + h), (x + w - corner_size, y + h), COLOR_TRACKING, corner_thickness)
    cv2.line(frame, (x + w, y + h), (x + w, y + h - corner_size), COLOR_TRACKING, corner_thickness)

    # Center crosshair
    cx, cy = x + w // 2, y + h // 2
    cross_size = int(10 * pulse_factor)
    cv2.line(frame, (cx - cross_size, cy), (cx + cross_size, cy), COLOR_TRACKING, 1)
    cv2.line(frame, (cx, cy - cross_size), (cx, cy + cross_size), COLOR_TRACKING, 1)


def draw_status_bar(frame, text):
    # Create a filled rectangle for the status bar background
    cv2.rectangle(frame, (0, 0), (frame.shape[1], 40), COLOR_TEXT, -1)

    # Add main status text
    cv2.putText(frame, text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, COLOR_TEXT_FG, 2)

    # Add subtle border
    cv2.line(frame, (0, 40), (frame.shape[1], 40), (100, 100, 100), 1)


# ========== MAIN LOOP ==========
try:
    with pyvirtualcam.Camera(width=640, height=480, fps=30) as cam:
        print("Virtual camera started. Select it in any meeting app.")

        cv2.namedWindow("Face Tracking")
        cv2.setMouseCallback("Face Tracking", select_face)

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                print("Error: Frame capture failed.")
                break

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_detection.process(rgb_frame)

            detected_faces = {}
            current_time = time.time()

            # Draw selection animation if active
            if click_point and (current_time - selection_time) < selection_animation_duration:
                progress = (current_time - selection_time) / selection_animation_duration
                draw_selection_animation(frame, progress)

            if results.detections:
                for idx, detection in enumerate(results.detections):
                    bboxC = detection.location_data.relative_bounding_box
                    h, w = frame.shape[:2]
                    x = int(bboxC.xmin * w)
                    y = int(bboxC.ymin * h)
                    width = int(bboxC.width * w)
                    height = int(bboxC.height * h)

                    x, y = max(0, x), max(0, y)
                    width = min(w - x, width)
                    height = min(h - y, height)

                    cx = x + width // 2
                    cy = y + height // 2
                    detected_faces[idx] = (x, y, width, height, cx, cy)

                    # Draw all detected faces
                    cv2.rectangle(frame, (x, y), (x + width, y + height), COLOR_DETECTED, 1)
                    cv2.circle(frame, (cx, cy), 3, COLOR_DETECTED, -1)

            # Face selection and tracking
            if selected_face and detected_faces:
                best_face = None
                max_confidence = 0

                for face_id, face_data in detected_faces.items():
                    confidence = calculate_selection_confidence(face_data, selected_face)
                    if confidence > max_confidence:
                        max_confidence = confidence
                        best_face = (face_id, *face_data)

                if best_face and (selection_confirmed or max_confidence > 0.7):
                    face_id, x, y, w, h, cx, cy = best_face

                    if not selection_confirmed:
                        selection_confirmed = True
                        selection_time = time.time()
                        current_deadzone = initial_deadzone
                        current_smoothing = initial_smoothing
                        x_history.clear()
                        y_history.clear()

                    selected_face = (cx, cy)
                    selected_face_id = face_id
                    last_seen_time = current_time

                    smoothed_cx, smoothed_cy = apply_adaptive_smoothing(cx, cy)
                    send_to_arduino(smoothed_cx, smoothed_cy)

                    # Enhanced visual feedback for tracking
                    draw_tracking_status(frame, x, y, w, h)

                    # Draw smoothed center point
                    cv2.circle(frame, (int(smoothed_cx), int(smoothed_cy)), 5, (255, 255, 0), -1)

                    # Status information
                    tracking_duration = current_time - selection_time
                    status_text = (f"TRACKING: {tracking_duration:.1f}s | "
                                   f"Smooth: {current_smoothing:.2f} | "
                                   f"Deadzone: {current_deadzone:.0f}px")
                    draw_status_bar(frame, status_text)

            # Draw "Click to select face" prompt when no selection
            elif not selected_face:
                prompt = "Click on a face to track"
                text_size = cv2.getTextSize(prompt, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)[0]
                text_x = (frame.shape[1] - text_size[0]) // 2
                text_y = 30

                # Text background for better visibility
                cv2.rectangle(frame,
                              (text_x - 5, text_y - text_size[1] - 5),
                              (text_x + text_size[0] + 5, text_y + 5),
                              (50, 50, 50), -1)

                cv2.putText(frame, prompt, (text_x, text_y),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, COLOR_TEXT_FG, 2)
                cv2.putText(frame, prompt, (text_x, text_y),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 1)

            cv2.imshow("Face Tracking", frame)
            cam.send(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            cam.sleep_until_next_frame()

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

except Exception as e:
    print(f"Error: {e}")

# Cleanup
cap.release()
if arduino:
    arduino.close()
cv2.destroyAllWindows()