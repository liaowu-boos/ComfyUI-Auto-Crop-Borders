import torch
import numpy as np


class AutoCropBlackBorders:
    """
    自动裁切图片黑边的节点
    Auto crop continuous black borders from images
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),  # ComfyUI 图片格式
                "threshold": ("INT", {
                    "default": 10,
                    "min": 0,
                    "max": 255,
                    "step": 1,
                    "display": "number"
                }),  # 黑色阈值，低于此值的像素视为黑色
                "padding": ("INT", {
                    "default": 0,
                    "min": -1000,
                    "max": 1000,
                    "step": 1,
                    "display": "number"
                }),  # 裁切后保留的边缘像素（正数=向外扩展，负数=向内收缩）
            }
        }
    
    RETURN_TYPES = ("IMAGE", "MASK")
    RETURN_NAMES = ("IMAGE", "BOX_MASK")
    FUNCTION = "crop_black_borders"
    CATEGORY = "Design Tools/Image"
    
    def crop_black_borders(self, image, threshold, padding):
        """
        裁切图片的黑边
        
        Args:
            image: ComfyUI 图片张量 (B, H, W, C)
            threshold: 黑色阈值 (0-255)
            padding: 裁切后的边缘调整（正数=向外扩展保留黑边，负数=向内收缩去除噪点）
            
        Returns:
            tuple: (裁切后的图片, 对应的遮罩)
        """
        # 获取批次中的第一张图片
        if len(image.shape) == 4:
            img_tensor = image[0]  # (H, W, C)
        else:
            img_tensor = image
            
        # 转换为 numpy 数组进行处理
        img_np = (img_tensor.cpu().numpy() * 255).astype(np.uint8)
        height, width, channels = img_np.shape
        
        # 转为灰度图进行边界检测
        if channels == 3:
            # RGB 转灰度
            gray = np.dot(img_np, [0.299, 0.587, 0.114])
        elif channels == 4:
            # RGBA 转灰度，忽略 alpha 通道
            gray = np.dot(img_np[:, :, :3], [0.299, 0.587, 0.114])
        else:
            gray = img_np.squeeze()
            
        # 找到所有非黑色像素（值 > threshold）
        non_black_mask = gray > threshold
        
        # 检查是否全是黑色
        if not np.any(non_black_mask):
            # 全是黑色，返回原图和全零遮罩
            print("警告: 图片全为黑色，不进行裁切")
            mask = torch.zeros((height, width), dtype=torch.float32)
            if len(image.shape) == 4:
                return (image, mask.unsqueeze(0))
            else:
                return (image.unsqueeze(0), mask.unsqueeze(0))
        
        # 找到非黑色像素的边界坐标
        rows = np.any(non_black_mask, axis=1)
        cols = np.any(non_black_mask, axis=0)
        
        # 计算最小外接矩形
        top = np.argmax(rows)  # 最上边的非黑色行
        bottom = len(rows) - np.argmax(rows[::-1]) - 1  # 最下边的非黑色行
        left = np.argmax(cols)  # 最左边的非黑色列
        right = len(cols) - np.argmax(cols[::-1]) - 1  # 最右边的非黑色列
        
        # 应用 padding（正数=向外扩展，负数=向内收缩）
        # 无论正负，都要确保坐标在图片范围内
        top = max(0, min(height - 1, top - padding))
        bottom = max(0, min(height - 1, bottom + padding))
        left = max(0, min(width - 1, left - padding))
        right = max(0, min(width - 1, right + padding))
        
        # 确保裁切区域有效（top < bottom, left < right）
        if top >= bottom or left >= right:
            # 如果负数 padding 太大导致区域无效，返回原图
            print("警告: padding 值过大导致裁切区域无效，返回原图")
            mask = torch.zeros((height, width), dtype=torch.float32)
            if len(image.shape) == 4:
                return (image, mask.unsqueeze(0))
            else:
                return (image.unsqueeze(0), mask.unsqueeze(0))
        
        # 裁切图片
        cropped_img = img_tensor[top:bottom+1, left:right+1, :]
        
        # 创建对应的遮罩（裁切保留区域为 1，其余为 0）
        mask = torch.zeros((height, width), dtype=torch.float32)
        mask[top:bottom+1, left:right+1] = 1.0
        
        # 确保返回的图片格式正确 (B, H, W, C)
        if len(cropped_img.shape) == 3:
            cropped_img = cropped_img.unsqueeze(0)
        if len(mask.shape) == 2:
            mask = mask.unsqueeze(0)
            
        print(f"裁切完成: 原尺寸 {height}x{width} -> 新尺寸 {cropped_img.shape[1]}x{cropped_img.shape[2]}")
        print(f"裁切区域: top={top}, bottom={bottom}, left={left}, right={right}")
        
        return (cropped_img, mask)


# 节点映射
NODE_CLASS_MAPPINGS = {
    "AutoCropBlackBorders": AutoCropBlackBorders
}

# 显示名称映射
NODE_DISPLAY_NAME_MAPPINGS = {
    "AutoCropBlackBorders": "Auto Crop Black Borders"
}
