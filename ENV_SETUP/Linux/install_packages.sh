#!/bin/bash
# Robust conda initialization and activation.
echo "Preparing to activate the Conda environment 'EDU'..."

# Prefer using conda shell hook (works regardless of installation path)
if command -v conda >/dev/null 2>&1; then
	# Try the recommended shell initialization which doesn't require 'conda init'
	if ! eval "$(conda shell.bash hook 2>/dev/null)"; then
		# If the shell hook fails, fallback to sourcing conda.sh if available
		CONDA_BASE=$(conda info --base 2>/dev/null || true)
		if [ -n "$CONDA_BASE" ] && [ -f "$CONDA_BASE/etc/profile.d/conda.sh" ]; then
			source "$CONDA_BASE/etc/profile.d/conda.sh"
		else
			echo "";
			echo "WARNING: Could not initialize conda via shell hook or conda.sh."
			echo "You can try running 'conda init' (then reopen your shell) or source the full conda.sh path manually.";
			echo "If conda is installed under a non-standard prefix, update this script or set CONDA_BASE accordingly.";
			echo "";
		fi
	fi
else
	echo "Conda command not found - please install Miniconda/Anaconda and add it to your PATH.";
	exit 1
fi

# Now attempt to activate the environment
conda activate EDU || {
	echo "Conda activation failed. You may need to run 'conda init' and reopen your shell, or manually execute:";
	echo "    export PATH=\$(conda info --base)/bin:\$PATH";
	echo "    source \$(conda info --base)/etc/profile.d/conda.sh";
	echo "Then, try 'conda activate EDU' again.";
	exit 1
}

# Install the required packages
echo "Installing PyTorch, Torchvision, CUDA 12.4, and Ultralytics..."
# Use mamba if available for faster installs; otherwise use conda
if command -v mamba >/dev/null 2>&1; then
	mamba install -c pytorch -c nvidia -c conda-forge pytorch torchvision pytorch-cuda=12.4 ultralytics -y || exit 1
else
	conda install -c pytorch -c nvidia -c conda-forge pytorch torchvision pytorch-cuda=12.4 ultralytics -y || exit 1
fi

# Install opencv via pip (conda packages sometimes conflict with system ops)
pip install opencv-contrib-python || exit 1

echo "Environment setup complete. You can now run your code in the 'EDU' environment."
