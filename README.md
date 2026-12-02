<!--
╔══════════════════════════════════════════════════════════════════════╗
║                    TURKISH TEXT-TO-SPEECH READER                     ║
║                 Professional GitHub Documentation                   ║
╚══════════════════════════════════════════════════════════════════════╝
-->

<div align="center">

# 🔊 Turkish Text-to-Speech Reader

### Multi-Engine • Local and Online • Turkish Text-to-Speech Platform

<p>
  <strong>Python</strong> ·
  <strong>Flask</strong> ·
  <strong>JavaScript</strong> ·
  <strong>Piper TTS</strong> ·
  <strong>Edge TTS</strong>
</p>

<p>
  A Turkish text-to-speech application designed to manage different
  speech synthesis engines through a single interface on Windows.
</p>

<p>
  <a href="https://www.microsoft.com/windows">
    <img src="https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  </a>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12">
  </a>
  <a href="https://flask.palletsprojects.com/">
    <img src="https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  </a>
  <a href="#turkish-character-and-unicode-support">
    <img src="https://img.shields.io/badge/Language-Turkish-E30A17?style=for-the-badge" alt="Turkish">
  </a>
</p>

<p>
  <a href="https://www.python.org/">
    <img src="https://img.shields.io/badge/Architecture-64--bit-blue?style=flat-square" alt="64-bit Architecture">
  </a>
  <a href="#application-interface">
    <img src="https://img.shields.io/badge/Interface-Web%20UI-purple?style=flat-square" alt="Web UI">
  </a>
  <a href="#supported-speech-engines">
    <img src="https://img.shields.io/badge/Engines-Multi--Engine-success?style=flat-square" alt="Multi Engine">
  </a>
  <a href="#how-speech-engines-work">
    <img src="https://img.shields.io/badge/Operating%20Mode-Local%20%2B%20Online-orange?style=flat-square" alt="Local and Online">
  </a>
</p>

</div>

---

<a id="table-of-contents"></a>

# 📖 Table of Contents

