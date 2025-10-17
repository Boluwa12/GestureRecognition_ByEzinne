import cv2
import math
import mediapipe as mp

# Initialize MediaPipe Hands and Drawing Utilities
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils



class IsExtended:

    def __init__(self, hand_landmarks):
        self.hand_landmarks = hand_landmarks

    def index_is_extended(self):
        index_tip = self.hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP].y * 100
        index_pip = self.hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_PIP].y * 100
        index_dip = self.hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_DIP].y * 100

        return(index_tip < index_dip < index_pip)


    def middle_is_extended(self):
        middle_tip = self.hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP].y * 100
        middle_dip = self.hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_DIP].y * 100
        middle_pip = self.hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_PIP].y * 100

        return(middle_tip < middle_dip < middle_pip)


    def ring_is_extended(self):
        ring_tip = self.hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP].y * 100
        ring_dip = self.hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_DIP].y * 100
        ring_pip = self.hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_PIP].y * 100

        return(ring_tip < ring_dip < ring_pip)


    def pinky_is_extended(self):
        pinky_tip = self.hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP].y * 100
        pinky_dip = self.hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_DIP].y * 100
        pinky_pip = self.hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_PIP].y * 100

        return(pinky_tip < pinky_dip < pinky_pip)



def implementation(ie):
    #This is where you will check the different conditions for a sign, check the landmarks, and 
    #declare variables, to designate which text displays in the while loop
    
    if ie.index_is_extended() == True and ie.middle_is_extended() == True and ie.ring_is_extended() == True and ie.pinky_is_extended() == True:
        text = "why you dey tell me waka :("
    
    elif ie.index_is_extended() == True and ie.middle_is_extended() == True and ie.ring_is_extended() == False and ie.pinky_is_extended() == False:
        text = "Peace out, baby"

    elif ie.index_is_extended() == True and ie.middle_is_extended() == False and ie.ring_is_extended() == False and ie.pinky_is_extended() == True:
        text = "Devil's Child"

    else:
        text = "stretch your hand and feel the breeze in your nyash"

   
    return text



cap = cv2.VideoCapture(0)
if not cap.isOpened:
    print("Unable to use video camera")



while True:
    ret, frame = cap.read()

    if not ret:
        print("Frame is not opening. Exiting...")
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            # Draw hand landmarks and connections
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            ie = IsExtended(hand_landmarks)
            text = implementation(ie)

            text_list = list(text)
            if len(text_list) > 30:              
                font_size = 1
            elif len(text_list) <= 30:
                font_size = 1.5
            font = cv2.FONT_HERSHEY_PLAIN

            cv2.putText(frame, f"{text}", (30,30), font, font_size, (255, 0, 0), 3, lineType=cv2.LINE_AA)
            #print(IsExtended.index_is_extended())

            
    else:
        font = cv2.FONT_HERSHEY_PLAIN
        cv2.putText(frame, "Hand not producing any gestures", (30,30), font, 2, (255, 0, 0), 3, lineType=cv2.LINE_AA)

    cv2.imshow("Hand Gesture Recognition", frame)
 
    key = cv2.waitKey(1)
    if key == 32 or key == ord('q'):
        break


print(ie.index_is_extended)
print(ie.middle_is_extended)
print(ie.ring_is_extended)
print(ie.pinky_is_extended)


cap.release()
cv2.destroyAllWindows()