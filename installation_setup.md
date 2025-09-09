Project Setup and Dependencies
This document outlines the steps required to set up the project environment, including installing necessary software, configuring a Python environment, and installing required packages.

# 1. PowerShell UV Installer
To install the uv tool, you will need to open a PowerShell terminal and run the following command. This command uses Invoke-RestMethod to download and execute the installation script.

```
powershell -ExecutionPolicy ByPass -c "irm [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) | iex"
```

Note on Environmental Variables: If you encounter an error running the PowerShell command, it may be due to the powershell.exe path not being in your system's PATH environmental variable. You can manually add the following path:

```
C:\Windows\System32\WindowsPowerShell\v1.0
```

# 2. Anaconda and Python Environment
Follow these steps to download Anaconda and create a dedicated Python environment for this project.

Download Anaconda: Visit the official Anaconda download page and download the installer for your operating system.

https://www.anaconda.com/download

Install Anaconda: Run the downloaded installer and follow the on-screen instructions.

Create a New Environment: Open the Anaconda Prompt or terminal and create a new environment with Python version 3.10. Replace your_env_name with a name of your choice.

```
conda create -n your_env_name python=3.10
```

Activate the Environment: After the environment is created, activate it to ensure all subsequent packages are installed within this isolated environment.

```
conda activate your_env_name
```

# 3. Python Package Installation
Once your Python environment is active, use pip to install the required packages.

```
pip install fastmcp
pip install mcp["cli"]
```

# 4. Claude Desktop Download

https://claude.ai/download?ref=voluntas.ghost.io