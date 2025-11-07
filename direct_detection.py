import Jetson.GPIO as GPIO
import time
from ultralytics import YOLO
import cv2
import requests

# ================= GPIO Pin Configuration =================
SENSOR_PIN = 36  # IR sensor input
ENA = 15         # DC motor enable pin
IN1 = 11         # DC motor IN1
IN2 = 13         # DC motor IN2
TRIG_PIN = 29    # Ultrasonic Trigger
ECHO_PIN = 31    # Ultrasonic Echo

# Stepper Motor Configuration
IN1_STEPPER, IN2_STEPPER, IN3_STEPPER, IN4_STEPPER = 12, 16, 18, 22
stepper_pins = [IN1_STEPPER, IN2_STEPPER, IN3_STEPPER, IN4_STEPPER]
STEPS_PER_REV = 512
COMPARTMENTS = 4
STEPS_PER_COMPARTMENT = STEPS_PER_REV // COMPARTMENTS

# Waste Category to Compartment Mapping
waste_to_compartment = {
    "paper": 2,
    "plastic": 3,
    "bio-stationary": 0,
    "others": 1
}

# Stepper Motor Step Sequence
sequence = [
    [1, 0, 0, 0],
    [0, 1, 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1],
]

# ================= Telegram Configuration =================
BOT_TOKEN = "7514359948:AAG584Sg-lBuOtDwh6ld9xJUh8U8MMVSse0"
CHAT_ID = "600620446"
MESSAGE = "Compartment {compartment} is full!"

# ================= GPIO Setup =================
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(SENSOR_PIN, GPIO.IN)
GPIO.setup(ENA, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(IN1, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(IN2, GPIO.OUT, initial=GPIO.LOW)
GPIO.setup(TRIG_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)
GPIO.setup(stepper_pins, GPIO.OUT, initial=GPIO.LOW)

# ================= Load YOLOv8 Model =================
model = YOLO("best3.pt")  # Replace with your trained model path

# ================= Helper Functions =================
def rotate_motor(steps, direction):
    if direction not in [-1, 1]:
        print("Invalid direction.")
        return

    step_sequence = sequence if direction == 1 else sequence[::-1]

    for _ in range(steps):
        for step in step_sequence:
            for pin, val in zip(stepper_pins, step):
                GPIO.output(pin, val)
            time.sleep(0.005)
    for pin in stepper_pins:
        GPIO.output(pin, GPIO.LOW)

def rotate_to_compartment(current, target):
    steps_to_move = (target - current) % COMPARTMENTS
    if steps_to_move > COMPARTMENTS // 2:
        steps_to_move -= COMPARTMENTS

    direction = 1 if steps_to_move > 0 else -1
    steps = abs(steps_to_move) * STEPS_PER_COMPARTMENT
    rotate_motor(steps, direction)

    return target

def classify_waste(frame, confidence_threshold=0.5):
    results = model(frame)
    boxes = results[0].boxes
    names = results[0].names

    if len(boxes) == 0:
        print("No objects detected by YOLO.")
        return None

    sorted_boxes = sorted(boxes, key=lambda x: x.conf.item(), reverse=True)

    for box in sorted_boxes:
        conf = box.conf.item()
        class_id = int(box.cls.item())
        class_name = names[class_id]

        if conf >= confidence_threshold:
            print(f"Detected '{class_name}' with confidence {conf:.2f}")
            return class_name

    print("No detection met confidence threshold.")
    return None

def get_distance():
    GPIO.output(TRIG_PIN, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(TRIG_PIN, GPIO.LOW)

    while GPIO.input(ECHO_PIN) == 0:
        pulse_start = time.time()
    while GPIO.input(ECHO_PIN) == 1:
        pulse_end = time.time()

    pulse_duration = pulse_end - pulse_start
    distance = (pulse_duration * 34300) / 2
    return distance

def send_alert(compartment):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    response = requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": MESSAGE.format(compartment=compartment)
    })
    if response.status_code == 200:
        print(f"✅ Alert sent: Compartment {compartment} is full!")
    else:
        print(f"❌ Failed to send alert: {response.text}")

def is_compartment_full(compartment):
    distance = get_distance()
    print(f"📏 Distance from sensor: {distance:.2f} cm")
    if distance < 5:
        send_alert(compartment)
        return True
    return False

# ================= Main =================
def main():
    current_compartment = waste_to_compartment["bio-stationary"]
    cap = cv2.VideoCapture(0)

    try:
        print("System ready. Waiting for objects...")

        while True:
            sensor_value = GPIO.input(SENSOR_PIN)

            if sensor_value == GPIO.LOW:
                print("Object detected. Capturing image before any motor runs...")
                time.sleep(1.0)
                for _ in range(5): cap.read()

                ret, frame = cap.read()
                if not ret:
                    print("Camera error: Failed to capture image.")
                    continue

                timestamp = int(time.time())
                filename = f"captured_{timestamp}.jpg"
                cv2.imwrite(filename, frame)
                print(f"Image saved as {filename}")

                detected_waste = classify_waste(frame, confidence_threshold=0.5)
                if not detected_waste:
                    print("No valid detection. Defaulting to 'others'.")
                    detected_waste = "others"

                if detected_waste not in waste_to_compartment:
                    print(f"Unrecognized category: {detected_waste}. Skipping...")
                    continue

                target_compartment = waste_to_compartment[detected_waste]
                print(f"Target compartment for '{detected_waste}': {target_compartment}")

                if is_compartment_full(target_compartment):
                    print("⚠ Compartment is full. Skipping rotation.")
                    continue

                print("Rotating to target compartment...")
                current_compartment = rotate_to_compartment(current_compartment, target_compartment)
                print("Stepper motor rotation complete.")

                print("Activating conveyor belt for 4 seconds...")
                GPIO.output(ENA, GPIO.HIGH)
                GPIO.output(IN1, GPIO.HIGH)
                GPIO.output(IN2, GPIO.LOW)
                time.sleep(4)
                GPIO.output(IN1, GPIO.LOW)
                GPIO.output(IN2, GPIO.LOW)
                GPIO.output(ENA, GPIO.LOW)
                print("Conveyor operation complete.")

                time.sleep(2)
                time.sleep(3)
            else:
                print("No object detected.")
            time.sleep(0.1)

    except KeyboardInterrupt:
        print("Exiting program manually.")

    finally:
        cap.release()
        GPIO.cleanup()
        print("All resources released.")

if name == "main":
    main()