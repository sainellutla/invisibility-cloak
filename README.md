# Invisible Cloak

A real-time "Invisible Cloak" effect built with Python and OpenCV. The
program captures an empty background, then uses HSV color segmentation to
detect anything blue (a shirt, a towel, a scarf, whatever's handy) in the
live webcam feed and replaces those pixels with the matching part of the
stored background — making it appear to vanish.

A fun demo of color detection, image masking, background subtraction, and
real-time computer vision.

## Requirements

- Python 3.x
- A webcam
- [`opencv-python`](https://pypi.org/project/opencv-python/) and
  [`numpy`](https://pypi.org/project/numpy/)

Install the dependencies:

```
pip install opencv-python numpy
```

## Usage

```
python main.py
```

- A single window opens showing a normal webcam feed — no setup, no sliders.
- When it starts, **step out of frame** for a second — it captures a clean
  background.
- Step back into frame holding (or wearing) anything blue. Wherever blue is
  detected, it's replaced with the background, making that part vanish.

## Controls

| Key | Action                                             |
|-----|-----------------------------------------------------|
| `b` | Re-capture the background (step out of frame first) |
| `q` | Quit                                                 |

## Tips for best results

- Avoid other blue objects in the background/room; they'll get masked too.
- Keep lighting even — big lighting changes may make detection less clean.
- Keep the camera stationary while the app is running, since the stored
  background is a fixed image.
- If the effect looks off partway through (e.g. lighting shifted), press `b`
  to recapture the background.