- [1. About the Project](#about-the-project)
- [2. Project Purpose](#project-purpose)
- [3. Main Features](#main-features)
- [4. Supported Speech Engines](#supported-speech-engines)
- [5. System Architecture](#system-architecture)
- [6. Technology and Software Infrastructure](#technology-and-software-infrastructure)
- [7. System Requirements](#system-requirements)
- [8. Project Directory Structure](#project-directory-structure)
- [9. Installation](#installation)
- [10. Running the Application](#running-the-application)
- [11. How Speech Engines Work](#how-speech-engines-work)
- [12. Speech Speed Management](#speech-speed-management)
- [13. Turkish Character and Unicode Support](#turkish-character-and-unicode-support)
- [14. Model Management](#model-management)
- [15. Storage and File Management](#storage-and-file-management)
- [16. Application Interface](#application-interface)
- [17. API and Backend Structure](#api-and-backend-structure)
- [18. Logging and Error Management](#logging-and-error-management)
- [19. Performance and Resource Management](#performance-and-resource-management)
- [20. Security and Privacy](#security-and-privacy)
- [21. Testing and Verification](#testing-and-verification)
- [22. Development and Contributing](#development-and-contributing)
- [23. Version History](#version-history)
- [24. Roadmap](#roadmap)
- [25. Known Limitations](#known-limitations)
- [26. License and Third-Party Components](#license-and-third-party-components)
- [27. Project Information](#project-information)

---

<a id="about-the-project"></a>

# 🔊 1. About the Project

Turkish Text-to-Speech Reader is a Windows-oriented desktop utility application that converts text into audio files using different artificial speech synthesis technologies.

Unlike conventional text-reading software, the application aims to bring multiple Text-to-Speech (TTS) engines together under a shared user interface.

The project's core approach is to make different speech synthesis technologies selectable, manageable, and usable through a single application.

The system is designed to support both locally operated speech engines and online speech services.

The application's local web-based interface runs on Python and Flask. Users can connect to the application's local address through a web browser to perform text-to-speech and model management operations.

## Main project components

| Component | Description |
|---|---|
| User interface | HTML, CSS, and JavaScript |
| Application server | Python / Flask |
| Local speech synthesis | Piper and other local engines |
| Online speech synthesis | Microsoft Edge TTS |
| Audio playback | Pygame |
| Model management | Local model and file management |
| Output management | Local audio files |
| Logging system | Application log files |

---

<a id="project-purpose"></a>

# 🎯 2. Project Purpose

The primary purpose of developing this project is to combine different speech synthesis systems within a single application, reducing the need to install and manage each system separately.

## Design objectives

- Convert Turkish text into speech.
- Support multiple speech engines.
- Provide local and online speech synthesis together.
- Allow speech models to be managed within the application.
- Provide users with an understandable interface.
- Store audio files locally.
- Allow engines to operate independently of one another.
- Prevent unnecessary consumption of system resources.
- Preserve and pronounce Turkish characters correctly.
- Establish an architecture suitable for integrating additional speech engines in the future.

## Design principles

1. **Modularity:** Each speech engine should have its own operating structure.
2. **Independence:** A failure in one engine should not unnecessarily affect the use of other engines.
3. **Local control:** Model files belonging to local engines should be manageable within the project.
4. **Performance:** Unnecessary background operations should be avoided.
5. **Transparency:** Installation, verification, and error states should be clearly displayed to the user.
6. **Compatibility:** Existing features should be preserved in subsequent versions.

---

<a id="main-features"></a>

# ✨ 3. Main Features

## 3.1. Multi-engine support

Different TTS technologies can be used through a single interface.

Supported engines:

- Piper
- EMA
- Yazgı
- Microsoft Edge TTS

## 3.2. Local speech synthesis

Local engines are designed to operate without an internet connection once the required models have been installed on the computer.

This structure allows speech generation without depending on an internet connection.

Offline operation depends on all required dependencies and model files for the relevant engine being available on the computer.

## 3.3. Online speech synthesis

Online speech generation can be performed through Microsoft Edge TTS.

An internet connection is required to use the online engine.

## 3.4. Model installation

The required model files for local speech engines can be managed by the application.

## 3.5. Model verification

The availability and usability of installed model files can be checked through a separate operation.

Installation and verification are different operations:

- **Installation:** Obtaining model files and placing them in the appropriate location.
- **Verification:** Checking model files, configurations, and required dependencies.

The mere presence of a model's files does not prove that it can successfully generate speech.

## 3.6. Speech generation

Users can convert their text into speech using the selected engine and voice profile.

## 3.7. Audio file management

Generated audio files can be stored in the output directory within the project.

## 3.8. Storage management

The application aims to display storage usage for model and cache directories.

## 3.9. Speech speed

Speech speed can be adjusted to the extent that the selected speech engine actually supports it.

## 3.10. Error logging

The application aims to store errors that occur during operation in a log file.

---

<a id="supported-speech-engines"></a>

# 🎙️ 4. Supported Speech Engines

## 4.1. Piper TTS

[Piper TTS](https://github.com/rhasspy/piper) is a locally operated Text-to-Speech solution.

Piper voice profiles used in the project:

| Voice Profile | Engine | Operating Mode |
|---|---|---|
| DFKI | Piper | Local |
| Fahrettin | Piper | Local |
| Fettah | Piper | Local |

### Main features of Piper

- Local speech synthesis.
- Model files stored on the computer.
- Offline operation once the required components have been installed.
- Ability to operate through command-line or Python integration.
- Support for model configuration files.

### Model files

Piper models generally consist of a model file and its corresponding configuration file.

Example:

```text
voices/
└── Piper/
    └── DFKI/
        ├── model.onnx
        └── model.onnx.json
```

Actual file names may vary depending on the model package being used.

### Important technical consideration for Piper

Correct transmission of Turkish characters and Turkish pronunciation quality are not the same problem.

UTF-8 encoding ensures that text is transmitted correctly. However, correct phonemization and pronunciation also require appropriate language support in the model and a suitable eSpeak-NG configuration.

For this reason, Piper tests should cover both character transmission and the actual pronunciation of the generated audio.

---

## 4.2. EMA

EMA is one of the local speech engines used in this project.

EMA model files and any associated model caches should be stored in their own directory.

Target directory:

```text
voices/
└── EMA/
    ├── Cache/
    └── Model/
```

Important considerations for EMA:

- Independent storage of model files.
- Separation of its cache directory from other engines.
- Control of model loading operations.
- Error management during audio generation.
- Correct application of supported speed parameters.

The exact model files, package name, model identifiers, and API parameters used by EMA must be determined from the source code and documentation of the relevant version.

---

## 4.3. Yazgı

Yazgı is another local speech engine used in this project.

Target directory:

```text
voices/
└── Yazgi/
    ├── Cache/
    └── Model/
```

Important technical objectives for Yazgı:

- Independent model storage.
- Engine-specific cache management.
- Model verification.
- Audio generation and error management.
- Investigation of speech rate support.

Yazgı's exact model architecture, Python package, and parameters must be verified through its source code.

---

## 4.4. Microsoft Edge TTS

Microsoft Edge TTS is an online speech synthesis system.

Turkish voice profiles used in the project:

| Display Name | Voice Identifier |
|---|---|
| Emel | `tr-TR-EmelNeural` |
| Ahmet | `tr-TR-AhmetNeural` |

### Edge TTS features

- Online speech synthesis.
- Turkish voice profiles.
- No requirement to download local speech models.
- Adjustable speech rate through a supported parameter.

### Important

Edge TTS is an online service.

Therefore:

- An internet connection is required.
- It does not operate like a local Piper model.
- Separate local model files are not required for Emel and Ahmet.
- Service availability depends on external service conditions.

---

# 🏗️ 5. System Architecture

The application's general architecture is based on the following structure:

```mermaid
flowchart TD
    A["User"] --> B["Web Browser"]
    B --> C["HTML / CSS / JavaScript"]
    C --> D["Flask Backend"]

    D --> E["Speech Engine Management"]

    E --> F["Piper TTS"]
    E --> G["EMA"]
    E --> H["Yazgı"]
    E --> I["Microsoft Edge TTS"]

    F --> J["Local Audio File"]
    G --> J
    H --> J
    I --> J

    J --> K["outputs/"]
    D --> L["logs/app.log"]
    E --> M["voices/"]
```

## 5.1. Frontend

The user interface operates through a web browser.

Its main responsibilities:

- Text input field.
- Speech engine selection.
- Voice profile selection.
- Speech rate control.
- Starting speech generation.
- Managing installation and verification operations.
- Displaying operation statuses.
- Displaying error messages.

## 5.2. Backend

The backend operates using Python and Flask.

Its main responsibilities:

- Handling API requests.
- Selecting the speech engine.
- Starting the engine.
- Checking model files.
- Performing speech generation.
- Managing output files.
- Recording errors.

## 5.3. Speech engine layer

Each engine has its own operating method.

Therefore, it is not appropriate to treat all engine parameters as a single common command.

For example:

- Edge TTS uses its own speech rate parameter.
- Piper uses the synthesis parameters it supports.
- EMA and Yazgı should operate using parameters supported by their respective APIs.

## 5.4. File system layer

Speech models, caches, output files, and logs should be kept separate.

This approach simplifies model management and prevents files belonging to different engines from becoming mixed together.

---

# 💻 6. Technology and Software Stack

| Technology | Purpose |
|---|---|
| Python | Main application language |
| Flask | Local web server and API |
| HTML5 | User interface |
| CSS3 | Interface design |
| JavaScript | Client-side operations |
| Edge TTS | Online speech synthesis |
| Piper | Local speech synthesis |
| Pygame | Audio playback |
| JSON | Model configurations and data transfer |
| Subprocess | Operations requiring external process management |
| Logging | Error and operation records |

## 6.1. Python

Python is the primary programming language used by the application.

Version used in the project development environment:

```text
Python 3.12.7
Architecture: 64-bit
```

## 6.2. Flask

Flask provides the local web server and backend API layer.

Known working version:

```text
Flask 3.1.3
```

## 6.3. Edge TTS

Python package used for online speech generation:

```text
edge-tts 7.4.2
```

## 6.4. Pygame

Package used for audio playback:

```text
pygame 2.6.1
```

## 6.5. Python virtual environment

The project's Python dependencies are stored in the `.venv` directory.

This separates project-specific packages from Python packages installed globally on the system.

---

# 🖥️ 7. System Requirements

## Minimum software requirements

| Component | Requirement |
|---|---|
| Operating system | Windows 10 or later |
| Python | 3.12.x, 64-bit |
| Python package manager | pip |
| Web browser | Recent Chromium-based or compatible browser |
| Storage | Depends on the models being used |
| Internet | Required for package installation and Edge TTS |

## Hardware requirements

Hardware requirements vary depending on the selected speech engine and model.

For local models:

- RAM usage varies depending on the model.
- CPU usage affects audio generation time.
- Model files require storage space.
- Some engines may require additional runtime components.

For online engines:

- An internet connection is required.
- Speech synthesis does not have the same resource consumption characteristics as running a local model.

---

# 📁 8. Project Directory Structure

Recommended project organization:

```text
Turkce_Sesli_Okuyucu/
│
├── main.py
├── baslat.bat
│
├── requirements.txt
├── requirements-optional.txt
│
├── README.md
├── LICENSE
├── .gitignore
│
├── .venv/
│
├── voices/
│   │
│   ├── Piper/
│   │   ├── DFKI/
│   │   ├── Fahrettin/
│   │   └── Fettah/
│   │
│   ├── EMA/
│   │   └── Cache/
│   │
│   ├── Yazgi/
│   │   └── Cache/
│   │
│   └── Edge/
│       └── README.txt
│
├── outputs/
│   └── .keep
│
└── logs/
    └── app.log
```

**Note:** This is the target logical directory structure for v2.3. The actual source code may contain unused directories or different naming conventions.

## 8.1. `main.py`

The main application file.

Expected responsibilities:

- Starting the Flask application.
- Managing API endpoints.
- Running speech engines.
- Performing speech generation.
- Model management.
- File management.
- Error logging.

## 8.2. `baslat.bat`

The command script used to start the application on Windows.

## 8.3. `requirements.txt`

The file containing the main Python dependencies.

## 8.4. `requirements-optional.txt`

The file used to contain additional dependencies for optional engines or features.

## 8.5. `.venv/`

The Python virtual environment dedicated to the project.

It should not be uploaded to the GitHub repository.

## 8.6. `voices/`

The main directory where speech models and local data belonging to the engines are stored.

## 8.7. `outputs/`

The directory where generated audio files are stored.

## 8.8. `logs/`

The directory where application logs are stored.

---

# ⚙️ 9. Installation

## 9.1. Python installation

First, Python 3.12.x 64-bit must be installed on the Windows system.

Check Python:

```bat
python --version
```

To check the Python architecture:

```bat
python -c "import struct; print(struct.calcsize('P') * 8, 'bit')"
```

Expected architecture:

```text
64 bit
```

## 9.2. Preparing the project directory

Extract the project files onto your computer.

Example location:

```text
C:\Users\zZz\Desktop\Turkce_Sesli_Okuyucu
```

## 9.3. Creating a virtual environment

In the project directory:

```bat
python -m venv .venv
```

## 9.4. Activating the virtual environment

```bat
.venv\Scripts\activate
```

## 9.5. Updating pip

```bat
python -m pip install --upgrade pip
```

## 9.6. Installing the main packages

```bat
pip install -r requirements.txt
```

## 9.7. Optional packages

If required:

```bat
pip install -r requirements-optional.txt
```

## 9.8. Package verification

```bat
python -m pip list
```

To verify that the packages are actually installed:

```bat
python -c "import flask; print('Flask:', flask.__version__)"
```

Edge TTS verification:

```bat
python -c "import edge_tts; print('Edge TTS: OK')"
```

Pygame verification:

```bat
python -c "import pygame; print('Pygame:', pygame.version.ver)"
```

---

# ▶️ 10. Running the Application

The recommended startup method on Windows:

```text
baslat.bat
```

When the application starts successfully, its local address is:

```text
http://127.0.0.1:8765
```

The user interface opens by accessing this address through a web browser.

## About the local server

The `127.0.0.1` address represents the computer's own local network interface.

Therefore, the application should be considered configured for access from the local computer by default.

---

# 🧠 11. How Speech Engines Work

Text-to-Speech (TTS) is a technology that converts written text into spoken audio.

In general, the process consists of the following stages:

```mermaid
flowchart TD
    A["Text Input"] --> B["Text Validation"]
    B --> C["Speech Engine Selection"]
    C --> D["Voice Profile Selection"]
    D --> E["Engine Configuration"]
    E --> F["TTS Synthesis"]
    F --> G["Audio File"]
    G --> H["Save to Output Directory"]
    H --> I["Audio Playback or Download"]
```

## 11.1. Text validation

Before speech generation, the application should check whether the text is empty and whether it is usable.

## 11.2. Engine selection

The speech engine selected by the user is determined.

## 11.3. Voice profile selection

A voice profile supported by the selected engine is chosen.

## 11.4. Synthesis

The text is converted into audio data using the method supported by the relevant engine.

## 11.5. Output

The generated audio file is saved in the application's output directory.

---

# 🎚️ 12. Speech Rate Management

Speech rate can be controlled using different technical parameters in different speech engines.

User interface defined for v2.3:

| Feature | Value |
|---|---|
| Minimum rate | 0.50× |
| Maximum rate | 2.00× |
| Increment | 0.05× |
| Default rate | 1.00× |
| Control type | Slider |

Example speech rate values:

```text
0.50×
0.75×
1.00×
1.25×
1.50×
1.75×
2.00×
```

## Speech rate management by engine

### Edge TTS

The Edge TTS speech rate parameter can be applied using a percentage-based value.

Example conversion:

```python
rate = round((speed - 1.0) * 100)
```

Example:

```text
0.50×  → -50%
1.00×  → +0%
1.50×  → +50%
2.00×  → +100%
```

### Piper

The `length_scale` parameter can be used in Piper versions and interfaces that support it.

General conversion approach:

```python
length_scale = 1.0 / speed
```

This conversion should only be used after confirming that the relevant Piper version supports the parameter.

### EMA and Yazgı

Speech rate support should be implemented by examining each engine's own API documentation.

If an engine does not support a speech rate parameter, the user should not be shown a false indication that the speech rate has actually been changed.

---

# 🇹🇷 13. Turkish Character and Unicode Support

Correct processing of Turkish text is one of the most important technical requirements of this project.

Special characters used in Turkish:

```text
Ç ç
Ğ ğ
İ i
I ı
Ö ö
Ş ş
Ü ü
```

## 13.1. UTF-8

The use of UTF-8 encoding for text transmission is an intended requirement.

Particularly in Windows environments, the following should be checked:

- Python standard input/output encoding.
- Environment variables of child processes.
- File reading and writing encodings.
- HTTP requests.
- JSON data transmission.

## 13.2. Piper and Windows encoding

The Windows console code page and UTF-8 text transmission in a Python application are two different subjects.

Changing the console code page does not mean that all Python child processes transmit UTF-8 correctly.

Target configuration for Piper:

```python
import os

env = os.environ.copy()

env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"
```

When text transmission is required in a child process, UTF-8 bytes should be used and output should be explicitly decoded as UTF-8.

This method alone does not guarantee correct phonemization or pronunciation quality.

## 13.3. Turkish test text

The following sentence should be used for character and pronunciation tests:

```text
Çağrı, çiçek, düğün, güzel, ışık, öğretmen, öğrenci,
şarkı, üç küçük çocuk bugün Türkçe konuşuyor.
```

Testing should consist of two separate stages:

1. Checking whether Turkish characters are correctly received by the engine.
2. Listening to the generated audio and verifying its Turkish pronunciation.

---

# 📦 14. Model Management

Model management covers checking the files required for local speech engines to operate.

## Basic operations

- Model installation.
- Model verification.
- Refreshing model statuses.
- Viewing model files.
- Removing models.
- Checking model storage usage.

## Difference between installation and verification

The installation process obtains model files and places them in the appropriate location.

The verification process checks whether existing files and model configurations are usable.

The presence of a model's files alone does not prove that the model operates successfully.

## Model verification approach

Whenever possible, verification operations should:

1. Check model files.
2. Check configuration files.
3. Check required dependencies.
4. Verify that the engine can be started.
5. Perform sample audio generation when appropriate.

---

# 💾 15. Storage and File Management

The project's files are intended to be separated by engine.

## Target storage structure

```text
voices/
│
├── Piper/
│   ├── DFKI/
│   ├── Fahrettin/
│   └── Fettah/
│
├── EMA/
│   └── Cache/
│
├── Yazgi/
│   └── Cache/
│
└── Edge/
```

## Why separate directories?

Keeping engines in separate directories:

- Makes model files easier to locate.
- Prevents caches from becoming mixed together.
- Makes storage usage easier to calculate.
- Makes model removal operations more controlled.
- Simplifies backup and migration operations.

## Preserving old caches

If previous versions used a shared `voices/Cache` directory, the files in that directory should not be deleted directly.

During migration, existing data must be preserved and new engine directories must be created in a controlled manner.

## Difference between Python packages and speech models

Python dependencies:

```text
.venv/Lib/site-packages/
```

Speech models:

```text
voices/
```

Python packages are not speech models. Therefore, their storage structures must remain separate.

---

# 🎨 16. Application Interface

The primary purpose of the interface is to make different speech engines available from a single location.

## 16.1. Interface components

- Text input field.
- Speech engine selection.
- Voice profile selection.
- Speech rate adjustment.
- Speech generation button.
- Model installation button.
- Model verification button.
- Model removal operation.
- Status refresh operation.
- Storage information.
- Operation status and error messages.

## 16.2. Button color standard

Color system defined for v2.3:

| Operation | Color | Usage |
|---|---|---|
| Speak | Blue | Audio generation |
| Download / Install | Green | Installation and acquisition |
| Verify | Turquoise | Verification operations |
| Delete / Remove | Red | Deletion and removal |
| Refresh Status | Gray | Refreshing |
| Open Folder | Purple | File system operations |

This standard makes it easier for users to visually distinguish different operations.

## 16.3. Usability principles

- Unnecessary visual complexity should be avoided.
- Operation buttons should be understandable.
- Errors should be clearly presented to the user.
- Status information should be provided during long-running operations.
- Fake percentages should not be displayed when actual progress information is unavailable.
- The interface should be designed with low resource consumption in mind.

---

# 🔌 17. API and Backend Architecture

Flask provides communication between the frontend and speech engines.

Known API endpoints:

| Endpoint | Function |
|---|---|
| `/api/speak` | Text-to-speech generation |
| `/api/install/<id>` | Model installation |
| `/api/verify` | Model verification |

## 17.1. `/api/speak`

This API endpoint converts text into speech using the selected speech engine.

Expected workflow:

```mermaid
sequenceDiagram
    participant U as User
    participant F as Frontend
    participant B as Flask
    participant T as TTS Engine
    participant O as Output

    U->>F: Text and voice selection
    F->>B: Speech generation request
    B->>B: Input validation
    B->>T: Synthesis request
    T->>B: Audio data
    B->>O: Save file
    B->>F: Operation result
    F->>U: Display result
```

## 17.2. `/api/install/<id>`

Used to start the installation process for a specified model or voice profile.

## 17.3. `/api/verify`

Performs the verification process for an installed model.

## API development standards

The following considerations should be taken into account when developing API endpoints:

- Rejecting invalid inputs.
- Checking missing parameters.
- Reporting errors using appropriate HTTP responses.
- Checking file paths securely.
- Preventing long-running operations from locking the user interface.
- Returning operation results in an understandable format.

**Note:** Exact JSON request fields and response schemas have not been defined here as a fixed contract without verification against the existing source code.

---

# 📝 18. Logging and Error Management

Application log file:

```text
logs/app.log
```

Logging is important for identifying problems that occur during application operation.

## Error types that should be recorded

- Failure to start a speech engine.
- Missing model files.
- Model verification errors.
- Speech synthesis errors.
- File writing errors.
- Invalid API requests.
- Missing dependencies.
- Child process errors.

## Logging principles

- Actual errors should be recorded.
- Error messages should be meaningful.
- Repeated unnecessary requests should not inflate log files.
- Sensitive information should not be written to logs.
- Unexpected errors should not be silently swallowed.

## Example log format

```text
2026-12-02 10:00:00 INFO  Application started
2026-12-02 10:00:05 INFO  TTS engine selected
2026-12-02 10:00:10 INFO  Speech generation started
2026-12-02 10:00:12 INFO  Audio output created
2026-12-02 10:00:15 ERROR Speech generation failed
```

The lines above represent an example log format; they are not actual application output.

---

# ⚡ 19. Performance and Resource Management

Avoiding unnecessary CPU, RAM, and disk usage is an objective during application development.

## Performance objectives

### Reducing unnecessary requests

The frontend should be prevented from sending continuous and unnecessary API requests.

### Model loading management

Model loading operations should not be repeated unnecessarily.

### Console output

Repeated status messages and unnecessary progress output should be reduced.

### Flask access logs

Frequently repeated polling requests should not unnecessarily fill the console.

### Background operations

Long-running installation and audio generation operations should be managed in a controlled manner.

### Memory usage

Unnecessary model copies and unused large data objects should not be kept in memory.

## Performance approach

```text
Fewer unnecessary operations
         +
Controlled model loading
         +
Optimized requests
         +
Simple user interface
         =
More efficient operation
```

---

# 🔐 20. Security and Privacy

The application is designed to run on a local computer.

However, security principles should also be considered in local applications.

## 20.1. Local access

By default, the application should operate through:

```text
127.0.0.1:8765
```

Unless necessary, it should not be started with access open to all network interfaces.

## 20.2. File system security

File paths provided by users should be checked.

The application should not be allowed to delete arbitrary files outside the project directory.

## 20.3. Sensitive information

API keys, personal data, and private access credentials should not be added to the GitHub repository.

## 20.4. GitHub security

The following directories and files should generally not be uploaded to the repository:

- `.venv/`
- `__pycache__/`
- Temporary audio files.
- Large model files.
- Personal log records.
- Private user-specific configurations.

---

# 🧪 21. Testing and Verification

Successfully installing a speech engine does not necessarily mean that audio generation will also work successfully.

For this reason, tests should be divided into different stages.

## 21.1. Python environment test

```bat
python --version
python -m pip list
```

## 21.2. Dependency test

```bat
python -c "import flask, edge_tts, pygame; print('Dependencies OK')"
```

## 21.3. Edge TTS test

Example test:

```python
import asyncio
import edge_tts

async def main():
    text = "Türkçe ses testi."
    voice = "tr-TR-EmelNeural"

    communicate = edge_tts.Communicate(
        text,
        voice
    )

    await communicate.save("test.mp3")

asyncio.run(main())
```

This test checks the creation of a sample audio file through Edge TTS.

## 21.4. Turkish character test

```text
Çağrı, çiçek, düğün, güzel, ışık,
öğretmen, öğrenci, şarkı, üç küçük çocuk
bugün Türkçe konuşuyor.
```

## 21.5. Model verification test

For each local model:

- Model file verification.
- JSON configuration verification.
- Required dependency verification.
- Engine startup verification.
- Sample audio generation.

These operations should be performed.

## 21.6. Interface test

- Voice selection.
- Engine selection.
- Rate control.
- Speech generation.
- Model installation.
- Model verification.
- Model removal.
- Error display.

## 21.7. ZIP integrity test

Before distribution, the ZIP file should be checked for accessibility and file integrity.

---

# 👨‍💻 22. Development and Contributions

Developers who want to contribute to the project are advised to follow the approach below.

1. Obtain the project on a local computer.
2. Create a Python virtual environment.
3. Install the required dependencies.
4. Test the relevant speech engine separately.
5. Keep changes small and controlled.
6. Run regression tests on existing features.
7. Document installation and usage information for new features.

## Code quality

- Use understandable variable names.
- Avoid unnecessary code duplication.
- Keep error handling explicit.
- Use secure paths for file operations.
- Do not mix engine-specific parameters.
- Preserve Turkish character support.

---

# 📌 23. Version History

## v1

The first version of the project.

## v2

An improved version of the application.

## v2.1

An intermediate version containing improvements over the previous release.

## v2.2

The version used as the current development baseline.

Areas addressed as part of previous development work include:

- Flask application structure.
- Speech engine management.
- Model installation and verification operations.
- Storage reporting.
- Error logging.
- Background operation management.
- Reduction of console output.

## v2.3 — Planned Version

Improvements defined for v2.3:

1. Engine-specific directory structure.
2. Addressing Piper UTF-8 and Turkish pronunciation issues.
3. Standardizing button colors.
4. Controlling speech rate with a slider.
5. Performance and console improvements.
6. Improving error logging.
7. Preserving existing features.

**v2.3 should not be considered a released version until these items have been implemented and their verification has been completed.**

---

# 🛣️ 24. Roadmap

## Priority improvements

- [ ] Create model directories specific to each engine.
- [ ] Separate the EMA cache.
- [ ] Separate the Yazgı cache.
- [ ] Improve Piper UTF-8 transmission.
- [ ] Examine Turkish phonemization configuration.
- [ ] Perform actual Turkish audio tests.
- [ ] Standardize button colors.
- [ ] Add a speech rate slider.
- [ ] Check engine-specific speech rate support.
- [ ] Improve performance.
- [ ] Improve error logging.
- [ ] Perform backward compatibility tests.

## Future improvements

- [ ] More Turkish voice profiles.
- [ ] Modular integration for additional TTS engines.
- [ ] More detailed storage reporting.
- [ ] Advanced model management.
- [ ] Audio file format options.
- [ ] Audio history management.
- [ ] Advanced voice preview.
- [ ] More comprehensive automated testing infrastructure.
- [ ] Engine-specific performance reports.

These items are development proposals; they do not mean that the features have already been completed in the current version.

---

# ⚠️ 25. Known Limitations

## Local model requirements

Local engines such as Piper, EMA, and Yazgı may require their own models and necessary dependencies.

## Internet requirements

Microsoft Edge TTS operates online.

## Turkish pronunciation

Correct UTF-8 character transmission does not mean that every speech model will produce perfect Turkish pronunciation.

## Speech rate differences between engines

Each speech engine may have different rate parameters and operating methods.

## Hardware requirements

Local speech synthesis performance depends on the size of the model being used and the computer's hardware.

## Model licenses

The licenses, distribution conditions, and usage rights of the speech models must be examined separately.

---

# ⚖️ 26. License and Third-Party Components

This project may use different open-source and third-party software components.

Example components:

- Python
- Flask
- Piper
- Edge TTS
- Pygame
- EMA
- Yazgı

The license and terms of use of each component should be checked through its official sources.

Speech model licenses may differ from the licenses of the Python packages used to run them.

Therefore:

- Model file licenses should be checked.
- Commercial usage conditions for voices should be examined.
- Third-party software notices should be preserved.
- Models with unknown license information should not be redistributed.

**The final license of the project must be determined separately by the repository owner.**

---

# ℹ️ 27. Project Information

| Field | Information |
|---|---|
| Project name | Turkish Text-to-Speech Reader |
| Project type | Text-to-Speech application |
| Main programming language | Python |
| Backend | Flask |
| Frontend | HTML / CSS / JavaScript |
| Local engines | Piper / EMA / Yazgı |
| Online engine | Microsoft Edge TTS |
| Target platform | Windows |
| Python architecture | 64-bit |
| Local server | `127.0.0.1:8765` |
| Current development baseline | v2.2 |
| Planned development | v2.3 |

---

<div align="center">

## 🔊 Turkish Text-to-Speech Reader

**From text to speech, multi-engine management through a single interface.**

<p>
  <sub>A Python-based local speech synthesis and model management project.</sub>
</p>

</div>
