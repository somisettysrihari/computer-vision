import argparse
from pathlib import Path

import cv2


parser = argparse.ArgumentParser(
    description="Rotate an image 90 degrees clockwise."
)
parser.add_argument("input", nargs="?", default="sample.jpg")
parser.add_argument(
    "-o", "--output", default="Experiment_Outputs/exp_10_rotated.jpg"
)
args = parser.parse_args()

image = cv2.imread(args.input)
if image is None:
    parser.error(f"Could not read input image: {args.input}")

rotated = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)
output = Path(args.output)
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), rotated):
    parser.error(f"Could not write output image: {output}")
print(f"Saved rotated image to {output}")
