import cv2
import numpy as np

# Load YOLO model
net = cv2.dnn.readNet("D:\Fall detection3\yolov3.weights", "D:\Fall detection3\yolov3 (1).cfg")
layer_names = net.getLayerNames()
output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]

# Initialize video capture
cap = cv2.VideoCapture("video_6.mp4")

# Parameters for fall detection
fall_detected = False

# Alert parameters
alerted = False
count=0

while True:
    ret, frame = cap.read()
    if not ret:
        break
    count += 1
    if count % 3 != 0:
        continue
    frame=cv2.resize(frame,(1020,500))

    height, width, channels = frame.shape

    # Detect people using YOLO
    blob = cv2.dnn.blobFromImage(frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False) #It returns a 4-dimensional array/blob for the input image.
    net.setInput(blob)                                                  # You can additionally use it to preprocess your image to match your input requirements. 
    outs = net.forward(output_layers)                                    #You can use its different parameters to transform your image,

    class_ids = []
    confidences = []
    boxes = []

    # Process YOLO output and draw bounding boxes
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if class_id == 0 and confidence > 0.5:  # 0 corresponds to the 'person' class
                #x, y, w, h = detection[0:4] * np.array([width, height, width, height])
                 # Object detected
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)

                # Rectangle coordinates
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)

                # Draw bounding box
                cv2.rectangle(frame, (int(x), int(y)), (int(x + w), int(y + h)), (0, 255, 0), 2)

                # Apply basic fall detection logic based on height change
                if h < 0.7 * w:
                    fall_detected = True
                else:
                    fall_detected = False

    if fall_detected:
        cv2.putText(frame, 'Fall Detected', (150,150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        cv2.rectangle(frame, (int(x), int(y)), (int(x + w), int(y + h)), (0, 0, 255), 2)
        # Send an alert (e.g., play a sound)
        if not alerted:
            print("ALERT: Fall Detected")
            alerted = True
    else:
        alerted = False

    cv2.imshow("Fall Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

