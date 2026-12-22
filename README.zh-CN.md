# ComfyUI 自动裁剪黑边

[![English](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/lang-en.svg)](README.md#comfyui-auto-crop-borders "Switch to English") [![简体中文](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/lang-zh-active.svg)](#comfyui-自动裁剪黑边 "简体中文") &nbsp; ![ComfyUI 图像 · 输出 图像和遮罩 · 许可 MIT](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/badges.zh-CN.svg)

裁掉图片四周的连续黑边，同时输出与原图等大的遮罩。白色区域标出保留的画面。

[安装方法](#安装方法) · [Discord 交流群](https://discord.gg/p4U8vnY5ET) · [反馈问题](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/issues)

![湖面图片的输入、裁剪结果和与原图等大的黑白遮罩](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/result.zh-CN.png)

**1920 × 1080 → 1920 × 800**。节点去掉上下各 140 像素的黑边，画面宽度和内容比例保持不变。

## 工作流

![自动裁剪黑边节点同时输出裁剪结果和裁剪遮罩，遮罩转换成图像后可以直接预览。](https://cdn.jsdelivr.net/gh/liaowu-alex/ComfyUI-Auto-Crop-Borders@f5220f2a4b3526c5b3423a1020642dbcede0d2b3/workflow.zh-CN.jpg)

[工作流 JSON](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/blob/f5220f2a4b3526c5b3423a1020642dbcede0d2b3/auto-crop.zh-CN.json) · [示例原图](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/blob/da12170acb46e08211024748915332965fec7d7a/alpine-lake.png) · [原图和工作流 ZIP](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/archive/f5220f2a4b3526c5b3423a1020642dbcede0d2b3.zip)

示例中的「自动裁剪黑边」对应节点 `Auto Crop Black Borders`。将 `alpine-lake.png` 放进 `ComfyUI/input/`，导入工作流后选择这张图。保持 `threshold=10`、`padding=0`，运行后可以同时检查图片和遮罩。

## 功能特点

- 🎯 **自动检测**：用灰度值识别黑边
- ✂️ **精确裁切**：计算非黑色内容的最小外接矩形
- 🎛️ **灵活控制**：可调节阈值和边距参数
- 🔄 **双重输出**：同时返回裁切后的图片和对应遮罩
- 🛡️ **安全处理**：全黑图片会原样返回，遮罩为全黑

## 节点信息

- **节点名称**　Auto Crop Black Borders
- **分类**　Design Tools/Image
- **输入**　IMAGE, threshold (INT), padding (INT)
- **输出**　IMAGE, BOX_MASK (MASK)

## 参数说明

### `image` (IMAGE)
- **类型**：IMAGE（ComfyUI 图片格式）
- **说明**：待处理的输入图片

### `threshold` (INT)
- **类型**：整数
- **范围**：0 - 255
- **默认值**：10
- **说明**：黑色检测的像素亮度阈值。灰度值严格大于阈值的像素才会参与计算。较低的值只检测纯黑色，较高的值会包含深灰色像素。
  - `0`：仅纯黑色像素（RGB: 0,0,0）
  - `10`：接近黑色的像素（推荐用于大多数情况）
  - `50`：深灰色像素
  - `100+`：中灰色及更深的颜色

### `padding` (INT)
- **类型**：整数
- **范围**：-1000 到 1000
- **默认值**：0
- **说明**：在检测后调整裁切边界
  - **正数**（如 `10`）：向外扩展，保留一些黑边
  - **零** (`0`)：精确在检测边界处裁切
  - **负数**（如 `-10`）：向内收缩，去除边缘噪点/伪影

**Padding 使用场景**：
- 正数边距：为美观保留小边框
- 负数边距：去除边缘残留噪点或压缩伪影

## 安装方法

### 方法 1：ComfyUI Manager
1. 打开 ComfyUI Manager
2. 搜索 "Auto Crop Black Borders"，未找到时请使用下方手动安装方法。
3. 点击安装

### 方法 2：手动安装
1. 进入 ComfyUI 自定义节点目录：
   ```bash
   cd ComfyUI/custom_nodes/
   ```

2. 克隆此仓库：
   ```bash
   git clone https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders.git
   ```

3. 如缺少依赖，在 ComfyUI 使用的 Python 环境中执行以下命令。
   ```bash
   cd ComfyUI-Auto-Crop-Borders
   python -m pip install -r requirements.txt
   ```

4. 重启 ComfyUI

## 使用示例

一张 1920 × 1080 的图片，上下各有 140 像素纯黑边，内容铺满中间区域。保留默认值即可得到 1920 × 800 的图片，以及一张 1920 × 1080 的遮罩。

1. 在工作流中添加 "Auto Crop Black Borders" 节点
2. 将图片连接到 `image` 输入
3. 调整参数：
   - 设置 `threshold` 定义什么算作"黑色"
   - 设置 `padding` 微调裁切边界
4. 节点输出：
   - **IMAGE**：裁切后的图片
   - **BOX_MASK**：显示裁切区域（白色）与移除区域（黑色）的遮罩

## 使用限制

- 一次传入一张图片。批量输入时只检测第一张，成功时只返回该张的裁切结果。
- 找不到高于阈值的像素，或调整边距后宽度或高度不足 2 像素时，节点返回原始输入和一张全黑遮罩。
- 检测时忽略透明通道。边缘孤立亮点也会扩大裁切范围，可适当调高阈值后检查遮罩。

## 算法原理

1. **灰度转换**：将输入图片转换为灰度图进行分析
2. **黑色像素检测**：识别所有亮度 > 阈值的像素
3. **边界框计算**：找到包含所有非黑色像素的最小矩形
4. **边距应用**：根据 padding 值调整边界
5. **裁切处理**：提取最终区域并生成对应遮罩

## 依赖要求

- ComfyUI
- PyTorch 2.0 及以上
- NumPy 1.24 及以上

## 许可证

MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 贡献

欢迎提交 Issue 和 Pull Request！

## 作者

**liaowu**
