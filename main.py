from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

image_path = "images/sample2.jpg"
image = cv2.imread(image_path)

if image is None:
    print("Image not found. Check the file path.")
else:
    results = model(image)

    annotated_image = results[0].plot()

    cv2.imwrite("outputs/detected_sample.jpg", annotated_image)

    cv2.imshow("VisionTrack - Detection Result", annotated_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()