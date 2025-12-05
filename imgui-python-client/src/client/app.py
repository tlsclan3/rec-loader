import imgui
from imgui.integrations.glfw import GlfwRenderer
import glfw

class App:
    def __init__(self):
        self.glfw = glfw
        self.window = None
        self.running = True
        self.imgui_context = imgui.create_context()
        self.renderer = GlfwRenderer(self.imgui_context)
    def run(self):
        if not self.glfw.init(): # type: ignore
            return

        self.window = self.glfw.create_window(1280, 720, "ImGui Python Client", None, None)
        self.glfw.make_context_current(self.window) # pyright: ignore[reportUndefinedVariable]

        while self.running:
            self.glfw.poll_events()
            self.render()
            self.glfw.swap_buffers(self.window)

        self.glfw.terminate()
        self.glfw.terminate()
    def render(self):
        imgui.new_frame()

        self.ui.draw()

        imgui.render()
