# TURKISH TEXT-TO-SPEECH READER

A Multi-Engine Turkish Text-to-Speech Platform for Windows

Multi-Engine • Local and Online • Turkish Language Support • Web-Based Interface

======================================================================

## PROJECT OVERVIEW

Turkish Text-to-Speech Reader is a Windows-based text-to-speech application designed to convert written text into spoken audio using multiple speech synthesis engines.

The project brings different speech technologies together under a single application. It provides a local web-based interface through which users can select an available voice engine, enter text, generate speech, and listen to the resulting audio.

The primary objective is to provide a flexible Turkish text-to-speech environment that supports both locally operated speech engines and online speech services.

The application is designed with modularity, maintainability, and resource management in mind.

### Main Features

- Multiple text-to-speech engines.
- Turkish language and character support.
- Local and online speech synthesis.
- Browser-based user interface.
- Local Flask server.
- Voice engine organization.
- Optional engine dependencies.
- Voice installation and verification infrastructure.
- Audio generation and playback.
- Adjustable speech speed.
- Centralized logging.
- Windows batch-file startup.
- Python virtual environment support.
- Modular architecture for future engine integration.

### Supported Speech Engines

The project includes the following engine families:

1. Piper
2. EMA
3. Yazgı
4. Microsoft Edge TTS

### Piper Voice Profiles

The Piper directory is organized into individual voice profiles:

- DFKI
- Fahrettin
- Fettah

### Microsoft Edge TTS Voices

The Turkish neural voices used for testing include:

- tr-TR-EmelNeural
- tr-TR-AhmetNeural

The availability and behavior of individual voices depend on the corresponding engine and its installed resources.

======================================================================

## TABLE OF CONTENTS

1. Project Overview
2. Project Objectives
3. Main Features
4. Supported Speech Engines
5. Voice Engine Architecture
6. Application Architecture
7. Project Directory Structure
8. Technologies and Dependencies
9. System Requirements
10. Installation
11. Starting the Application
12. Web Interface
13. Speech Generation Workflow
14. Speech Speed Control
15. Turkish Language and Unicode Support
16. Engine-Specific Information
17. Voice Installation and Verification
18. API Structure
19. Logging and Diagnostics
20. Configuration and Environment
21. Performance Considerations
22. Security Considerations
23. Troubleshooting
24. Testing and Validation
25. Version History
26. Roadmap
27. License and Credits

======================================================================

## 1. PROJECT OVERVIEW

Turkish Text-to-Speech Reader is a multi-engine speech synthesis application developed primarily for Windows systems.

Instead of depending on a single speech synthesis provider, the application provides an architecture in which different engines can coexist.

This approach offers several advantages:

- Users are not restricted to one speech synthesis technology.
- Local engines can operate without depending on an online speech service, provided their required models and dependencies are installed.
- Online engines can provide access to neural voices without requiring the user to maintain large local speech models.
- Additional engines can be integrated without redesigning the entire application.
- Engine-specific dependencies can be separated from the application's essential dependencies.

The application uses Python for its backend and Flask to provide a local HTTP interface.

Users access the application through a web browser.

Default local address:

http://127.0.0.1:8765

The application is intended to run locally on the user's computer.

It is not designed to require a publicly accessible web server.

======================================================================

## 2. PROJECT OBJECTIVES

The project is based on the following development objectives.

### 2.1. Multiple Engine Support

Different speech synthesis technologies have different strengths, limitations, installation requirements, and voice characteristics.

The application aims to make these technologies accessible through a common interface.

### 2.2. Turkish Language Support

Turkish pronunciation requires correct handling of language-specific characters and phonetic rules.

The application aims to preserve Turkish text correctly throughout the complete speech generation process.

Important Turkish characters include:

Ç ç
Ğ ğ
İ i
I ı
Ö ö
Ş ş
Ü ü

### 2.3. Local and Online Operation

The project combines local speech synthesis engines with an online speech synthesis option.

Local engines can reduce dependence on external services.

Online engines can provide additional voices and speech quality options.

### 2.4. Modular Development

Each engine should be treated as an independent component.

Engine-specific functionality should not unnecessarily affect other engines.

This makes it easier to:

- Add new engines.
- Update existing engines.
- Replace individual components.
- Manage engine-specific dependencies.
- Diagnose engine-specific errors.

### 2.5. Resource Management

Speech synthesis can consume significant CPU, RAM, and storage resources.

The application should avoid unnecessary background operations and excessive resource usage.

Performance should be considered during both backend and interface development.

### 2.6. Maintainability

The project should remain understandable and manageable as additional engines, voices, and features are introduced.

Clear directory organization, centralized logging, and consistent naming conventions are important parts of this objective.

======================================================================

## 3. MAIN FEATURES

### 3.1. Multi-Engine Architecture

The application supports several speech synthesis technologies through a unified application structure.

Supported engine families:

- Piper
- EMA
- Yazgı
- Microsoft Edge TTS

### 3.2. Turkish Voice Selection

The application is designed to organize Turkish voices by their corresponding engine and voice profile.

The actual available voice list depends on the installed models and engine resources.

### 3.3. Local Web Interface

The user interface is accessed through a web browser.

Default address:

http://127.0.0.1:8765

The browser communicates with the local Flask backend.

### 3.4. Audio Generation

The application converts the supplied text into audio through the selected speech synthesis engine.

The generated audio can then be played through the application's playback interface.

### 3.5. Speech Speed Control

The application includes a speech speed control concept.

The intended speed range for the v2.3 interface is:

Minimum: 0.50x
Maximum: 2.00x
Increment: 0.05x
Default: 1.00x

Actual speed behavior depends on the capabilities of the selected engine.

### 3.6. Voice Installation Infrastructure

The application includes an installation endpoint structure for voice resources.

