import tkinter as tk

class OverlayRecognitionBox:
    def __init__(self):
        # 创建根窗口，但隐藏它
        self.root = tk.Tk()
        self.root.withdraw()  # 隐藏主窗口

        # 创建透明的 Toplevel 作为识别框
        self.box = tk.Toplevel(self.root)
        self.box.geometry("300x200+100+100")  # 设置初始大小和位置
        self.box.config(bg='black')  # 黑色背景框体
        self.box.attributes('-alpha', 0.3)  # 设置透明度
        self.box.overrideredirect(True)  # 去掉标题栏
        self.box.attributes('-topmost', True)  # 置顶

        # 创建一个 Frame 作为边框
        self.frame = tk.Frame(self.box, bg='black', bd=2)
        self.frame.pack(fill=tk.BOTH, expand=True)

        # 添加关闭按钮
        self.close_button = tk.Button(self.frame, text="关闭", command=self.close)
        self.close_button.pack(side=tk.BOTTOM, pady=5)

        # 允许拖动和调整大小
        self.frame.bind("<Button-1>", self.start_move)
        self.frame.bind("<B1-Motion>", self.moving)
        self.frame.bind("<ButtonRelease-1>", self.stop_move)

        self.start_x = self.start_y = 0  # 鼠标按下时的位置
        self.resizing = False

        # 启动窗口循环
        self.root.mainloop()

    def start_move(self, event):
        """记录鼠标按下的初始位置"""
        self.start_x = event.x
        self.start_y = event.y
        if event.widget == self.frame:
            self.resizing = True

    def moving(self, event):
        """更新框体的位置或大小"""
        dx = event.x - self.start_x
        dy = event.y - self.start_y
        if self.resizing:
            new_width = max(self.box.winfo_width() + dx, 50)  # 设置最小宽度
            new_height = max(self.box.winfo_height() + dy, 50)  # 设置最小高度
            self.box.geometry(f"{new_width}x{new_height}")
        else:
            new_x = self.box.winfo_x() + dx
            new_y = self.box.winfo_y() + dy
            self.box.geometry(f"+{new_x}+{new_y}")

    def stop_move(self, event):
        """停止拖动或调整大小"""
        self.resizing = False
        self.save_position()

    def save_position(self):
        """保存框的当前坐标和大小"""
        x, y = self.box.winfo_x(), self.box.winfo_y()
        width, height = self.box.winfo_width(), self.box.winfo_height()
        print(f"框的位置和大小: x={x}, y={y}, width={width}, height={height}")

        # 将位置保存到文件
        with open("box_position.txt", "w") as f:
            f.write(f"{x},{y},{width},{height}")

    def close(self):
        """关闭识别框"""
        self.root.quit()

if __name__ == "__main__":
    OverlayRecognitionBox()
