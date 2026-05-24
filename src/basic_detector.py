"""
Basic People Detection System using YOLOv8
This script demonstrates real-time people detection from webcam feed
"""

import cv2
from ultralytics import YOLO
import time

def main():
    """
    Main function to run people detection from webcam
    Features:
    - Detect only people (class 0 in COCO dataset)
    - Draw bounding boxes around detected people
    - Show confidence scores
    - Display total people count
    - Press ESC to exit
    """
    
    # Load the YOLOv8 model
    # Using the nano model for faster inference
    print("Loading YOLOv8 model...")
    model = YOLO('src/models/yolov8n.pt')
    
    # Open webcam (0 is default webcam)
    print("Opening webcam...")
    cap = cv2.VideoCapture(0)
    
    # Check if webcam opened successfully
    if not cap.isOpened():
        print("Error: Could not open webcam")
        return
    
    # Set webcam resolution for better performance
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    print("People Detection Started!")
    print("Press ESC to exit")
    print("-" * 40)
    
    # FPS calculation variables
    fps_start_time = time.time()
    fps_counter = 0
    current_fps = 0
    
    while True:
        # Read frame from webcam
        ret, frame = cap.read()
        
        if not ret:
            print("Error: Failed to capture frame")
            break
        
        # Run YOLOv8 detection
        results = model(frame, verbose=False)  # verbose=False to suppress output
        
        # Count people in current frame
        people_count = 0
        
        # Process detection results
        for result in results:
            boxes = result.boxes
            for box in boxes:
                # Get class ID (0 = person in COCO dataset)
                class_id = int(box.cls[0])
                
                # Only process if it's a person
                if class_id == 0:
                    people_count += 1
                    
                    # Get bounding box coordinates
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    
                    # Get confidence score
                    confidence = float(box.conf[0])
                    
                    # Draw bounding box
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    
                    # Prepare label text
                    label = f"Person {confidence:.2f}"
                    
                    # Draw label background
                    label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)[0]
                    cv2.rectangle(frame, (x1, y1 - label_size[1] - 10), 
                                (x1 + label_size[0], y1), (0, 255, 0), -1)
                    
                    # Draw label text
                    cv2.putText(frame, label, (x1, y1 - 5), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 2)
        
        # Calculate FPS
        fps_counter += 1
        fps_elapsed_time = time.time() - fps_start_time
        if fps_elapsed_time >= 1.0:  # Update FPS every second
            current_fps = fps_counter / fps_elapsed_time
            fps_counter = 0
            fps_start_time = time.time()
        
        # Display information on frame
        # People count
        cv2.putText(frame, f"People Count: {people_count}", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # FPS
        cv2.putText(frame, f"FPS: {current_fps:.1f}", (10, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Instructions
        cv2.putText(frame, "Press ESC to exit", (10, frame.shape[0] - 20), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        
        # Display the frame
        cv2.imshow("People Detection System", frame)
        
        # Check for ESC key press
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC key
            break
    
    # Cleanup
    print("\nCleaning up...")
    cap.release()
    cv2.destroyAllWindows()
    print("Application closed successfully!")

if __name__ == "__main__":
    main()
Paswword is allright