The objective is to make voice installation and verification manageable from the application.

### 3.7. Voice Verification

The application includes a verification endpoint structure.

Verification should distinguish between:

- Installed resources.
- Missing resources.
- Incomplete installations.
- Invalid or inaccessible files.
- Engine initialization errors.

### 3.8. Logging

Application diagnostics are organized under the logs directory.

Main log file:

logs/app.log

### 3.9. Windows Startup Support

The project includes a Windows batch file for application startup.

Main startup file:

baslat.bat

### 3.10. Optional Dependencies

The project separates essential application dependencies from optional engine-related dependencies.

This helps avoid installing unnecessary packages when they are not required.

======================================================================

## 4. SUPPORTED SPEECH ENGINES

The application is designed to work with multiple speech synthesis technologies.

Each engine has its own installation requirements and operational characteristics.

### 4.1. Piper

Piper is a local neural text-to-speech engine.

It uses voice models stored on the local computer.

Advantages:

- Local speech synthesis.
- No continuous internet connection required for normal synthesis after installation.
- Independent voice model files.
- Suitable for offline operation.
- Voice resources can be organized by profile.

The project organizes Piper voice resources into separate directories.

Current voice profile organization:

- DFKI
- Fahrettin
- Fettah

Piper models and their configuration files must be compatible with the installed Piper runtime.

The exact model format and runtime requirements depend on the selected Piper implementation.

### 4.2. EMA

EMA is included as a separate speech engine family.

Its resources are organized independently from Piper.

The EMA directory is intended to contain:

- Model resources.
- Cache files.
- Engine-specific supporting files.

The exact runtime behavior, model requirements, and available configuration parameters depend on the EMA implementation integrated into the project.

### 4.3. Yazgı

Yazgı is included as another independent speech engine family.

Its resources are organized separately.

The directory structure provides dedicated locations for:

- Model resources.
- Cache files.
- Engine-specific files.

The actual supported voices and synthesis parameters depend on the installed Yazgı implementation.

### 4.4. Microsoft Edge TTS

Microsoft Edge TTS provides online neural speech synthesis.

The project uses the edge-tts Python package.

Turkish voice examples:

- tr-TR-EmelNeural
- tr-TR-AhmetNeural

Advantages:

- Neural speech synthesis.
- Turkish voice availability.
- No local neural voice model installation required.
- Voice selection through the service's available voice identifiers.

Limitations:

- Requires an internet connection.
- Depends on the availability of the online service.
- Does not provide the same offline capabilities as local engines.

Edge TTS should be treated as an online service rather than a locally installed voice model.

======================================================================

## 5. VOICE ENGINE ARCHITECTURE

The project uses separate directories for different engine families.

The purpose of this organization is to prevent unrelated voice resources from being mixed together.

### 5.1. Piper Directory

voices/Piper/

The Piper directory contains individual voice profile directories.

Example:

voices/Piper/DFKI/
voices/Piper/Fahrettin/
voices/Piper/Fettah/

Each profile should contain the files required by its corresponding voice model.

Depending on the model, these may include:

- Model files.
- Model configuration files.
- Supporting metadata.

The exact filenames depend on the selected model.

### 5.2. EMA Directory

voices/EMA/

The EMA directory provides dedicated locations for model resources and cache data.

Main subdirectories:

voices/EMA/Cache/
voices/EMA/Model/

### 5.3. Yazgı Directory

voices/Yazgi/

The Yazgı directory follows a similar organizational approach.

Main subdirectories:

voices/Yazgi/Cache/
voices/Yazgi/Model/

### 5.4. Edge TTS Directory

voices/Edge/

Edge TTS does not require a local neural voice model in the same way as Piper.

The directory can contain documentation and engine-specific supporting information.

Example:

voices/Edge/README.txt

### 5.5. Separation of Engine Resources

The directory structure is intended to provide:

- Clear resource ownership.
- Easier troubleshooting.
- Independent engine updates.
- Better separation of model files.
- More predictable installation procedures.

A model belonging to one engine should not be placed inside another engine's directory.

======================================================================

## 6. APPLICATION ARCHITECTURE

The application uses a local client-server architecture.

The browser provides the user interface.

The Python backend manages application logic, engine selection, synthesis requests, and audio generation.

Flask provides the local HTTP server.

### 6.1. High-Level Architecture

The following diagram illustrates the intended application structure.

+------------------------------------------------------+
|                    USER                              |
+------------------------------------------------------+
                         |
                         |
                         v
+------------------------------------------------------+
|                 WEB BROWSER                          |
|                                                      |
|  - Text Input                                        |
|  - Engine Selection                                  |
|  - Voice Selection                                   |
|  - Speech Speed                                      |
|  - Audio Playback                                    |
+------------------------------------------------------+
                         |
                         |
                         v
+------------------------------------------------------+
|                 FLASK BACKEND                        |
|                                                      |
|  - HTTP Request Handling                             |
|  - Application Logic                                 |
|  - Engine Selection                                  |
|  - Voice Management                                  |
|  - Audio Generation                                  |
|  - Error Handling                                    |
+------------------------------------------------------+
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
       +---------+  +---------+  +---------+
       | PIPER   |  | EMA     |  | YAZGI   |
       +---------+  +---------+  +---------+
             |
             |
             v
       +----------------+
       | EDGE TTS       |
       | ONLINE SERVICE |
       +----------------+
                         |
                         v
+------------------------------------------------------+
|                 AUDIO OUTPUT                         |
|                                                      |
|  - Generated Audio                                  |
|  - Playback                                          |
|  - Output Management                                |
+------------------------------------------------------+

The diagram represents the logical architecture. The actual execution path depends on the selected engine.

### 6.2. Speech Generation Sequence

A typical speech generation request follows this logical sequence:

