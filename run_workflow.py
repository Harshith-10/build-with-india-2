#!/usr/bin/env python3
"""
Simple workflow orchestrator for training, prediction and visualization.

Usage examples:
  python run_workflow.py --train --epochs 2
  python run_workflow.py --predict
  python run_workflow.py --visualize

This script runs the provided project scripts in sequence with basic checks.
"""
import argparse
import subprocess
import sys
import os
from pathlib import Path


def check_prereqs(this_dir):
    # Check for required files and folders
    yaml = this_dir / 'yolo_params.yaml'
    classes = this_dir / 'classes.txt'
    if not yaml.exists():
        raise FileNotFoundError(f"Missing {yaml}")
    if not classes.exists():
        raise FileNotFoundError(f"Missing {classes}")
    print("Prerequisites found: yolo_params.yaml, classes.txt")


def run_script(script: Path, args=None):
    if args is None:
        args = []
    cmd = [sys.executable, str(script)] + args
    print("Running", cmd)
    proc = subprocess.run(cmd, cwd=script.parent)
    if proc.returncode != 0:
        raise RuntimeError(f"Script {script} failed with code {proc.returncode}")


def main():
    parser = argparse.ArgumentParser(description="Run the training/predict/visualize workflow")
    parser.add_argument('--setup', action='store_true', help='Run ENV_SETUP/Linux/setup_env.sh before other steps')
    parser.add_argument('--train', action='store_true', help='Run train.py')
    parser.add_argument('--predict', action='store_true', help='Run predict.py')
    parser.add_argument('--visualize', action='store_true', help='Run visualize.py (opens an OpenCV window)')
    parser.add_argument('--skip-checks', action='store_true', help='Skip environment and file checks')
    parser.add_argument('--epochs', type=int, help='Override epochs for training (forwarded to train.py)')
    parser.add_argument('--device', type=str, default=None, help='Device to pass to the training script')
    parser.add_argument('--quiet', action='store_true', help='Run in quiet mode (for CI/Headless)')
    args = parser.parse_args()

    this_dir = Path(__file__).resolve().parent
    os.chdir(this_dir)

    if not args.skip_checks:
        check_prereqs(this_dir)

    if args.setup:
        setup_script = this_dir / 'ENV_SETUP' / 'Linux' / 'setup_env.sh'
        if not setup_script.exists():
            raise FileNotFoundError(f"Expected setup script at {setup_script}")
        print("Running environment setup script. This may require sudo or conda installed on the machine.")
        subprocess.run(['bash', str(setup_script)])

    # Train
    if args.train:
        train_script = this_dir / 'train.py'
        if not train_script.exists():
            raise FileNotFoundError("train.py not found")
        train_args = []
        if args.epochs is not None:
            train_args += ['--epochs', str(args.epochs)]
        if args.device is not None:
            train_args += ['--device', args.device]
        run_script(train_script, train_args)

    # Predict
    if args.predict:
        predict_script = this_dir / 'predict.py'
        if not predict_script.exists():
            raise FileNotFoundError("predict.py not found")
        run_script(predict_script)

    # Visualize
    if args.visualize:
        try:
            # Import and call the visualizer directly to avoid extra process management
            sys.path.insert(0, str(this_dir))
            import visualize as visu
            # prefer dataset by configuration
            dataset_folder = this_dir
            vis = visu.YoloVisualizer(dataset_folder)
            vis.run()
        except Exception as e:
            print("Visualization failed:", e)

    if not (args.train or args.predict or args.visualize):
        print("Nothing to do. Provide --train, --predict or --visualize")


if __name__ == '__main__':
    main()
