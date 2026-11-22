
# MesaFSD Vision

Computer vision experiments for MesaFSD using the
Luxonis OAK-D LR camera and YOLO-P.

## Features

- Object detection
- Drivable-area segmentation
- Lane-line segmentation
- Browser-based visualization

## Requirements

- Python 3.10+
- Luxonis OAK-D LR
- USB connection to laptop or Raspberry Pi
- Compatible DepthAI v3 installation

## Installation (Laptop)

Clone the repository:

```bash
git clone <REPOSITORY_URL>
cd mesafsd-vision
```

Create a Python environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows activation:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running on Laptop

1. Connect the OAK-D LR camera via USB.
2. Activate the Python environment.
3. Start the application:

```bash
python main.py
```

Open the visualizer:

http://localhost:8082

Press Ctrl+C to stop.

## Raspberry Pi Setup

SSH into the Pi:

```bash
ssh <USER>@<PI_ADDRESS>
```

Clone the repository and install dependencies:

```bash
git clone <REPOSITORY_URL>
cd mesafsd-vision

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
```

Connect OAK-D LR via USB and run:

```bash
python main.py
```

## Viewing Pi Output from Laptop

If the Pi is headless, use SSH port forwarding:

```bash
ssh -L 8082:localhost:8082 <USER>@<PI_ADDRESS>
```

Keep this SSH session open.

On the laptop, visit:

http://localhost:8082

Note: Live visualization also uses WebSocket port 8765.
If needed, forward both ports:

```bash
ssh -L 8082:localhost:8082 \
    -L 8765:localhost:8765 \
    <USER>@<PI_ADDRESS>
```

## Updating the Pi

After pushing changes to GitHub:

```bash
cd mesafsd-vision
git pull
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Notes

- Run this project from the repository root.
- The camera must be accessible to the machine
  running the Python application.
- YOLO-P may require the model archive configuration
  from the official Luxonis example.
- No ROS 2, MAVLink, or ArduRover control is included.
- This is an experimental perception application,
  not a vehicle safety system.

These are the direct packages needed for the current browser-visualization approach. No separate OpenCV code is being used.

**Important:** This code is a starter implementation, not a hardware-tested application. The main thing to verify is YOLO-P model loading. Luxonis's actual YOLO-P example uses an `NNArchive` built from a YAML configuration, so I would use that as the reference if your `NNModelDescription` initialization raises an error.

Official references: <Link url="https://github.com/luxonis/oak-examples/blob/main/neural-networks/object-detection/yolo-p/main.py" title="YOLO-P source"/> · <Link url="https://docs.luxonis.com/software-v3/depthai/tools/oak-visualizer" title="DepthAI visualizer documentation"/>.