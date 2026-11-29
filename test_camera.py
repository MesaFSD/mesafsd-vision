
import depthai as dai

print("DepthAI version:", dai.__version__)

print("Searching for OAK devices...")
devices = dai.Device.getAllAvailableDevices()

for device in devices:
    print(device)

print("Attempting to connect...")

with dai.Pipeline() as pipeline:
    device = pipeline.getDefaultDevice()
    print("Successfully connected!")
    print("Device ID:", device.getDeviceInfo().getDeviceId())
