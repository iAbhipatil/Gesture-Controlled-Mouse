import cv2
import mediapipe as mp
import pyautogui
import time

# ================= SAFETY =================
pyautogui.FAILSAFE = True   # Move mouse to top-left to stop program

# ================= INITIALIZATION =================
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

# Screen size for mouse movement
screen_w, screen_h = pyautogui.size()

# Mouse smoothening
prev_x, prev_y = 0, 0
smoothening = 7

# Cooldown for key actions
last_action_time = 0
cooldown = 1.2  # seconds

gesture_name = "None"

print("Program is running... Show your hand to the camera!")

# ================= MAIN LOOP =================
while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results = hands.process(img_rgb)

    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(
                img, hand_landmarks, mp_hands.HAND_CONNECTIONS
            )

            # -------- LANDMARKS --------
            lm = hand_landmarks.landmark

            index_tip = lm[8]
            index_joint = lm[6]

            middle_tip = lm[12]
            middle_joint = lm[10]

            ring_tip = lm[16]
            ring_joint = lm[14]

            pinky_tip = lm[20]
            pinky_joint = lm[18]

            thumb_tip = lm[4]
            thumb_joint = lm[2]

            # -------- FINGER STATES --------
            fingers = [
                1 if thumb_tip.x < thumb_joint.x else 0,
                1 if index_tip.y < index_joint.y else 0,
                1 if middle_tip.y < middle_joint.y else 0,
                1 if ring_tip.y < ring_joint.y else 0,
                1 if pinky_tip.y < pinky_joint.y else 0,
            ]

            current_time = time.time()

            # ================= GESTURES =================

            # ☝️ INDEX FINGER ONLY → MOUSE MOVE
            if fingers == [0, 1, 0, 0, 0]:
                gesture_name = "Mouse Move"

                x = int(index_tip.x * screen_w)
                y = int(index_tip.y * screen_h)

                curr_x = prev_x + (x - prev_x) / smoothening
                curr_y = prev_y + (y - prev_y) / smoothening

                pyautogui.moveTo(curr_x, curr_y)

                prev_x, prev_y = curr_x, curr_y

            # ✋ OPEN PALM → NEXT PAGE
            elif fingers == [1, 1, 1, 1, 1] and current_time - last_action_time > cooldown:
                gesture_name = "Next Page"
                pyautogui.press("pagedown")
                last_action_time = current_time

            # ✊ FIST → PREVIOUS PAGE
            elif fingers == [0, 0, 0, 0, 0] and current_time - last_action_time > cooldown:
                gesture_name = "Previous Page"
                pyautogui.press("pageup")
                last_action_time = current_time

            else:
                gesture_name = "None"

    # ================= UI OVERLAY =================
    cv2.rectangle(img, (0, 0), (350, 60), (0, 0, 0), -1)
    cv2.putText(
        img,
        f"Gesture: {gesture_name}",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Hand Gesture Control", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# ================= CLEANUP =================
cap.release()
cv2.destroyAllWindows()
