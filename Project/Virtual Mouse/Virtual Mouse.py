import cv2
import numpy as np
import mediapipe as mp

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.8,
    min_tracking_confidence=0.8
)

# Initialize video capture
cap = cv2.VideoCapture(0)
cap.set(3, 1280)  # Width
cap.set(4, 720)   # Height

# Drawing configuration
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 0, 0)]  # Blue, Green, Red, Eraser
color_names = ["BLUE", "GREEN", "RED", "ERASER"]
color_index = 0
draw_color = colors[color_index]
brush_size = 15
eraser_size = 50

# Canvas setup
canvas = np.zeros((720, 1280, 3), dtype=np.uint8)
last_point = None

def get_finger_state(landmarks):
    """Determine which fingers are raised"""
    finger_tips = [4, 8, 12, 16, 20]
    finger_states = []

    # Thumb
    thumb_state = landmarks[4].x < landmarks[3].x
    finger_states.append(thumb_state)

    # Other fingers
    for tip_id in [8, 12, 16, 20]:
        finger_states.append(landmarks[tip_id].y < landmarks[tip_id - 2].y)

    return finger_states

def draw_color_palette(img):
    """Draw the top-center color selection palette with better style"""
    box_w, box_h = 120, 100
    spacing = 40
    total_width = len(colors) * box_w + (len(colors) - 1) * spacing
    start_x = (img.shape[1] - total_width) // 2
    y1, y2 = 10, 10 + box_h

    for i, color in enumerate(colors):
        x1 = start_x + i * (box_w + spacing)
        x2 = x1 + box_w

        # Draw color box
        cv2.rectangle(img, (x1, y1), (x2, y2), color, -1)

        # Highlight selected color
        if i == color_index:
            cv2.rectangle(img, (x1 - 4, y1 - 4), (x2 + 4, y2 + 4), (255, 255, 255), 4)

        # Label
        cv2.putText(img, color_names[i], (x1 + 10, y2 - 10),
                    cv2.FONT_HERSHEY_DUPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb_frame)

    draw_color_palette(frame)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_drawing.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS,
                mp_drawing.DrawingSpec(color=(121, 22, 76), thickness=2, circle_radius=4),
                mp_drawing.DrawingSpec(color=(121, 44, 250), thickness=2, circle_radius=2)
            )

            landmarks = hand_landmarks.landmark
            h, w, _ = frame.shape

            finger_states = get_finger_state(landmarks)
            index_tip = (int(landmarks[8].x * w), int(landmarks[8].y * h))
            middle_tip = (int(landmarks[12].x * w), int(landmarks[12].y * h))

            # Selection Mode
            if finger_states[1] and finger_states[2]:
                if index_tip[1] < 120:
                    box_w = 120
                    spacing = 40
                    total_width = len(colors) * box_w + (len(colors) - 1) * spacing
                    start_x = (frame.shape[1] - total_width) // 2

                    for i in range(len(colors)):
                        x1 = start_x + i * (box_w + spacing)
                        x2 = x1 + box_w
                        if x1 <= index_tip[0] <= x2:
                            color_index = i
                            draw_color = colors[i]
                            last_point = None
                            break
                else:
                    last_point = None

            # Drawing Mode
            elif finger_states[1] and not finger_states[2]:
                if index_tip[1] > 120:
                    if last_point:
                        thickness = eraser_size if draw_color == (0, 0, 0) else brush_size
                        cv2.line(canvas, last_point, index_tip, draw_color, thickness)

                    cursor_size = eraser_size if draw_color == (0, 0, 0) else brush_size // 2
                    cv2.circle(frame, index_tip, cursor_size, draw_color, 2)
                    last_point = index_tip
                else:
                    last_point = None
            else:
                last_point = None

    # Merge canvas with webcam feed
    gray_canvas = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray_canvas, 1, 255, cv2.THRESH_BINARY)
    mask_inv = cv2.bitwise_not(mask)

    bg = cv2.bitwise_and(frame, frame, mask=mask_inv)
    fg = cv2.bitwise_and(canvas, canvas, mask=mask)
    frame = cv2.add(bg, fg)

    # Show final output
    cv2.imshow("Gesture Paint", frame)

    key = cv2.waitKey(1)
    if key == 27:  # ESC
        break
    elif key == ord('c'):
        canvas = np.zeros_like(canvas)
    elif key == ord('+'):
        brush_size = min(brush_size + 2, 50)
    elif key == ord('-'):
        brush_size = max(brush_size - 2, 5)

cap.release()
cv2.destroyAllWindows()
