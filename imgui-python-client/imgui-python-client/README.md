# imgui-python-client

This project is a Python client application that utilizes the ImGui library for creating graphical user interfaces. It is structured to separate concerns into different modules, making it easier to manage and extend.

## Project Structure

```
imgui-python-client
├── src
│   ├── client
│   │   ├── __init__.py
│   │   ├── app.py
│   │   ├── ui.py
│   │   └── network.py
│   └── main.py
├── tests
│   └── test_client.py
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
git clone <repository-url>
cd imgui-python-client
pip install -r requirements.txt
```

## Usage

To run the application, execute the following command:

```bash
python src/main.py
```

This will start the application and open the main window.

## Features

- **User Interface**: Built using the ImGui library, providing a responsive and modern interface.
- **Network Communication**: Capable of connecting to a server and sending data.
- **Modular Design**: The application is structured into separate modules for better maintainability.

## Testing

Unit tests are provided to ensure the functionality of the application. To run the tests, use:

```bash
pytest tests/test_client.py
```

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.