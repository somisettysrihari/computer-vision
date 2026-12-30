import argparse
from pathlib import Path

import cv2


parser = argparse.ArgumentParser(description="Erode an image.")
parser.add_argument("input", nargs="?", default="sample.jpg")
parser.add_argument(
    "-o", "--output", default="Experiment_Outputs/exp_6_eroded.jpg"
)
args = parser.parse_args()

image = cv2.imread(args.input)
if image is None:
    parser.error(f"Could not read input image: {args.input}")

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
eroded = cv2.erode(image, kernel, iterations=1)
output = Path(args.output)
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), eroded):
    parser.error(f"Could not write output image: {output}")
print(f"Saved eroded image to {output}")
