# ComfyUI Auto Crop Borders

Trim black bars from a still image and get a full-size mask showing exactly what remains.

[Quick start](#quick-start) · [Chinese guide](README.zh-CN.md) · [Join Discord](https://discord.gg/p4U8vnY5ET) · [Report an issue](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/issues)

![Removing 140-pixel bars above and below a 1920 × 1080 frame produces a 1920 × 800 image. The mask marks the retained area in white.](./overview.svg)

## Quick start

Run this from your ComfyUI installation directory.

```bash
cd custom_nodes
git clone https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders.git
```

Restart ComfyUI. Search for **Auto Crop Black Borders** under **Design Tools → Image**.

1. Connect **Load Image** to the node's `image` input.
2. Leave `threshold` at **10** and `padding` at **0** for the first run.
3. Send `IMAGE` to **Preview Image**. To check the crop against the original frame, connect `BOX_MASK` to **Convert Mask to Image** and preview that output too.

## Remove letterboxing

Take a 1920 × 1080 still with a full-width picture and 140 pixels of black above and below it. The default crop keeps rows 140 through 939, counting from zero.

| Output | Dimensions | What you get |
| --- | --- | --- |
| `IMAGE` | 1920 × 800 | The picture at its original scale |
| `BOX_MASK` | 1920 × 1080 | White inside the crop, black outside it |

Set `padding` to **10** to keep ten pixels of each bar. This gives you a 1920 × 820 image. Padding stops at the original edges.

## Tune the crop

| Setting | Default | Range | Adjustment |
| --- | --- | --- | --- |
| `threshold` | 10 | 0 to 255 | Raise it for gray bars. Lower it if dark details disappear. |
| `padding` | 0 | −1000 to 1000 px | Positive values expand the crop. Negative values cut into all four sides. |

The [node](nodes.py) fits a rectangle around every pixel whose grayscale brightness **exceeds** the threshold. It ignores the alpha channel. Even one bright pixel near an edge can keep a border in the result.

**Use one image per run.** With a batch, the node examines only the first image and returns just that crop on success. If no pixel clears the threshold or the adjusted crop is under two pixels wide or high, it returns the original input and one all-black mask.

## Dependencies and license

ComfyUI normally includes PyTorch 2.0+ and NumPy 1.24+. If either is missing, run the following in ComfyUI's Python environment from the installation directory.

```bash
python -m pip install -r custom_nodes/ComfyUI-Auto-Crop-Borders/requirements.txt
```

[Requirements](requirements.txt) · [MIT license](LICENSE)
