# Workflow README

This repository contains a small YOLOv8 training and prediction pipeline.

To start the workflow locally, follow these steps:

1. Create the environment (Linux):

   ```bash
   bash ENV_SETUP/Linux/setup_env.sh
   ```

If you see errors like "CondaError: Run 'conda init' before 'conda activate'" or "No such file or directory: ~/miniconda3/etc/profile.d/conda.sh", run the following to initialize your shell for conda and reload your profile:

```bash
# Initialize conda (only necessary once per shell type)
conda init
# Then open a new shell or source your shell rc file, for example:
source ~/.bashrc
```

If your conda install is not in the default `~/miniconda3` path, or `conda` is installed under a different prefix, the setup scripts will attempt to use `conda info --base` to locate conda. You can manually source the conda script if needed:

```bash
source "$(conda info --base)/etc/profile.d/conda.sh"
```

2. Run a smoke test to validate minimal setup:

   ```bash
   python smoke_test.py
   ```

3. Run the workflow:

   - Train only:
     ```bash
     python run_workflow.py --train --epochs 10
     ```

   - Predict using the latest trained model:
     ```bash
     python run_workflow.py --predict
     ```

   - Visualize dataset labels (requires display):
     ```bash
     python run_workflow.py --visualize
     ```

   - Run all steps (setup -> train -> predict -> visualize):
     ```bash
     python run_workflow.py --setup --train --predict --visualize
     ```

Notes:
- The scripts use `yolo_params.yaml` for dataset paths.
- Training uses the Ultralytics YOLO package and expects `yolov8s.pt` to exist in the repo for initialization; ensure that's present or adjust `train.py` accordingly.
- Visualize opens OpenCV windows and may not work on headless servers. Use `--predict` instead.
