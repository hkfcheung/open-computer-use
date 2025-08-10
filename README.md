navigate to open-computer-use directory
.\venv\Scripts\activate

# to get to label studio
docker run -it -p 8082:8080 -v "C:\DockerData\labelstudio\mydata:/label-studio/data" heartexlabs/label-studio:latest
http://localhost:8082/

# to resolve the security warning of running an older pyTorch 
pip uninstall torch torchvision torchaudio -y
pip install --pre torch torchvision torchaudio --index-url https://download.pytorch.org/whl/nightly/cu126

set SHOWUI_URL=http://localhost:5000

poetry run start --prompt "open a web browser and search for the current weather in San Francisco"

Since I'm using Label Studio to annotate data, run this command with docker running:

docker run -it -p 8082:8080 -v "C:\DockerData\labelstudio\mydata:/label-studio/data" heartexlabs/label-studio:latest

<!-- make sure label studio model > connection -->
http://host.docker.internal:9090

Labeling interface:
<View>
  <Image name="image" value="$image" zoom="true"/>
  <RectangleLabels name="label" toName="image">
    <!-- Desktop Icons -->
    <Label value="Icon_Trash" background="#FFB6C1"/>
    <Label value="Icon_FileSystem" background="#87CEFA"/>
    <Label value="Icon_Home" background="#98FB98"/>
    
    <!-- Taskbar Icons -->
    <Label value="Icon_ShowDesktop" background="#FFD700"/>
    <Label value="Icon_Terminal" background="#FFA07A"/>
    <Label value="Icon_FileManager" background="#DDA0DD"/>
    <Label value="Icon_WebBrowser" background="#F0E68C"/>
    <Label value="Icon_AppFinder" background="#ADD8E6"/>
    
    <!-- System Tray -->
    <Label value="Icon_Audio" background="#FFE4B5"/>
    <Label value="Icon_Battery" background="#D3D3D3"/>
    <Label value="Icon_Notifications" background="#F5DEB3"/>
    <Label value="Text_DateTime" background="#B0C4DE"/>
    <Label value="Button_CurrentUser" background="#FFDAB9"/>
    
    <!-- Menus -->
    <Label value="Menu_Applications" background="#E6E6FA"/>
    <Label value="Menu_Settings" background="#FFF0F5"/>
    
    <!-- UI Elements -->
    <Label value="Window" background="#F5F5DC"/>
    <Label value="Window_TitleBar" background="#FFE4E1"/>
    <Label value="Taskbar" background="#E0FFFF"/>
  </RectangleLabels>
</View>




# create the directory outside of the OneDrive
mkdir C:\Users\hkfch\Documents\labelstudio
cd C:\Users\hkfch\Documents\labelstudio
docker run -p 8082:8080 -v %cd%/mydata:/label-studio/data heartexlabs/label-studio:latest label-studio start

backend url: http://host.docker.internal:9090



# Open Computer Use
https://github.com/e2b-dev/open-computer-use


A secure cloud Linux computer powered by [E2B Desktop Sandbox](https://github.com/e2b-dev/desktop/) and controlled by open-source LLMs.

https://github.com/user-attachments/assets/3837c4f6-45cb-43f2-9d51-a45f742424d4

## Features

- Uses [E2B](https://e2b.dev) for secure [Desktop Sandbox](https://github.com/e2b-dev/desktop)
- Operates the computer via the keyboard, mouse, and shell commands
- Supports 10+ LLMs, [OS-Atlas](https://osatlas.github.io/)/[ShowUI](https://github.com/showlab/ShowUI) and [any other models you want to integrate](#llm-support)!
- Live streams the display of the sandbox on the client computer
- User can pause and prompt the agent at any time
- Uses Ubuntu, but designed to work with any operating system

## Design

![Open Computer Use Architecture](./assets/architecture.png#gh-dark-mode-only)
![Open Computer Use Architecture](./assets/architecture-light.png#gh-light-mode-only)

The details of the design are laid out in this article: [How I taught an AI to use a computer](https://blog.jamesmurdza.com/how-i-taught-an-ai-to-use-a-computer)

## LLM support

Open Computer Use is designed to make it easy to swap in and out new LLMs. The LLMs used by the agent are specified in [config.py](/os_computer_use/config.py) like this:

```
grounding_model = providers.OSAtlasProvider()
vision_model = providers.GroqProvider("llama3.2")
action_model = providers.GroqProvider("llama3.3")
```

The providers are imported from [providers.py](/os_computer_use/providers.py) and include:

- Fireworks, OpenRouter, Llama API:
  - Llama 3.2 (vision only), Llama 3.3 (action only)
- Groq:
  - Llama 3.2 (vision + action), Llama 3.3 (action only)
- DeepSeek:
  - DeepSeek (action only)
- Google:
  - Gemini 2.0 Flash (vision + action)
- OpenAI:
  - GPT-4o and GPT-4o mini (vision + action)
- Anthropic:
  - Claude (vision + action)
- HuggingFace Spaces:
  - OS-Atlas (grounding)
  - ShowUI (grounding)
- Moonshot
- Mistral AI (Pixtral for vision, Mistral Large for actions)

If you add a new model or provider, please [make a PR](../../pulls) to this repository with the updated providers.py!

## Get started

### Prerequisites

- Python 3.10 or later
- [git](https://git-scm.com/)
- [E2B API key](https://e2b.dev/dashboard?tab=keys)
- API key for an LLM provider (see above)

### 1. Install the prerequisites

In your terminal:

```sh
brew install poetry ffmpeg
```

### 2. Clone the repository

In your terminal:

```sh
git clone https://github.com/e2b-dev/open-computer-use/
```

### 3. Set the environment variables

Enter the project directory:

```
cd open-computer-use
```

Create a `.env` file in `open-computer-use` and set the following:

```sh
# Get your API key here: https://e2b.dev/
E2B_API_KEY="your-e2b-api-key"
```

Additionally, add API key(s) for any LLM providers you're using:
```
# You only need the API key for the provider(s) selected in config.py:
# Hugging Face Spaces do not require an API key.
FIREWORKS_API_KEY=...
OPENROUTER_API_KEY=...
LLAMA_API_KEY=...
GROQ_API_KEY=...
GEMINI_API_KEY=...
OPENAI_API_KEY=...
ANTHROPIC_API_KEY=...
MOONSHOT_API_KEY=...
# Required: Provide your Hugging Face token to bypass Gradio rate limits.
HF_TOKEN=...
```

### 4. Start the web interface

Run the following command to start the agent:

```sh
poetry install
```

```sh
poetry run start
```

The agent will open and prompt you for its first instruction.

To start the agent with a specified prompt, run:

```sh
poetry run start --prompt "use the web browser to get the current weather in sf"
```

The display stream should be visible a few seconds after the Python program starts.

