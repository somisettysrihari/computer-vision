import argparse
from pathlib import Path

import cv2


parser = argparse.ArgumentParser(description="Dilate an image.")
parser.add_argument("input", nargs="?", default="sample.jpg")
parser.add_argument(
    "-o", "--output", default="Experiment_Outputs/exp_8_dilated.jpg"
)
args = parser.parse_args()

image = cv2.imread(args.input)
if image is None:
    parser.error(f"Could not read input image: {args.input}")

kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
dilated = cv2.dilate(image, kernel, iterations=1)
output = Path(args.output)
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), dilated):
    parser.error(f"Could not write output image: {output}")
print(f"Saved dilated image to {output}")
