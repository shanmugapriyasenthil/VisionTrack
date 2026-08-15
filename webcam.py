from ultralytics import YOLO # import the yolo model
import cv2 #this is open cv
# the cnn is a layer in the YOLO 
model = YOLO("yolov8m.pt") #this is the specific model that we use

cap = cv2.VideoCapture(0) # this is to open the camara and also the 0 indicate the default camara and 1 indicate the external cam which can be used

if not cap.isOpened():
    print("Webcam not found.")
else:
    while True:
        success, frame = cap.read() # success is the true or false value and the frame is the obj that iss detected

        if not success:
            print("Failed to read frame from webcam.")
            break

        results = model(frame, conf=0.35)

        annotated_frame = results[0].plot()

        cv2.imshow("VisionTrack - Live Webcam Detection", annotated_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord("q"):
            break

        if cv2.getWindowProperty("VisionTrack - Live Webcam Detection", cv2.WND_PROP_VISIBLE) < 1:
            break

    cap.release()
    cv2.destroyAllWindows()