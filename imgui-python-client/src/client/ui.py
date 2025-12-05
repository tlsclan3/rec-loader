class UI:
    def __init__(self):
        self.esp_enabled = False
        self.chams_enabled = False

    def create_main_window(self):
        pass

    def draw(self):
        import imgui

        imgui.begin("Settings")

        changed, self.esp_enabled = imgui.checkbox("ESP", self.esp_enabled)
        if changed:
            if self.esp_enabled:
                self.enable_esp()
            else:
                self.disable_esp()

        changed, self.chams_enabled = imgui.checkbox("Chams", self.chams_enabled)
        if changed:
            if self.chams_enabled:
                self.enable_chams()
            else:
                self.disable_chams()

        imgui.end()

    def enable_esp(self):
        print("ESP Enabled")

    def disable_esp(self):
        print("ESP Disabled")

    def enable_chams(self):
        print("Chams Enabled")

    def disable_chams(self):
        print("Chams Disabled")
