# Run the following command to set the execution policy, if the setup script does not work:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# If you had to set the execution policy, you can remove it with the following command:
# Set-ExecutionPolicy -ExecutionPolicy Undefined -Scope CurrentUser

python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt