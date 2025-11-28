\# Smart Agricultural Perimeter Defence System (Edge AI)



An automated threat detection system designed to protect agricultural perimeters from invasive species (Wild Boars, Macaques) using lightweight Edge AI.



\## 📌 Project Overview

Farmers lose significant crop yield to animal intrusion. Traditional motion sensors trigger on \*any\* movement (leaves, wind), causing false alarms. This project solves that by using \*\*Computer Vision\*\* to specifically classify "Threats" vs "Safe Environment" in real-time.



It utilizes \*\*MobileNetV2\*\* via Transfer Learning to ensure the model is lightweight enough to run on resource-constrained edge devices (like Raspberry Pi or NVIDIA Jetson) while maintaining high accuracy.



\## 🚀 Key Features

\* \*\*Real-Time Detection:\*\* Processes video feeds at 30+ FPS.

\* \*\*Edge-Optimized:\*\* Uses MobileNetV2 (3.5M parameters) instead of ResNet (25M+) for 8x efficiency.

\* \*\*Active Deterrence:\*\* Triggers an immediate audio alarm (Siren/Beep) upon threat verification.

\* \*\*Custom Dataset:\*\* Trained on a specific dataset of regional threats (Indian Wild Boar, Monkeys) and safe classes (Fields, Humans).



\## 🛠️ Tech Stack

\* \*\*Deep Learning:\*\* TensorFlow / Keras (MobileNetV2 Architecture)

\* \*\*Computer Vision:\*\* OpenCV (Video processing \& Overlay)

\* \*\*Hardware Simulation:\*\* Runs on standard laptop webcam (Architecture compatible with ARM-based Edge Devices).

\* \*\*Language:\*\* Python 3.x



\## 📂 Project Structure├── dataset/ # Organized Training Data (Threat vs Safe) ├── scripts/ │ ├── data\_collection.py # Auto-scraper for Bing Images │ ├── train\_model.py # MobileNetV2 Training Pipeline │ └── alarm\_system.py # Main Inference \& Alert Logic ├── mobilenet\_alarm.h5 # Trained Model Weights ├── requirements.txt # Dependencies └── README.md # Documentation



\## ⚙️ Setup \& Installation

1\.  \*\*Clone the repository\*\*

&nbsp;   ```bash

&nbsp;   git clone \[https://github.com/lelouch0018/smart-crop-safety-edgeai-prototype.git](https://github.com/lelouch0018/smart-crop-safety-edgeai-prototype.git)
&nbsp;   cd crop-protection-edge-ai

&nbsp;   ```



2\.  \*\*Install Dependencies\*\*

&nbsp;   ```bash

&nbsp;   pip install -r requirements.txt

&nbsp;   ```



3\.  \*\*Run the System\*\*

&nbsp;   ```bash

&nbsp;   python alarm\_system.py

&nbsp;   ```



\## 🧠 Model Optimization Strategy

I chose \*\*MobileNetV2\*\* over standard CNNs or ResNet50 because of its use of \*\*Depthwise Separable Convolutions\*\*. This reduces the computational cost significantly:



| Model | Parameters | Size | Inference Speed (CPU) |

| :--- | :--- | :--- | :--- |

| ResNet50 | ~25 Million | ~98 MB | Slow (<10 FPS) |

| \*\*MobileNetV2\*\* | \*\*~3.4 Million\*\* | \*\*~14 MB\*\* | \*\*Real-Time (30+ FPS)\*\* |



This design choice makes the system deployable on solar-powered edge hardware in remote fields.



\## 📸 Demo
<img width="1920" height="1200" alt="demo" src="https://github.com/user-attachments/assets/80021a4b-5bfc-463d-b473-49458d857b78" />



