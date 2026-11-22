
from src.camera import YoloPPipeline
from src.visualizer import YoloPVisualizer


def main():
    camera = YoloPPipeline()
    visualizer = YoloPVisualizer()

    try:
        camera.build()
        visualizer.setup(camera.nn)

        camera.start()
        visualizer.register(camera.pipeline)

        print("YOLO-P running")
        print("Open http://localhost:8082")
        print("Press Ctrl+C to stop")

        while camera.is_running():
            if visualizer.should_close():
                break

    except KeyboardInterrupt:
        print("Stopping...")

    finally:
        camera.stop()


if __name__ == "__main__":
    main()
