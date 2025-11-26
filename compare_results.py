import os
import pandas as pd
import yaml
import glob

def get_run_info(run_dir):
    results_path = os.path.join(run_dir, 'results.csv')
    args_path = os.path.join(run_dir, 'args.yaml')
    
    if not os.path.exists(results_path) or not os.path.exists(args_path):
        return None
    
    # Read args
    with open(args_path, 'r') as f:
        args = yaml.safe_load(f)
    
    # Read results
    try:
        df = pd.read_csv(results_path)
        # Strip whitespace from column names
        df.columns = [c.strip() for c in df.columns]
    except Exception as e:
        print(f"Error reading {results_path}: {e}")
        return None

    if df.empty:
        return None

    # Get best metrics
    best_map50 = df['metrics/mAP50(B)'].max()
    best_map50_95 = df['metrics/mAP50-95(B)'].max()
    
    # Get last epoch metrics
    last_row = df.iloc[-1]
    last_map50 = last_row['metrics/mAP50(B)']
    last_map50_95 = last_row['metrics/mAP50-95(B)']
    epochs_trained = len(df)

    return {
        'Run': os.path.basename(run_dir),
        'Model': args.get('model', 'unknown'),
        'Epochs': args.get('epochs', 'unknown'),
        'ImgSz': args.get('imgsz', 'unknown'),
        'Batch': args.get('batch', 'unknown'),
        'Actual Epochs': epochs_trained,
        'Best mAP50': best_map50,
        'Best mAP50-95': best_map50_95,
        'Last mAP50': last_map50,
        'Last mAP50-95': last_map50_95
    }

def main():
    base_dir = 'runs/detect'
    run_dirs = sorted(glob.glob(os.path.join(base_dir, 'train*')))
    
    data = []
    for run_dir in run_dirs:
        info = get_run_info(run_dir)
        if info:
            data.append(info)
            
    if not data:
        print("No results found.")
        return

    df = pd.DataFrame(data)
    # Reorder columns
    cols = ['Run', 'Model', 'Epochs', 'Actual Epochs', 'ImgSz', 'Batch', 'Best mAP50', 'Best mAP50-95', 'Last mAP50', 'Last mAP50-95']
    df = df[cols]
    
    print(df.to_markdown(index=False, floatfmt=".4f"))

if __name__ == "__main__":
    main()
