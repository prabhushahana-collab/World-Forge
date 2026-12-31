from pathlib import Path
import cv2

class ImageProcessor:
    def __init__(self, target_size=(640, 480)):
        self.target_size = target_size

    def process(self, image_path):
        path = Path(image_path)
        if not path.is_file():
            raise FileNotFoundError(f"Image file not found: {path}")
        image = cv2.imread(str(path))
        if image is None:
            raise ValueError("Unsupported or invalid image file.")
        resized = cv2.resize(image, self.target_size)
        gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
        return {"image": resized, "grayscale": gray,
                "width": self.target_size[0], "height": self.target_size[1]}