1. The user enters text into the browser interface.
2. The user selects a speech engine.
3. The user selects an available voice.
4. The user optionally changes the speech speed.
5. The browser sends the request to the Flask backend.
6. The backend validates the supplied data.
7. The backend identifies the selected engine.
8. The engine receives the text and applicable parameters.
9. The engine generates audio.
10. The backend handles the generated audio.
11. The browser receives the resulting audio information.
12. The user plays the generated audio.

### 6.3. Engine Independence

Each engine should have its own initialization and execution logic.

A failure in one engine should not automatically prevent unrelated engines from operating.

For example, an unavailable Piper model should not prevent Edge TTS from working.

======================================================================

## 7. PROJECT DIRECTORY STRUCTURE

The following structure describes the intended organization of the project.

Turkce_Sesli_Okuyucu/
|
+-- main.py
|
+-- baslat.bat
|
+-- requirements.txt
|
+-- requirements-optional.txt
|
+-- README.md
|
+-- LICENSE
|
+-- .gitignore
|
+-- .venv/
|
+-- voices/
|   |
|   +-- Piper/
|   |   |
|   |   +-- DFKI/
|   |   |
|   |   +-- Fahrettin/
|   |   |
|   |   +-- Fettah/
|   |
|   +-- EMA/
|   |   |
|   |   +-- Cache/
|   |   |
|   |   +-- Model/
|   |
|   +-- Yazgi/
|   |   |
|   |   +-- Cache/
|   |   |
|   |   +-- Model/
|   |
|   +-- Edge/
|       |
|       +-- README.txt
|
+-- outputs/
|   |
|   +-- .keep
|
+-- logs/
    |
    +-- app.log

### 7.1. Main Application Files

main.py

The main Python application entry point.

It is responsible for starting the application and coordinating the relevant backend components.

baslat.bat

The Windows startup script.

requirements.txt

The primary Python dependency list.

requirements-optional.txt

The optional dependency list for additional functionality and engine integrations.

README.md

The project documentation.

LICENSE

The project license file, if a license has been selected and added.

.gitignore

Defines files and directories that should not be included in Git commits.

### 7.2. Virtual Environment

.venv/

The local Python virtual environment.

It contains the Python packages installed for this project.

The virtual environment should not be committed to the Git repository.

### 7.3. Voice Resources

voices/

The main directory for speech engine resources.

Each engine has its own subdirectory.

### 7.4. Output Directory

outputs/

The intended location for generated audio files or other output resources.

The actual output behavior depends on the application's implementation.

### 7.5. Log Directory

logs/

Contains application log files.

Main log:

logs/app.log

======================================================================

## 8. TECHNOLOGIES AND DEPENDENCIES

The project uses Python and several supporting technologies.

### 8.1. Main Technologies

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Flask | Local web server and backend |
| edge-tts | Online speech synthesis |
| Piper | Local speech synthesis |
| EMA | Speech engine integration |
| Yazgı | Speech engine integration |
| Pygame | Audio-related functionality |
| HTML | Web interface structure |
| CSS | Interface styling |
| JavaScript | Browser-side interaction |

### 8.2. Verified Development Environment

The following versions were reported during project setup and testing.

| Component | Version |
|-----------|---------|
| Python | 3.12.7 |
| Flask | 3.1.3 |
| edge-tts | 7.4.2 |
| Pygame | 2.6.1 |

These are recorded development environment versions, not a guarantee that every future release will use the same versions.

### 8.3. Main Python Dependencies

The primary dependency file is:

requirements.txt

The project has used the following package requirements:

Flask>=3.0,<4
edge-tts>=7.0

Additional packages may be required depending on the selected engine and the actual application implementation.

### 8.4. Optional Dependencies

Optional engine-specific packages should be maintained separately where practical.

The optional dependency file is:

requirements-optional.txt

This separation helps keep the basic installation smaller and avoids forcing users to install packages for engines they do not use.

======================================================================

## 9. SYSTEM REQUIREMENTS

### 9.1. Operating System

The project is designed primarily for Windows.

Windows 10 and Windows 11 are the intended operating system environments.

Other operating systems may require changes to the startup scripts and environment configuration.

### 9.2. Python

Python 3.12.x 64-bit is the target development environment.

The tested Python version is:

Python 3.12.7

Check the installed Python version:

python --version

### 9.3. Check Python Architecture

The application environment should use 64-bit Python.

Run:

python -c "import struct; print(struct.calcsize('P') * 8, 'bit')"

Expected output:

64 bit

### 9.4. Internet Connection

An internet connection is required for:

- Installing Python packages.
- Downloading required voice models.
- Using Microsoft Edge TTS.
- Accessing online resources required by an engine.

Local engines can operate without an internet connection after all required resources have been installed.

### 9.5. Storage

Required storage depends on the number and size of installed voice models.

Local neural speech models may require considerably more disk space than the basic Python application.

### 9.6. Memory and Processor

Actual resource requirements depend on:

- The selected speech engine.
- Model size.
- Text length.
- Audio generation settings.
- Number of simultaneous operations.
- Available system memory.
- Processor performance.

No universal minimum RAM or CPU requirement is specified for every supported engine.

======================================================================

## 10. INSTALLATION

This section describes the general Windows installation procedure.

### 10.1. Install Python

Install Python 3.12.x 64-bit.

During installation, enable the option that adds Python to the system PATH when available.

After installation, open Command Prompt.

Check:

python --version

Expected version format:

Python 3.12.x

### 10.2. Open the Project Directory

Open Command Prompt in the project directory.

Example:

cd /d "C:\Users\YourUser\Desktop\Turkce_Sesli_Okuyucu"

Replace the example path with the actual project directory.

### 10.3. Create a Virtual Environment

Run:

python -m venv .venv

This creates a separate Python environment for the project.

### 10.4. Activate the Virtual Environment

