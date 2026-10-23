# AI Vision Intelligence Platform

## Project Overview

The AI Vision Intelligence Platform is a Python-based computer vision project being developed to demonstrate an end-to-end AI engineering workflow. The planned application will process images, perform object detection, expose inference through an API, and provide a user interface for viewing results.

The project is currently in its initial development stage. We are establishing the Python project structure, writing small modules, and introducing automated testing before adding computer vision functionality.

## Project Structure

```text
AI-Vision-Intelligence-Platform/
|-- app/
|   `-- project_info.py
|-- configs/
|-- tests/
|   `-- test_project_info.py
|-- .gitignore
`-- README.md
```

### Folder and File Responsibilities

- **`app/`** - Contains the application's Python source code.
- **`tests/`** - Contains automated tests that verify application behavior.
- **`configs/`** - Reserved for application configuration, such as model settings and confidence thresholds, as those features are introduced.
- **`app/project_info.py`** - Contains the `get_project_name()` function, which returns the project name as a string.
- **`tests/test_project_info.py`** - Tests that `get_project_name()` returns the expected project name.

## Running the Test

Activate the project's Python environment and navigate to the project root directory.

Run the following command in Windows Command Prompt:

```cmd
python -m unittest tests.test_project_info -v
```

The test verifies that `get_project_name()` returns `AI Vision Intelligence Platform`.

A successful run reports one test and ends with `OK`.
