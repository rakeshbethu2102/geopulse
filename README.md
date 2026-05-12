# GeoPulse Contour Intelligence Engine

A human-inspired contour mapping and denoising system for seismic-style layered images.

## Features

- Bottom contour tracking
- Noise rejection
- Discontinuity handling
- Region denoising
- Ridge-based layer detection

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Setup

### Prepare Input Image

Before running the application, you need to place an input image at `data/input/test.png`.

**Option 1: Use an existing image**
```bash
copy "C:\path\to\your\image.png" "data\input\test.png"
```

**Option 2: Generate a sample test image**
```bash
python -c "import numpy as np; import cv2; img = np.random.randint(0, 256, (512, 512), dtype=np.uint8); cv2.imwrite('data/input/test.png', img)"
```

## Run

```bash
python app.py
```

The application will process the input image through the following pipeline:

1. **Preprocessing** - Image enhancement
2. **Ridge Detection** - Compute energy map for layer detection
3. **Contour Tracing** - Trace bottom contour from energy map
4. **Discontinuity Handling** - Smooth and handle contour breaks
5. **Region Denoising** - Denoise area between contours
6. **Visualization** - Draw final contour on denoised image

## Output

Results are saved in `data/output/`:
- `enhanced.png` - Preprocessed/enhanced image
- `energy_map.png` - Ridge detection energy map
- `denoised.png` - Denoised region between contours
- `final_output.png` - Final output with traced contour overlay

## Troubleshooting

### Error: "Image not found"
```
ValueError: Image not found
```
**Solution:** Place an image at `data/input/test.png`. See the [Prepare Input Image](#prepare-input-image) section above.

### Error: "ModuleNotFoundError"
**Solution:** Reinstall dependencies:
```bash
pip install --upgrade opencv-python numpy matplotlib scipy scikit-image
```