Run:

.venv\Scripts\activate

After successful activation, the command prompt should display the environment name.

Example:

(.venv)

### 10.5. Upgrade pip

Run:

python -m pip install --upgrade pip

### 10.6. Install Main Dependencies

Run:

pip install -r requirements.txt

This installs the packages listed in the main dependency file.

### 10.7. Install Optional Dependencies

If the optional dependency file is available and the additional packages are required, run:

pip install -r requirements-optional.txt

Optional dependencies should only be installed when required by the corresponding functionality.

### 10.8. Verify Flask

Run:

python -c "import flask; print('Flask:', flask.__version__)"

### 10.9. Verify Edge TTS

Run:

python -c "import edge_tts; print('Edge TTS installation successful')"

### 10.10. Verify Pygame

Run:

python -c "import pygame; print('Pygame:', pygame.version.ver)"

A package verification command should only be used after the corresponding package has been installed.

======================================================================

## 11. STARTING THE APPLICATION

The project includes a Windows startup script:

baslat.bat

The intended startup procedure is:

1. Open the project directory.
2. Run baslat.bat.
3. Allow the startup script to activate the virtual environment.
4. Allow the application to check or load its required components.
5. Wait for the local Flask server to start.
6. Open the application in a browser.

Default address:

http://127.0.0.1:8765

### 11.1. Manual Startup

If manual startup is required, open Command Prompt in the project directory.

Activate the environment:

.venv\Scripts\activate

Start the application:

python main.py

The exact startup behavior depends on the current main.py implementation.

### 11.2. Local Server Address

The default application address is:

http://127.0.0.1:8765

The address 127.0.0.1 refers to the local computer.

It is not equivalent to exposing the application to every device on the network.

### 11.3. Stopping the Application

The application can normally be stopped from its terminal window.

Press:

CTRL + C

This sends an interrupt signal to the running process.

======================================================================

## 12. WEB INTERFACE

The application provides a browser-based interface.

The interface is intended to provide access to the speech synthesis functionality without requiring users to interact directly with Python commands.

### 12.1. Text Input

The user enters the text that should be converted into speech.

The text should be preserved correctly during transmission to the backend.

### 12.2. Engine Selection

The user selects the desired speech synthesis engine.

Available engines depend on their installation and initialization status.

### 12.3. Voice Selection

The available voices depend on the selected engine.

A voice should only be presented as available when the corresponding engine and required voice resources can be used.

### 12.4. Speech Speed

The interface provides a speech speed control.

The intended v2.3 speed range is:

0.50x–2.00x

The default speed is:

1.00x

### 12.5. Audio Playback

After successful synthesis, the resulting audio should be made available to the browser for playback.

Playback compatibility depends on the generated audio format and the browser.

### 12.6. Engine Availability

An engine may be unavailable for several reasons:

- Missing model files.
- Missing dependencies.
- Invalid model configuration.
- Failed initialization.
- Missing external resources.
- Network connectivity problems for online engines.

The interface should distinguish unavailable engines from engines that are ready to use.

======================================================================

## 13. SPEECH GENERATION WORKFLOW

Speech generation is the central operation of the application.

The workflow should be consistent regardless of the selected engine.

### 13.1. Input Validation

Before synthesis begins, the backend should validate the incoming request.

Possible validation checks include:

- Text is not empty.
- The selected engine is valid.
- The selected voice exists.
- The requested speed is within the accepted range.
- The request contains the expected data types.

### 13.2. Engine Selection

The backend identifies the requested engine and routes the synthesis request to the corresponding implementation.

### 13.3. Voice Validation

The selected voice must be available to the selected engine.

A voice identifier belonging to one engine should not be passed to another engine unless explicitly supported.

### 13.4. Text Processing

The text should be preserved during processing.

Particular attention should be paid to:

- Turkish characters.
- UTF-8 encoding.
- Punctuation.
- Whitespace.
- Line breaks.
- Special characters.

### 13.5. Audio Generation

The selected engine performs speech synthesis.

The resulting audio should be handled according to the engine's output format.

### 13.6. Output Handling

Generated audio should be returned or made available to the frontend through the application's output mechanism.

Temporary files should be managed carefully.

### 13.7. Error Handling

The application should provide meaningful error information when synthesis fails.

Examples:

- Selected engine is unavailable.
- Voice model is missing.
- Text is invalid.
- Synthesis process failed.
- Network request failed.
- Audio output could not be created.

Sensitive internal information should not be exposed through user-facing error messages.

======================================================================

## 14. SPEECH SPEED CONTROL

Speech speed is an important part of the application's user experience.

Different engines implement speed adjustments differently.

Therefore, a common speed value should be translated into the appropriate engine-specific parameter.

### 14.1. Intended Speed Range

The v2.3 interface target is:

Minimum speed: 0.50x
Maximum speed: 2.00x
Increment: 0.05x
Default speed: 1.00x

The value 1.00x represents normal speed.

Values below 1.00x represent slower speech.

Values above 1.00x represent faster speech.

### 14.2. Microsoft Edge TTS

Edge TTS supports rate adjustments through its rate parameter.

A possible conversion from the application's speed multiplier is:

rate = round((speed - 1.0) * 100)

Examples:

| Application Speed | Edge TTS Rate |
|-------------------|---------------|
| 0.50x | -50% |
| 0.75x | -25% |
| 1.00x | +0% |
| 1.25x | +25% |
| 1.50x | +50% |
| 2.00x | +100% |

The final value must be formatted according to the edge-tts API requirements.

### 14.3. Piper

Piper implementations may expose a length_scale parameter.

When supported, the theoretical conversion is:

length_scale = 1.0 / speed

Examples:

