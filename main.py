"""
main.py — Real-time Invisible Cloak effect using OpenCV.

Plug-and-play: run it, step out of frame for a second while it captures
the empty background, then step back in with anything blue (a shirt, a
towel, a scarf, whatever) — that area is replaced live with the stored
background, making it appear to vanish. Everything happens in a single
window that otherwise looks like a normal webcam feed.

Controls:
    b - re-capture the background (step out of frame first)
    q - quit
"""

import cv2
import numpy as np

WINDOW = "Invisible Cloak"
WARMUP_FRAMES = 30
BACKGROUND_FRAMES = 30

# Broad blue range covering most fabrics (denim, cotton shirts, towels,
# synthetic cloth) under normal indoor lighting. Two bands are combined so
# both darker/desaturated blues and bright saturated blues get caught.
BLUE_RANGES = [
    (np.array([90, 40, 40]), np.array([130, 255, 255])),
    (np.array([90, 40, 20]), np.array([130, 150, 130])),
]


def capture_background(cap, num_frames=BACKGROUND_FRAMES):
    frames = []
    while len(frames) < num_frames:
        ret, frame = cap.read()
        if not ret:
            continue
        frames.append(cv2.flip(frame, 1))
    return np.median(frames, axis=0).astype(np.uint8)


def make_cloak_mask(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    mask = None
    for lower, upper in BLUE_RANGES:
        band = cv2.inRange(hsv, lower, upper)
        mask = band if mask is None else cv2.bitwise_or(mask, band)

    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel, iterations=1)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)

    return mask


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: could not open webcam.")
        return

    for _ in range(WARMUP_FRAMES):
        cap.read()

    print("Step out of frame — capturing background...")
    background = capture_background(cap)
    print("Ready. Hold up anything blue to disappear. 'b' = recapture background, 'q' = quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: failed to grab frame from webcam.")
            break

        frame = cv2.flip(frame, 1)

        cloak_mask = make_cloak_mask(frame)
        inverse_mask = cv2.bitwise_not(cloak_mask)

        cloak_area = cv2.bitwise_and(background, background, mask=cloak_mask)
        visible_area = cv2.bitwise_and(frame, frame, mask=inverse_mask)
        final = cv2.addWeighted(cloak_area, 1, visible_area, 1, 0)

        cv2.imshow(WINDOW, final)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("b"):
            print("Step out of frame — recapturing background...")
            background = capture_background(cap)

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
