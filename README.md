# ♻️ Smart Waste Management System (IoT & AI-Based Project)

An **AI-powered automated waste segregation system** designed to classify and separate waste materials efficiently using **YOLOv8 object detection** and **IoT integration** on the **NVIDIA Jetson Nano** platform.
This project aims to promote **smart waste handling**, reduce human involvement, and support **sustainable waste management**.

---

## 🚀 Features

* **Automated Waste Detection:**
  Detects and classifies waste using a stereo vision camera and the YOLOv8 deep learning model.

* **Intelligent Sorting Mechanism:**
  A motorized conveyor belt and rotating dustbin direct waste into the correct compartment.

* **Real-Time Monitoring:**
  Telegram bot integration sends live notifications about system status and bin fullness.

* **IoT-Based Control:**
  Uses Jetson Nano GPIO pins to control conveyor, motors, and sensors in real-time.

* **Fullness Detection:**
  Ultrasonic sensors (HC-SR04) measure compartment levels and alert when bins are full.

---

## 🧠 Technologies Used

| Component     | Description                                                                                                                              |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **Hardware**  | NVIDIA Jetson Nano B01, Stereo Vision Camera, L298N Motor Driver, ULN2003 Stepper Motor Driver, DC Motor, IR Sensors, Ultrasonic Sensors |
| **Software**  | Python, OpenCV, YOLOv8, Telegram Bot API                                                                                                 |
| **Libraries** | `torch`, `opencv-python`, `ultralytics`, `numpy`, `gpiozero`, `telepot`                                                                  |
| **Model**     | YOLOv8 for real-time object detection and waste classification                                                                           |

---

## 🧩 System Architecture

```text
[Waste Input] → [Conveyor Belt + Plastic Rod] → [Stereo Vision Camera]
          ↓
     [YOLOv8 Detection on Jetson Nano]
          ↓
  [Waste Type Identified]
          ↓
 [Stepper Motor Rotates Dustbin] → [Waste Dropped in Correct Bin]
          ↓
 [Ultrasonic Sensor Checks Fullness] → [Telegram Alert]
```

---

## 🖼️ Sample Output

<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/6a98c6bb-2975-49cb-9931-041ce74d97c8" />
<img width="1366" height="768" alt="Screenshot 2025-11-23 145644" src="https://github.com/user-attachments/assets/d52ebdd6-bdc2-4752-b942-4207ea8c1d58" />
<img width="1366" height="768" alt="Screenshot 2025-11-23 145548" src="https://github.com/user-attachments/assets/67f82b62-eafa-422f-b267-57973588d4b1" />
<img width="1366" height="768" alt="Screenshot 2025-11-23 145608" src="https://github.com/user-attachments/assets/d687cf2c-c0de-4bc4-88f3-3f55e811d8de" />

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/https://github.com/sqwieodsjn/smart-waste-management-system.git
cd smart-waste-management-system
```

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Connect Hardware

* Connect sensors and motors to the Jetson Nano GPIO pins.
* Ensure camera modules are properly configured.

### 4️⃣ Run the System

```bash
python main.py
```

---

## 🔍 YOLOv8 Waste Detection

Waste categories:

* 🖊️ Plastic Pen
* 🛍️ Plastic Cover
* 🧽 Rubber
* 📄 Normal Paper

Model Training:

* Trained YOLOv8 on a custom dataset with these four categories.
* Achieved high accuracy in real-time object detection using Jetson Nano.

---

## 📱 Telegram Notification

* Telegram bot created using `BotFather`.
* Sends:

  * **Bin Full Alerts**
  * **System Start/Stop Status**
  * **Detected Waste Summary**

---

## 🧾 Results

* Achieved reliable detection with minimal latency on Jetson Nano.
* Reduced manual waste sorting effort significantly.
* Efficient for small-scale smart city waste segregation units.

---

## 💡 Future Improvements

* Add more waste categories.
* Implement cloud data storage for monitoring waste patterns.
* Integrate solar power for sustainable operation.

---