| Application Speed | Length Scale |
|-------------------|--------------|
| 0.50x | 2.000 |
| 0.75x | 1.333 |
| 1.00x | 1.000 |
| 1.25x | 0.800 |
| 1.50x | 0.667 |
| 2.00x | 0.500 |

A lower length_scale generally results in faster speech.

This conversion must only be used when the selected Piper runtime actually supports the parameter.

### 14.4. EMA and Yazgı

The exact speed parameter for EMA and Yazgı depends on their respective APIs and implementations.

A generic speed multiplier must not be passed to an engine without verifying that the engine supports it.

### 14.5. Speed Consistency

The purpose of a shared speed control is to provide a consistent user experience.

However, identical numerical values do not necessarily produce identical speech timing across different engines.

The actual speed and audio quality should be tested separately for each engine.

======================================================================

## 15. TURKISH LANGUAGE AND UNICODE SUPPORT

Correct Turkish language handling is one of the most important requirements of this project.

Turkish contains characters that are not part of the basic English alphabet.

These characters must be preserved throughout the complete text processing and speech synthesis pipeline.

### 15.1. Turkish Alphabet Characters

The following characters require particular attention:

Ç ç
Ğ ğ
İ i
I ı
Ö ö
Ş ş
Ü ü

### 15.2. UTF-8 Encoding

The application should use UTF-8 for text processing and data exchange wherever applicable.

UTF-8 helps preserve Turkish characters between:

- Browser input.
- JavaScript.
- HTTP requests.
- Python strings.
- JSON data.
- Text processing.
- Engine input.

### 15.3. Windows Command Prompt Encoding

Windows Command Prompt may display characters incorrectly depending on its active code page and the environment.

This does not necessarily mean that the underlying text or speech engine is receiving incorrect data.

For Python UTF-8 output, the following environment variables can be used:

PYTHONIOENCODING=utf-8
PYTHONUTF8=1

A UTF-8 command prompt code page can also be selected with:

chcp 65001

The behavior of individual terminals may differ.

### 15.4. Encoding and Pronunciation Are Different Problems

Correct UTF-8 encoding does not automatically guarantee correct Turkish pronunciation.

There are two separate issues:

1. Text encoding.
2. Language-specific pronunciation and phonemization.

A text can be transferred correctly while still being pronounced incorrectly by a model that does not properly support Turkish.

### 15.5. Piper Turkish Pronunciation

Piper voice models depend on their training data, model configuration, phonemization system, and language support.

Incorrect pronunciation of Turkish characters may result from:

- A model not trained for Turkish.
- An incompatible phonemizer.
- Incorrect language configuration.
- Incorrect eSpeak-NG language support.
- A mismatch between the model and runtime.
- Incorrect text preprocessing.

Changing the Windows command prompt encoding alone cannot fix an incorrect phonemization configuration.

### 15.6. Turkish Character Test Text

The following text can be used to test Turkish character handling:

Çalışma, güçlü Türkçe ses desteği için hazırlanmıştır.

Işık, ılık, ışın, iz, İzmir ve İstanbul.

Şu çocuğun söylediği sözleri doğru şekilde okuyabiliyor musun?

Öğretmen, öğrencilerine Türkçe karakterlerin önemini açıkladı.

Güneş doğduğunda gökyüzü güzel bir renge büründü.

### 15.7. Engine-Specific Language Validation

Each engine should be tested independently.

A successful synthesis operation does not necessarily prove that Turkish pronunciation is correct.

The test should include:

- Turkish-specific characters.
- Words containing dotted and dotless I.
- Words containing Ş and Ğ.
- Long sentences.
- Punctuation.
- Numbers.
- Abbreviations.

======================================================================

## 16. ENGINE-SPECIFIC INFORMATION

### 16.1. Piper

Piper is a local speech synthesis engine.

Its operation depends on the installed runtime and voice model.

Important considerations:

- The model must be compatible with the runtime.
- Model configuration files must be available.
- Language and phonemization settings must match the model.
- Required supporting libraries must be installed.
- The selected model must support the desired language.

Turkish pronunciation must be validated using actual Turkish test sentences.

### 16.2. EMA

EMA is maintained as a separate engine integration.

Its model files and cache resources are organized under:

voices/EMA/

Model directory:

voices/EMA/Model/

Cache directory:

voices/EMA/Cache/

The actual runtime and model-loading requirements depend on the integrated implementation.

### 16.3. Yazgı

Yazgı is maintained as an independent engine integration.

Its resources are organized under:

voices/Yazgi/

Model directory:

voices/Yazgi/Model/

Cache directory:

voices/Yazgi/Cache/

The engine's supported parameters must be verified against its actual implementation.

### 16.4. Microsoft Edge TTS

The Edge TTS integration uses the edge-tts Python package.

Example Turkish voice identifiers:

tr-TR-EmelNeural
tr-TR-AhmetNeural

The service requires an internet connection.

The availability of individual voices may change over time.

### 16.5. Engine Compatibility

Different engines may produce different audio formats and expose different configuration parameters.

The application should normalize these differences at the backend level where practical.

Engine-specific functionality should remain isolated.

======================================================================

## 17. VOICE INSTALLATION AND VERIFICATION

The project includes an API structure for managing voice installation and verification.

The relevant endpoint patterns are:

/api/install/<id>

/api/verify

These endpoint names describe the available API structure.

The exact HTTP methods, request schemas, response fields, and installation behavior must be taken from the actual application implementation.

### 17.1. Voice Installation

The intended installation process should:

1. Identify the selected voice.
2. Check whether the required resources already exist.
3. Obtain the necessary files when installation is required.
4. Validate downloaded or copied resources.
5. Place files in the correct engine directory.
6. Verify that the engine can access the resources.
7. Report the installation result.

### 17.2. Voice Verification

Verification should check the availability of the required resources.

Possible checks include:

