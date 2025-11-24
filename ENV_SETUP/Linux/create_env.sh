#!/bin/bash
# Create a Conda environment called EDU if it does not already exist.

if ! command -v conda &> /dev/null; then
    echo "Conda is not found in your PATH. Please install Miniconda or Anaconda and add it to your PATH."
    exit 1
fi

# Try to initialize the shell hook (so 'conda activate' works even without 'conda init')
if ! eval "$(conda shell.bash hook 2>/dev/null)"; then
    CONDA_BASE=$(conda info --base 2>/dev/null || true)
    if [ -n "$CONDA_BASE" ] && [ -f "$CONDA_BASE/etc/profile.d/conda.sh" ]; then
        source "$CONDA_BASE/etc/profile.d/conda.sh"
    else
        echo "";
        echo "WARNING: cannot initialize conda shell in this script; you may need to run 'conda init' in your shell and source your rc file before running this script.";
        echo "Continuing but activation might fail later.";
        echo "";
    fi
fi

# If the environment already exists, skip creation
if conda env list | awk '{print $1}' | grep -qxE "^EDU$"; then
    echo "Conda environment 'EDU' already exists. Skipping creation."
else
    echo "Creating the Conda environment 'EDU' with Python 3.10..."
    conda create --name EDU python=3.10 -y || { echo "Failed to create environment 'EDU'"; exit 1; }
    echo "Environment 'EDU' created successfully."
fi