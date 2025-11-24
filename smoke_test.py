#!/usr/bin/env python3
"""
Perform a quick smoke test on the repository to check minimal setup: files, folders and simple imports.
This is safe to run without GPU and is intended to be fast.
"""
from pathlib import Path
try:
    import yaml
except Exception:
    yaml = None
import importlib.util
import sys


def check_file(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Missing: {path}")
    print(f"OK: {path}")


def try_import(module_name: str):
    try:
        __import__(module_name)
        print(f"OK: import {module_name}")
    except Exception as e:
        print(f"WARN: Could not import {module_name}: {e}")


def main():
    base = Path(__file__).resolve().parent
    check_file(base / 'yolo_params.yaml')
    check_file(base / 'classes.txt')
    check_file(base / 'train.py')
    check_file(base / 'predict.py')
    check_file(base / 'visualize.py')
    # fast parse of YAML if the library is available
    if yaml is not None:
        with open(base / 'yolo_params.yaml', 'r') as f:
            y = yaml.safe_load(f)
        print("yolo_params.yaml loaded, dataset entries:", [k for k in y.keys()])
    else:
        print("PyYAML not installed; skipped parsing yolo_params.yaml")

    # Try importing ultralytics and cv2; these are installed in the environment the user creates
    try_import('ultralytics')
    try_import('cv2')

    print("Smoke test done. No heavy operations performed.")


if __name__ == '__main__':
    main()
