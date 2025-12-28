"""
Script để xem video và xác định vùng crop
Sử dụng: python preview_crop.py <video_path>
Nhấn phím để xem frame tiếp theo, nhấn 'q' để thoát
"""
import cv2
import sys
import os

def preview_video(video_path):
    """
    Xem video và hiển thị thông tin để xác định vùng crop
    """
    if not os.path.exists(video_path):
        print(f"❌ Không tìm thấy file: {video_path}")
        return
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Không thể mở video: {video_path}")
        return
    
    # Lấy thông tin video
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"📹 Video: {width}x{height}, {fps} FPS, {total_frames} frames")
    print(f"\n💡 Hướng dẫn:")
    print(f"   - Nhấn phím bất kỳ để xem frame tiếp theo")
    print(f"   - Nhấn 'q' để thoát")
    print(f"   - Xác định vùng phụ đề và ghi lại tọa độ")
    print(f"   - Ví dụ: phụ đề ở phần dưới, từ y={height*2//3} đến y={height}")
    print(f"\n📐 Gợi ý crop cho phụ đề ở phần dưới:")
    print(f"   crop_x=0")
    print(f"   crop_y={height*2//3}  # 2/3 từ trên xuống")
    print(f"   crop_width={width}")
    print(f"   crop_height={height//3}  # 1/3 chiều cao")
    
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            print("✅ Đã xem hết video")
            break
        
        frame_count += 1
        
        # Vẽ grid để dễ xác định tọa độ
        # Vẽ đường chia 3 theo chiều dọc
        cv2.line(frame, (width//3, 0), (width//3, height), (0, 255, 0), 1)
        cv2.line(frame, (width*2//3, 0), (width*2//3, height), (0, 255, 0), 1)
        # Vẽ đường chia 3 theo chiều ngang
        cv2.line(frame, (0, height//3), (width, height//3), (0, 255, 0), 1)
        cv2.line(frame, (0, height*2//3), (width, height*2//3), (0, 255, 0), 1)
        
        # Hiển thị thông tin
        info_text = f"Frame {frame_count}/{total_frames} | Size: {width}x{height}"
        cv2.putText(frame, info_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Hiển thị gợi ý vùng crop (phần dưới 30%)
        crop_y = height * 2 // 3
        cv2.rectangle(frame, (0, crop_y), (width, height), (255, 0, 0), 2)
        cv2.putText(frame, f"Suggested crop: y={crop_y} to {height}", 
                   (10, height - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
        
        cv2.imshow('Video Preview - Press any key for next frame, Q to quit', frame)
        
        key = cv2.waitKey(0) & 0xFF
        if key == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()
    print(f"\n✅ Đã xem {frame_count} frames")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("📖 Cách sử dụng:")
        print("   python preview_crop.py <video_path>")
        print("\n📝 Ví dụ:")
        print("   python preview_crop.py mukbang/input.mp4")
        sys.exit(1)
    
    video_path = sys.argv[1]
    preview_video(video_path)

