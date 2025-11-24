#!/bin/bash

# Run the first script
echo "Running create_env.sh..."
bash ENV_SETUP/Linux/create_env.sh

# Check if the first script executed successfully
if [ $? -ne 0 ]; then
    echo "create_env.sh failed. Exiting."
    exit 1
fi

# Run the second script
echo "Running install_packages.sh..."
bash ENV_SETUP/Linux/install_packages.sh

# Check if the second script executed successfully
if [ $? -ne 0 ]; then
    echo "install_packages.sh failed. Exiting."
    exit 1
fi

echo "All tasks completed."