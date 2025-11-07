from ultralytics import YOLO
import cv2
import matplotlib.pyplot as plt
import os
import numpy as np
from datetime import datetime

# Load the trained YOLOv8 model
model = YOLO("C:\\Users\\shith\\Desktop\\project_root\\models\\best (6).pt")

# Load an image
image_path = "C:\\Users\\shith\\Desktop\\project_root\\test_images\\omm.jpg"
image = cv2.imread(image_path)

if image is None:
    raise FileNotFoundError(f"Failed to load image at: {image_path}")

# Perform detection
results = model(image)

# Check if any bounding boxes are detected
if len(results[0].boxes) == 0:
    print("❌No bounding boxes detected. .")
else:
    print("✅Bounding boxes detected..")

    # Annotate the image with detected bounding boxes
    annotated_frame = results[0].plot()

    if not isinstance(annotated_frame, (cv2.UMat, cv2.Mat, np.ndarray)):
        annotated_frame = np.array(annotated_frame)

    # Extract confidence scores and bounding box coordinates
    print("\nDetected Objects with Confidence Scores and Bounding Box Coordinates:")
    for box in results[0].boxes:
        x1, y1, x2, y2 = box.xyxy[0].tolist()  # Bounding box coordinates (top-left and bottom-right)
        confidence = box.conf[0].item()       # Confidence score
        class_id = box.cls[0].item()          # Class ID of the detected object

        print(f"Class ID: {class_id}, Confidence: {confidence:.2f}, Bounding Box: ({x1:.2f}, {y1:.2f}, {x2:.2f}, {y2:.2f})")

    # Save the detected image with a unique filename
    output_dir = "C:\\Users\\shith\\Desktop\\project_root\\detected_images"
    os.makedirs(output_dir, exist_ok=True)

    # Generate a unique filename using timestamp
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_path = os.path.join(output_dir, f'detected_image_{timestamp}.jpg')

    success = cv2.imwrite(output_path, annotated_frame)

    if success:
        print(f"✅ Detected image saved at: {output_path}")
    else:
        print("❌ Failed to save the detected image.")
