from ultralytics import YOLO  # For YOLO-based models
import json
import cv2

# Step 1: Define the classification categories
paper = {"paper"}
bio_stationary = {"pencil", "rubber"}
plastic= {"bottle", "plastic bag", "sharpner", "plastic_scale", "pen"}
others = set()  # Automatically classify unknown objects into "others"

# Step 2: Load the object detection model
model = YOLO("C:\\Users\\shith\\Desktop\\project_root\\best.pt")  # Replace with your trained model's path

# Step 3: Classify detected objects
def classify_objects(detections):
    classifications = {
        "paper": [],
        "bio_stationary": [],
        "plastic": [],
        "others": []
    }

    # Iterate through detected objects
    for detection in detections:
        object_name = detection['name']
        if object_name in paper:
            classifications["paper"].append(object_name)
        elif object_name in bio_stationary:
            classifications["bio_stationary"].append(object_name)
        elif object_name in plastic:
            classifications["plastic"].append(object_name)
        else:
            classifications["others"].append(object_name)
    
    return classifications

# Step 4: Perform object detection on a video
video_path = "C:\\Users\\shith\\Desktop\\project_root\\test_images\\kijkn.mp4"# Replace with your video path
cap = cv2.VideoCapture(video_path)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    results = model(frame)
    
    # Parse detections (YOLO-specific format example)
    detections = []
    for result in results:
        for box in result.boxes:
            class_id = int(box.cls)
            object_name = model.names[class_id]  # Ensure model.names is a valid dictionary
            detections.append({"name": object_name, "confidence": float(box.conf)})
    
    # Step 5: Classify the detected objects
    classified_objects = classify_objects(detections)
    
    # Step 6: Output the results
    print(json.dumps(classified_objects, indent=4))

cap.release()
cv2.destroyAllWindows()
