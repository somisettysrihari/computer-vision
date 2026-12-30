import argparse
from pathlib import Path

import cv2


parser = argparse.ArgumentParser(
    description="Write a video with slow motion in the first half and fast "
    "motion in the second half."
)
parser.add_argument("input", help="Path to the input video.")
parser.add_argument(
    "-o", "--output", default="Experiment_Outputs/exp_7_slow_fast.mp4"
)
args = parser.parse_args()

capture = cv2.VideoCapture(args.input)
if not capture.isOpened():
    parser.error(f"Could not open input video: {args.input}")

fps = capture.get(cv2.CAP_PROP_FPS)
frame_count = int(capture.get(cv2.CAP_PROP_FRAME_COUNT))
width = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
if fps <= 0 or frame_count <= 0 or width <= 0 or height <= 0:
    capture.release()
    parser.error(f"Input video has invalid metadata: {args.input}")

output = Path(args.output)
output.parent.mkdir(parents=True, exist_ok=True)
writer = cv2.VideoWriter(
    str(output), cv2.VideoWriter_fourcc(*"mp4v"), fps, (width, height)
)
if not writer.isOpened():
    capture.release()
    parser.error(f"Could not create output video: {output}")

split_at = frame_count // 2
index = 0
while True:
    success, frame = capture.read()
    if not success:
        break
    if index < split_at:
        writer.write(frame)
        writer.write(frame)
    elif index % 2 == 0:
        writer.write(frame)
    index += 1

capture.release()
writer.release()
print(f"Saved slow-fast video to {output}")