- Directory existence.
- Required model file existence.
- Configuration file existence.
- File accessibility.
- Model compatibility.
- Engine initialization.

### 17.3. Installation States

A useful installation system should distinguish between:

- Not installed.
- Downloading.
- Installing.
- Installed.
- Verification required.
- Installation failed.
- Resource unavailable.

These states should be based on actual installation results rather than assumptions.

### 17.4. Resource Integrity

Downloading a file successfully does not necessarily mean that the voice is ready to use.

The application should verify that the required files are complete and accessible.

### 17.5. Safe Installation

Installation paths should be validated.

User-supplied identifiers must not be allowed to create arbitrary filesystem paths.

======================================================================

## 18. API STRUCTURE

The application uses Flask to expose local HTTP endpoints.

The following endpoint patterns are part of the project's documented API structure.

### 18.1. Speech Generation

Endpoint:

/api/speak

Purpose:

Receives a speech generation request from the browser interface.

The request is expected to contain the information required to identify the text, engine, voice, and applicable synthesis settings.

The exact request method and JSON schema must be verified against the actual backend implementation.

### 18.2. Voice Installation

Endpoint:

/api/install/<id>

Purpose:

Provides an endpoint for requesting installation of a selected voice resource.

The exact accepted identifier and installation behavior depend on the backend implementation.

### 18.3. Voice Verification

Endpoint:

/api/verify

Purpose:

Provides an endpoint for checking voice or engine resource availability.

The exact verification scope depends on the backend implementation.

### 18.4. Illustrative Request Structure

The following is an illustrative example of the type of information a speech request may contain.

It is not a guaranteed implementation schema.

{
    "text": "Merhaba, Türkçe ses testi.",
    "engine": "edge",
    "voice": "tr-TR-EmelNeural",
    "speed": 1.0
}

The actual field names and accepted values must match the current application code.

### 18.5. Illustrative Response Structure

The following example is for documentation purposes only.

{
    "success": true,
    "message": "Speech generation completed."
}

The actual response format may differ.

### 18.6. API Validation

The backend should validate:

- Required fields.
- Data types.
- Engine identifiers.
- Voice identifiers.
- Speed values.
- Text length.
- File paths.
- Resource availability.

### 18.7. API Error Handling

API errors should provide useful information without exposing sensitive internal details.

A failed synthesis request should not leave the application in an undefined state.

======================================================================

## 19. LOGGING AND DIAGNOSTICS

Logging is important for identifying problems during installation, startup, and speech generation.

The project uses a dedicated log directory.

Main log file:

logs/app.log

### 19.1. Log Directory

logs/

### 19.2. Main Application Log

logs/app.log

The log file is intended to contain application events and diagnostic information.

### 19.3. Useful Log Information

Depending on the implementation, logs may include:

- Application startup.
- Flask server initialization.
- Engine initialization.
- Voice availability checks.
- Installation operations.
- Speech generation requests.
- Synthesis failures.
- File access errors.
- Dependency errors.
- Network errors.

### 19.4. Logging Levels

A structured logging system may use the following levels:

DEBUG
INFO
WARNING
ERROR
CRITICAL

DEBUG should be used for detailed diagnostic information.

INFO should be used for normal application events.

WARNING should identify potentially problematic conditions.

ERROR should identify failed operations.

CRITICAL should identify failures that prevent the application from operating correctly.

### 19.5. Sensitive Information

Logs should not contain:

- Passwords.
- API keys.
- Authentication tokens.
- Private user information.
- Unnecessary sensitive text content.

### 19.6. Log Management

Log files should not grow indefinitely.

A future implementation may use log rotation and retention limits.

======================================================================

## 20. CONFIGURATION AND ENVIRONMENT

The application uses a dedicated Python virtual environment.

This helps separate project dependencies from globally installed Python packages.

### 20.1. Virtual Environment

Directory:

.venv/

The environment should be activated before running manual Python commands related to the project.

### 20.2. Python Environment Variables

The following variables may be useful when UTF-8 command-line output is required:

PYTHONIOENCODING=utf-8
PYTHONUTF8=1

These settings are especially relevant when Turkish characters are displayed in Windows terminals.

### 20.3. Local Server Configuration

The intended default local address is:

127.0.0.1

The intended port is:

8765

The actual host and port should be confirmed in the current application configuration.

### 20.4. Dependency Management

Dependencies should be declared in the appropriate requirements file.

Main dependencies:

requirements.txt

Optional dependencies:

requirements-optional.txt

### 20.5. Model Configuration

Voice model configuration should remain with the corresponding engine resources.

A model configuration should not be assumed to be compatible with another engine.

======================================================================

## 21. PERFORMANCE CONSIDERATIONS

The project supports multiple speech synthesis technologies, but their resource consumption can differ significantly.

Performance should be evaluated independently for each engine.

### 21.1. Local Speech Synthesis

Local engines use the computer's available resources.

Their performance depends on:

- CPU performance.
- Available RAM.
- Model size.
- Runtime implementation.
- Audio settings.
- Text length.

### 21.2. Online Speech Synthesis

Online engines may use fewer local resources for neural inference because the synthesis is performed by the remote service.

However, they depend on:

- Network connectivity.
- Service availability.
- Request processing time.
- Audio transfer time.

### 21.3. Memory Management

The application should avoid loading unnecessary models simultaneously.

Where possible, engine resources should be initialized only when needed.

Unused resources may be released when appropriate.

### 21.4. Background Operations

Unnecessary background tasks should be avoided.

The application should not repeatedly scan large model directories without a clear reason.

### 21.5. Cache Management

Engine cache directories should be managed according to the requirements of each engine.

Cache files should not be deleted blindly if the corresponding engine depends on them.

### 21.6. Audio Generation

Long text can require more processing time and memory.

The application should handle long-running synthesis operations without freezing the browser interface.

