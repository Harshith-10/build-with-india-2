"""
Optimized training script to improve upon train4 results (mAP50: 0.8870)
"""
import argparse
from ultralytics import YOLO
import os

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Optimized YOLO Training")
    parser.add_argument('--model', type=str, default='yolov8m.pt', 
                        help='Model to use (yolov8m.pt, yolov8l.pt, yolov8x.pt)')
    parser.add_argument('--epochs', type=int, default=150, help='Number of epochs')
    parser.add_argument('--imgsz', type=int, default=640, help='Image size (640, 1024, 1280)')
    parser.add_argument('--batch', type=int, default=16, help='Batch size')
    parser.add_argument('--device', type=str, default='0', help='Device')
    parser.add_argument('--name', type=str, default='train_optimized', help='Run name')
    args = parser.parse_args()
    
    this_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(this_dir)
    
    # Load model
    weights_path = os.path.join(this_dir, args.model)
    if os.path.exists(weights_path):
        model = YOLO(weights_path)
    else:
        model_name = args.model.replace('.pt', '')
        print(f"Weights not found at {args.model}; downloading {model_name}")
        model = YOLO(model_name)
    
    # Optimized training parameters
    results = model.train(
        data=os.path.join(this_dir, "yolo_params.yaml"),
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        name=args.name,
        
        # Optimizer settings
        optimizer='AdamW',
        lr0=0.0001,           # Lower initial LR for fine-tuning
        lrf=0.01,             # Final LR factor
        momentum=0.937,
        weight_decay=0.0005,
        warmup_epochs=5,      # Longer warmup
        
        # Learning rate schedule
        cos_lr=True,          # Cosine annealing
        
        # Augmentation (tuned)
        mosaic=0.5,           # Reduced from 1.0
        mixup=0.15,           # Slight mixup
        copy_paste=0.1,       # Copy-paste augmentation
        degrees=10.0,         # Rotation augmentation
        translate=0.1,
        scale=0.5,
        shear=2.0,
        flipud=0.1,           # Vertical flip
        fliplr=0.5,
        
        # HSV augmentation
        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,
        
        # Training settings
        patience=50,          # Early stopping patience
        close_mosaic=15,      # Disable mosaic in last 15 epochs
        amp=True,             # Mixed precision
        
        # Other
        plots=True,
        save=True,
        verbose=True,
    )
    
    print("\n" + "="*50)
    print("Training Complete!")
    print("="*50)
    print(f"Best weights saved to: runs/detect/{args.name}/weights/best.pt")
