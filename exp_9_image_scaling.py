import argparse
from pathlib import Path

import cv2


parser = argparse.ArgumentParser(description="Scale an image to half size.")
parser.add_argument("input", nargs="?", default="sample.jpg")
parser.add_argument(
    "-o", "--output", default="Experiment_Outputs/exp_9_scaled.jpg"
)
args = parser.parse_args()

image = cv2.imread(args.input)
if image is None:
    parser.error(f"Could not read input image: {args.input}")

height, width = image.shape[:2]
scaled = cv2.resize(
    image,
    (max(1, width // 2), max(1, height // 2)),
    interpolation=cv2.INTER_AREA,
)
output = Path(args.output)
output.parent.mkdir(parents=True, exist_ok=True)
if not cv2.imwrite(str(output), scaled):
    parser.error(f"Could not write output image: {output}")
print(f"Saved half-size image to {output}")