### 21.7. Performance Testing

Performance testing should consider:

- Application startup time.
- Engine initialization time.
- Model loading time.
- Speech generation time.
- Memory usage.
- CPU usage.
- Audio playback reliability.

No universal performance figures are claimed because the results depend on the hardware and selected engine.

======================================================================

## 22. SECURITY CONSIDERATIONS

The application is intended to operate locally.

Security remains important even when an application is used on a single computer.

### 22.1. Localhost Binding

The intended server address is:

127.0.0.1

Binding the application to localhost limits access to the local computer under normal network configurations.

The application should not be exposed to external network interfaces unnecessarily.

### 22.2. File Path Validation

File paths received through API requests must be validated.

The application should prevent directory traversal and arbitrary file access.

### 22.3. User Input Validation

Text and other request parameters should be validated before processing.

### 22.4. Dependency Security

Python dependencies should be installed from trusted package sources.

Dependencies should be reviewed and updated when necessary.

### 22.5. Download Validation

Downloaded voice models should be checked before being used.

Where reliable checksums are available, they should be used to verify file integrity.

### 22.6. Git Repository Security

The repository should not contain:

- Passwords.
- API keys.
- Private tokens.
- Personal credentials.
- Private configuration files.
- Unnecessary temporary files.

### 22.7. Local Service Exposure

Changing the Flask server binding from 127.0.0.1 to 0.0.0.0 can expose the application to other devices on the network.

This should not be done unless network access is intentionally required and appropriate security measures are in place.

======================================================================

## 23. TROUBLESHOOTING

This section describes common issues that may occur during installation or operation.

### 23.1. Python Command Not Found

Possible cause:

Python is not installed or is not available through the system PATH.

Check:

python --version

If the command fails, verify the Python installation and PATH configuration.

### 23.2. Virtual Environment Cannot Be Activated

Check that the following file exists:

.venv\Scripts\activate

If it does not exist, create the environment:

python -m venv .venv

Then activate it:

.venv\Scripts\activate

### 23.3. Flask Module Not Found

Possible cause:

Flask has not been installed in the active Python environment.

Activate the virtual environment and run:

pip install -r requirements.txt

Verify:

python -c "import flask; print('Flask OK')"

### 23.4. Edge TTS Module Not Found

Install the dependency:

pip install edge-tts

Verify:

python -c "import edge_tts; print('Edge TTS OK')"

### 23.5. Edge TTS Does Not Generate Audio

Possible causes:

- No internet connection.
- Online service unavailable.
- Invalid voice identifier.
- Package installation problem.
- Request failure.

Test Edge TTS independently.

Example:

python -c "import asyncio,edge_tts; asyncio.run(edge_tts.Communicate('Türkçe ses testi.','tr-TR-EmelNeural').save('test.mp3')); print('TEST SUCCESSFUL')"

If the test succeeds, the Edge TTS package can generate audio independently of the main application.

### 23.6. Piper Does Not Start

Possible causes:

- Missing model file.
- Missing model configuration.
- Incorrect model path.
- Incompatible runtime.
- Missing dependency.
- Incorrect model format.

Verify the model directory and the engine-specific configuration.

### 23.7. Piper Pronounces Turkish Characters Incorrectly

Possible causes:

- The selected model does not support Turkish correctly.
- The phonemizer is incorrectly configured.
- The model and runtime are incompatible.
- The text processing pipeline is incorrect.

First verify that the text reaches the engine correctly.

Then verify the model's language and phonemization requirements.

Changing the terminal encoding alone does not correct an incompatible speech model.

### 23.8. Turkish Characters Appear Incorrectly in CMD

Windows Command Prompt may use an incompatible code page.

Try:

chcp 65001

You can also set:

PYTHONIOENCODING=utf-8
PYTHONUTF8=1

These settings affect terminal and Python text handling.

They do not change the language capabilities of a speech model.

### 23.9. Local Web Interface Does Not Open

Check whether the application process is running.

Verify the address:

http://127.0.0.1:8765

Check the terminal output for:

- Flask startup errors.
- Port conflicts.
- Missing dependencies.
- Application initialization failures.

### 23.10. Port 8765 Is Already in Use

Another process may already be using the configured port.

Identify the process using the port before changing or terminating anything.

The application should use a consistent port configuration.

### 23.11. Voice Is Not Available

Possible causes:

- Voice files are missing.
- The voice is not installed.
- The engine failed to initialize.
- The model configuration is invalid.
- The voice identifier is incorrect.

Use the application's verification functionality where available.

### 23.12. Audio Is Not Playing

Possible causes:

- Audio generation failed.
- The output file is missing.
- The browser cannot decode the generated format.
- The audio URL is incorrect.
- The file is inaccessible.
- The browser blocked playback.

Verify the generated audio independently.

### 23.13. Application Starts but an Engine Fails

The failure may be isolated to one engine.

Check the application log:

logs/app.log

Then inspect the selected engine's dependencies and model resources.

======================================================================

## 24. TESTING AND VALIDATION

Testing should cover the main application and each supported engine independently.

### 24.1. Python Environment Test

Check:

python --version

Check architecture:

python -c "import struct; print(struct.calcsize('P') * 8, 'bit')"

Expected architecture:

64 bit

### 24.2. Flask Test

Run:

python -c "import flask; print('Flask installation successful')"

### 24.3. Edge TTS Test

Run:

python -c "import asyncio,edge_tts; asyncio.run(edge_tts.Communicate('Türkçe ses testi.','tr-TR-EmelNeural').save('test.mp3')); print('TEST SUCCESSFUL')"

This test verifies that the installed Edge TTS package can generate an audio file using the selected voice, provided the online service is accessible.

### 24.4. Turkish Character Test

Use the following text:

