import unittest
from src.client.app import App
from src.client.ui import UI
from src.client.network import Network

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = App()

    def test_run(self):
        self.app.run()
        self.assertTrue(self.app.is_running)

class TestUI(unittest.TestCase):
    def setUp(self):
        self.ui = UI()

    def test_create_main_window(self):
        self.ui.create_main_window()
        self.assertTrue(self.ui.main_window_created)

    def test_draw(self):
        self.ui.create_main_window()
        self.ui.draw()
        self.assertTrue(self.ui.elements_drawn)

class TestNetwork(unittest.TestCase):
    def setUp(self):
        self.network = Network()

    def test_connect(self):
        self.network.connect("localhost", 8080)
        self.assertTrue(self.network.is_connected)

    def test_send_data(self):
        self.network.connect("localhost", 8080)
        result = self.network.send_data("test data")
        self.assertTrue(result)

if __name__ == '__main__':
    unittest.main()