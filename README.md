# 🎯 YOLOv8 Model Trainer

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Model-YOLOv8n-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Status-In%20Development-yellow?style=for-the-badge"/>
</p>

<p align="center">
  A Python-based pipeline for training YOLOv8 object detection models and exporting them for use in user interface applications. Designed to support future quality and size analysis based on user-defined references.
</p>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## 🧠 Overview

This project provides a streamlined pipeline for training custom object detection models using the **YOLOv8n** (nano) architecture from Ultralytics. The trained models are exported and made ready for integration into user interface applications.

In future releases, users will be able to provide their own reference images, enabling automated **quality assessment** and **size analysis** of detected objects.

---

## ✨ Features

- ✅ Custom model training with **YOLOv8n** architecture
- ✅ Export of trained models for UI integration
- ✅ Lightweight and fast inference with the nano variant
- 🔜 User-defined reference-based quality analysis
- 🔜 Object size measurement and analysis
- 🔜 Interactive UI for reference selection and visualization

---

## 🏗️ Architecture

```
┌─────────────────────────────────────┐
│           Data Preparation          │
│  (Dataset labeling & augmentation)  │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│         YOLOv8n Model Training      │
│      (Ultralytics / PyTorch)        │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│          Model Export               │
│    (.pt / ONNX / TFLite etc.)       │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│          UI Application             │
│  (Inference + Quality/Size Analysis)│
└─────────────────────────────────────┘
```

---

## 🔧 Requirements

- Python 3.8+
- [Ultralytics](https://github.com/ultralytics/ultralytics) (`yolov8`)
- PyTorch
- OpenCV
- NumPy

> Full dependency list is available in `requirements.txt`.

---

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

### Training a Model

```bash
python train.py --data data.yaml --epochs 100 --imgsz 640
```

| Argument | Default | Description |
|----------|---------|-------------|
| `--data` | `data.yaml` | Path to dataset configuration file |
| `--epochs` | `100` | Number of training epochs |
| `--imgsz` | `640` | Input image size |
| `--weights` | `yolov8n.pt` | Pre-trained weights to start from |

### Exporting the Model

```bash
python export.py --weights runs/train/exp/weights/best.pt --format onnx
```

### Running Inference

```bash
python predict.py --source path/to/image_or_video --weights best.pt
```

---

## 📁 Project Structure

```
📦 project-root/
├── 📂 data/                  # Dataset files and annotations
│   └── data.yaml             # Dataset configuration
├── 📂 runs/                  # Training outputs (auto-generated)
│   └── train/
│       └── exp/
│           └── weights/
│               ├── best.pt   # Best model checkpoint
│               └── last.pt   # Last model checkpoint
├── 📂 models/                # Exported models for UI
├── 📄 train.py               # Training script
├── 📄 export.py              # Model export script
├── 📄 predict.py             # Inference script
├── 📄 requirements.txt       # Python dependencies
└── 📄 README.md
```

---

## 🗺️ Roadmap

- [x] YOLOv8n model training pipeline
- [x] Model export for UI deployment
- [ ] User interface for model interaction
- [ ] Reference image selection by user
- [ ] Quality analysis based on user-defined references
- [ ] Object size measurement and comparison
- [ ] Reporting and visualization dashboard

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

Please make sure your code follows the existing style and includes relevant documentation.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<p align="center">
  Made with ❤️ using <a href="https://github.com/ultralytics/ultralytics">Ultralytics YOLOv8</a>
</p>
