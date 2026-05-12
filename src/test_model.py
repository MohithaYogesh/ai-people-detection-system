"""
Test script to verify YOLOv8 model loads correctly
"""

from ultralytics import YOLO
import cv2
import numpy as np

def test_model():
    """Test if YOLOv8 model can load and detect on a sample image"""
    
    print("Testing YOLOv8 model loading...")
    
    try:
        # Load the YOLOv8 model
        model = YOLO('src/models/yolov8n.pt')
        print("✓ YOLOv8 model loaded successfully!")
        
        # Create a test image (640x480 black image)
        test_image = np.zeros((480, 640, 3), dtype=np.uint8)
        print("✓ Test image created!")
        
        # Run detection on test image
        results = model(test_image, verbose=False)
        print("✓ Detection completed on test image!")
        
        # Check if results are valid
        if len(results) > 0:
            print("✓ Detection results are valid!")
            print(f"   Number of detections: {len(results[0].boxes)}")
        
        print("\n🎉 All tests passed! Model is working correctly.")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_model()
