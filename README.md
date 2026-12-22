# ComfyUI Auto Crop Borders

[![English](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/lang-en-active.svg)](#comfyui-auto-crop-borders "English") [![简体中文](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/lang-zh.svg)](README.zh-CN.md#comfyui-自动裁剪黑边 "切换到简体中文") &nbsp; ![ComfyUI Image · Output IMAGE + MASK · License MIT](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@da12170acb46e08211024748915332965fec7d7a/badges.svg)

Remove black bars from a still image. Get the cropped picture and a mask that shows exactly which pixels you kept.

[Quick start](#quick-start) · [Join Discord](https://discord.gg/p4U8vnY5ET) · [Report an issue](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/issues)

![A lake scene before and after cropping, with the retained area shown in white on a full-size mask.](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@da12170acb46e08211024748915332965fec7d7a/result.png)

**1920 × 1080 → 1920 × 800.** The node removes 140 pixels from the top and bottom without resizing the picture.

## Workflow

![Auto Crop Black Borders sends the picture to one preview and BOX_MASK through Convert Mask to Image to another.](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@da12170acb46e08211024748915332965fec7d7a/workflow.jpg)

[Workflow JSON](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/blob/da12170acb46e08211024748915332965fec7d7a/auto-crop.json) · [Original image](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/blob/da12170acb46e08211024748915332965fec7d7a/alpine-lake.png) · [Image and workflow ZIP](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/archive/da12170acb46e08211024748915332965fec7d7a.zip)

Save `alpine-lake.png` in `ComfyUI/input/`. Open the workflow, select the image and run it with `threshold=10` and `padding=0` to see both outputs.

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
