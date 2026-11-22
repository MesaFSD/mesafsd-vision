
import depthai as dai
from depthai_nodes.node import ParsingNeuralNetwork


class YoloPPipeline:
    MODEL = "luxonis/yolo-p:bdd100k-320x320"

    def __init__(self):
        self.pipeline = None
        self.queues = None

    def start(self):
        self.pipeline = dai.Pipeline()

        # 1. Initialize the RGB camera
        camera = self.pipeline.create(
            dai.node.Camera
        ).build()

        # 2. Load YOLO-P and its output parsers
        model = dai.NNModelDescription(self.MODEL)

        nn = self.pipeline.create(
            ParsingNeuralNetwork
        ).build(camera, model, fps=10)

        # 3. Create synchronized output queue
        self.queues = nn.outputs.createOutputQueue()

        # 4. Start inference
        self.pipeline.start()

    def get_results(self):
        """Return detections, drivable area, lane lines."""
        group = self.queues.get()

        return {
            "detections": group["0"],
            "drivable_area": group["1"],
            "lane_lines": group["2"],
        }

    def is_running(self):
        return self.pipeline.isRunning()

    def stop(self):
        if self.pipeline:
            self.pipeline.stop()
