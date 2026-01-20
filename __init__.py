# 1. 这里从 nodes.py 导入你的节点类
# 如果你的 nodes.py 里写的 class 叫 AutoCropNode，就把下面的 AutoCropBlackBorders 改成 AutoCropNode
from .nodes import AutoCropBlackBorders

# 2. 告诉 ComfyUI 这个类叫什么
NODE_CLASS_MAPPINGS = {
    "AutoCropBlackBorders": AutoCropBlackBorders
}

# 3. 告诉 ComfyUI 在菜单里显示什么名字
NODE_DISPLAY_NAME_MAPPINGS = {
    "AutoCropBlackBorders": "Auto Crop Black Borders"
}

# 4. 导出这些信息
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]