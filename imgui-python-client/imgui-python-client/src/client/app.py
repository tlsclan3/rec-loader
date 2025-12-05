class App:
    def __init__(self):
        import imgui
        from imgui.integrations.glfw import GlfwRenderer
        import glfw

        self.window = None
        self.running = True
        self.imgui_context = imgui.create_context()
        self.renderer = GlfwRenderer(self.imgui_context)

    def run(self):
        if not glfw.init():
            return

        self.window = glfw.create_window(1280, 720, "ImGui Python Client", None, None)
        glfw.make_context_current(self.window)

        while self.running:
            glfw.poll_events()
            self.render()
            glfw.swap_buffers(self.window)

        glfw.terminate()

    def render(self):
        imgui.new_frame()

        # Here you would call your UI drawing methods
        # For example: self.ui.create_main_window()

        imgui.render()