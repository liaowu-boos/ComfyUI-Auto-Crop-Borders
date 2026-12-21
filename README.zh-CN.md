# ComfyUI Auto Crop Borders

[English](README.md) · [Discord 交流群](https://discord.gg/p4U8vnY5ET) · [反馈问题](https://github.com/liaowu-alex/ComfyUI-Auto-Crop-Borders/issues)

## 概述

用一个 ComfyUI 节点裁掉截图、扫描件或电影画面四周的连续黑边，同时保留原图尺寸的矩形遮罩。

![1920 × 1080 的画面去掉上下各 140 像素的黑边后得到 1920 × 800 的图片](./overview.svg)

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