Ç ç
Ğ ğ
İ i
I ı
Ö ö
Ş ş
Ü ü

Test words:

Çalışma
Güçlü
Işık
İstanbul
Öğrenci
Şehir
Türkçe

### 24.5. Engine Tests

Each engine should be tested independently.

Suggested validation:

- Engine initialization.
- Voice availability.
- Model loading.
- Turkish text handling.
- Audio generation.
- Audio playback.
- Error handling.
- Speed control.

### 24.6. API Tests

The API should be tested for:

- Valid requests.
- Missing fields.
- Invalid engine identifiers.
- Invalid voice identifiers.
- Invalid speed values.
- Empty text.
- Missing model files.
- Failed synthesis operations.

### 24.7. Interface Tests

The browser interface should be tested for:

- Engine selection.
- Voice selection.
- Text input.
- Speech speed selection.
- Audio generation.
- Audio playback.
- Error messages.
- Engine availability indicators.

### 24.8. Regression Tests

Changes to one engine should not unintentionally break other engines.

After significant changes, test all supported engines again.

======================================================================

## 25. VERSION HISTORY

The project has evolved through multiple development stages.

### v1.0

Initial development stage.

The project established the basic concept of Turkish text-to-speech functionality.

### v2.0

Expanded application development.

The project moved toward a more structured multi-engine architecture.

### v2.1

Further development of the application structure and engine integrations.

### v2.2

Current documented development baseline.

This version includes the multi-engine project structure and the main application components described in this document.

The documented development environment includes:

- Python 3.12.7
- Flask 3.1.3
- edge-tts 7.4.2
- Pygame 2.6.1

### v2.3

Planned development target.

The v2.3 interface target includes the following speech speed range:

0.50x–2.00x

With increments of:

0.05x

And a default value of:

1.00x

The v2.3 items described in this document should be considered development targets unless they have been implemented and verified in a released version.

======================================================================

## 26. ROADMAP

The following items describe potential development directions.

### Application and Interface

- [ ] Continue improving the browser-based interface.
- [ ] Improve engine availability reporting.
- [ ] Improve voice selection behavior.
- [ ] Improve audio playback handling.
- [ ] Improve error messages.
- [ ] Improve long-text handling.

### Speech Engines

- [ ] Continue improving Piper integration.
- [ ] Validate Turkish pronunciation for every Piper voice profile.
- [ ] Improve EMA integration.
- [ ] Improve Yazgı integration.
- [ ] Maintain Edge TTS compatibility.
- [ ] Evaluate additional Turkish speech engines.

### Turkish Language Support

- [ ] Expand Turkish pronunciation tests.
- [ ] Improve dotted and dotless I handling.
- [ ] Validate Turkish phonemization.
- [ ] Test punctuation and number pronunciation.
- [ ] Test long Turkish sentences.

### Performance

- [ ] Reduce unnecessary background operations.
- [ ] Improve model initialization behavior.
- [ ] Evaluate memory usage.
- [ ] Improve cache management.
- [ ] Evaluate audio generation performance.

### Installation and Maintenance

- [ ] Improve voice installation feedback.
- [ ] Improve resource verification.
- [ ] Improve dependency management.
- [ ] Improve installation error reporting.
- [ ] Improve diagnostic logging.

### Documentation

- [ ] Maintain complete installation documentation.
- [ ] Document engine-specific requirements.
- [ ] Document supported voice models.
- [ ] Document API request and response formats.
- [ ] Maintain Turkish and English documentation.

======================================================================

## 27. LICENSE AND CREDITS

### 27.1. Project Developer

Developer:

Kemal Kalender

GitHub:

https://github.com/efem360

### 27.2. Project License

The project's licensing terms should be defined by the actual LICENSE file included in the repository.

If no LICENSE file has been added, the project should not be assumed to be released under an open-source license.

Users should review the repository's actual license before redistributing or modifying the project.

### 27.3. Third-Party Software

The project uses or integrates with third-party technologies.

Relevant projects include:

Python:
https://www.python.org/

Flask:
https://flask.palletsprojects.com/

Piper:
https://github.com/rhasspy/piper

Edge TTS:
https://github.com/rany2/edge-tts

Pygame:
https://www.pygame.org/

Each third-party project is governed by its own license and terms.

### 27.4. Voice Model Licenses

Voice models may have separate licensing conditions from the software used to run them.

Users should review the license and usage conditions of each voice model before redistribution or commercial use.

The license of a speech synthesis engine does not automatically determine the license of every model used with that engine.

### 27.5. Model and Resource Attribution

When adding new voice models, their original sources and licensing information should be documented.

This is particularly important for:

- Model redistribution.
- Commercial applications.
- Modified models.
- Downloadable voice packages.
- Third-party datasets.

### 27.6. Project Philosophy

Turkish Text-to-Speech Reader aims to provide a flexible and organized environment for Turkish speech synthesis.

The project brings multiple speech technologies together while maintaining a modular structure.

Its development focuses on:

- Turkish language support.
- Multiple speech synthesis engines.
- Local and online operation.
- Maintainable architecture.
- Practical usability.
- Resource awareness.
- Continuous improvement.

======================================================================

## FINAL NOTES

This README documents the project's architecture, development environment, intended directory structure, supported engine families, installation approach, and development direction.

Some implementation details, including exact API schemas, engine-specific speed parameters, model requirements, and installation behavior, depend on the actual source code and the versions of the integrated speech engines.

Examples explicitly identified as illustrative should not be treated as guaranteed API contracts.

The documented v2.3 features are development targets unless confirmed in an actual release.

For accurate troubleshooting, always check the installed dependencies, engine resources, application source code, and logs.

Project:

TURKISH TEXT-TO-SPEECH READER

Developer:

Kemal Kalender

GitHub:

https://github.com/efem360

======================================================================

END OF DOCUMENT
