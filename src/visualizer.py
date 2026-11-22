
import depthai as dai


class YoloPVisualizer:
    def __init__(self):
        self.remote = dai.RemoteConnection(httpPort=8082)

    def setup(self, nn):
        self.remote.addTopic(
            "Video", nn.passthrough, "images"
        )
        self.remote.addTopic(
            "Detections", nn.getOutput(0), "images"
        )
        self.remote.addTopic(
            "Road Segmentation", nn.getOutput(1), "images"
        )
        self.remote.addTopic(
            "Lane Segmentation", nn.getOutput(2), "images"
        )

    def register(self, pipeline):
        self.remote.registerPipeline(pipeline)

    def should_close(self):
        return self.remote.waitKey(1) == ord("q")
