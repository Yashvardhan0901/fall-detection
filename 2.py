import cv2
import numpy as np
#from twilio.rest import Client
import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk, Image

net = cv2.dnn.readNet("D:\Fall detection3\yolov3.weights", "D:\Fall detection3\yolov3 (1).cfg")
layer_names = net.getLayerNames()
output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]

# Your Twilio Account SID and Auth Token
# account_sid = 'your_account_sid'
# auth_token = 'your_auth_token'

# Initialize Twilio client
# client = Client(account_sid, auth_token)

# Your Twilio phone number and recipient phone number
# twilio_phone_number = 'your_twilio_phone_number'
# recipient_phone_number = 'recipient_phone_number'

# Function to handle fall detection
def detect_fall(frame):
    global fall_detected , alerted
    height, width, channels = frame.shape
    fall_detected = False
    # Detect people using YOLO
    blob = cv2.dnn.blobFromImage(frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(output_layers)

    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if class_id == 0 and confidence > 0.5:
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)

                # Apply basic fall detection logic based on height change
                if h < 0.7*w:
                    fall_detected = True
                else:
                    fall_detected = False

    if fall_detected:
        # Display fall alert on UI
        alert_label.config(text='Fall Detected', fg='red')

        # Send an alert 
        if not alerted:
            print("ALERT: Fall Detected")

            # # Send SMS using Twilio
            # message = client.messages.create(
            #     body="ALERT: Fall Detected",
            #     from_=twilio_phone_number,
            #     to=recipient_phone_number
            # )

            # Show a messagebox
            messagebox.showwarning("Fall Detected", "ALERT: Fall Detected")

            alerted = True
    else:
        alerted = False
        alert_label.config(text='No Fall Detected', fg='green')


# Function to process video frames
def process_frames():
    ret, frame = cap.read()
    if not ret:
        root.destroy()
        return
        

    # Resize the frame for display
    frame = cv2.resize(frame, (640, 480))

    # Convert BGR to RGB
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Convert to ImageTk format
    img_tk = ImageTk.PhotoImage(image=Image.fromarray(frame_rgb))

    # Update the label with the new image
    video_label.img_tk = img_tk
    video_label.config(image=img_tk)

    # Detect fall in the current frame
    detect_fall(frame)

    # Schedule the next frame update
    video_label.after(10, process_frames)


# Initialize video capture
cap = cv2.VideoCapture("video_1 (3).mp4")

# Parameters for fall detection
fall_detected = False
alerted = False

# Create the main window
root = tk.Tk()
root.title("Fall Detection")

# Create a label to display video frames
video_label = tk.Label(root)
video_label.pack()

# Create a label to display fall alerts
alert_label = tk.Label(root, text='No Fall Detected', font=('Helvetica', 16), fg='green')
alert_label.pack()

# Start processing video frames
process_frames()

# Run the Tkinter event loop
root.mainloop()

# Release video capture when the window is closed
cap.release()
cv2.destroyAllWindows()