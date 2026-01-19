# NALLERINKI TEAM
This repository contains our team final version of the codebase for the Koodausta ja Kisailua 2026 competition held by Visma Solutions. We got to level 14.
 
 # Koodausta ja kisailua 2026

This repository is provided for all the teams as a starting point for the Koodausta ja kisailua 2026 competition.
It contains a basic API client to get you started, if you don't want to build your own client from scratch (we very 
strongly recommend using our client if you are not **absolutely** sure you can get some benefit from your own implementation).
The client is written in Python and uses the `requests` library to make HTTP requests to the API.

## Getting Started

### Linux

1. Clone the repository:
   ```bash
   git clone <repository_url>
   cd <repository_name>
   ```
2. Setup the virtual environment:
   ```bash
   ./setup.sh
   ```
3. Add your team's token to `main.py`
4. Run the client:
   ```bash
   python main.py
   ```

### Windows

You might need to enable script execution first to be able to run the setup script. 
You can do this by running PowerShell as Administrator and executing:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

To unblock the provided setup script, run the following command in PowerShell:
```powershell
Unblock-File -Path .\setup.ps1
```

If you needed to change the execution policy, you can revert it back to the default setting after the event by running:
```powershell
Set-ExecutionPolicy -ExecutionPolicy Undefined -Scope CurrentUser
```

1. Clone the repository:
   ```powerhell
   git clone <repository_url>
   cd <repository_name>
   ```
2. Setup the virtual environment:
   ```powerhell
   .\setup.ps1
   ```
3. Add your team's token to `main.py`
4. Run the client:
   ```powerhell
   python main.py
   ```
   
### macOS

Follow the instructions for Linux.

## API Documentation

The API documentation can be found at: [API Documentation](https://simulationlogger.mustachecorp.com/openapi)
