

import depthai as dai
from depthai_nodes.node import ParsingNeuralNetwork


class YoloPPipeline:
    MODEL = "luxonis/yolo-p:bdd100k-320x320"

    def __init__(self):
        self.pipeline = None
        self.nn = None

    def build(self):
        self.pipeline = dai.Pipeline()

        # Create RGB camera
        camera = self.pipeline.create(
            dai.node.Camera
        ).build()

        # Load YOLO-P
        model = dai.NNModelDescription(self.MODEL)

        # Store NN as an instance attribute
        self.nn = self.pipeline.create(
            ParsingNeuralNetwork
        ).build(camera, model, fps=10)

    def start(self):
        self.pipeline.start()

    def is_running(self):
        return self.pipeline.isRunning()

    def stop(self):
        if self.pipeline is not None:
            self.pipeline.stop()

