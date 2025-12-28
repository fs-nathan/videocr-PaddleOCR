"""
Script để crop video - chỉ giữ lại vùng có phụ đề
Sử dụng: python crop_video.py <input_video> <output_video> <crop_x> <crop_y> <crop_width> <crop_height>
Hoặc: python crop_video.py mukbang/input.mp4 mukbang/input_cropped.mp4 0 600 1920 200
"""
import cv2
import sys
import os

def crop_video(input_path, output_path, crop_x, crop_y, crop_width, crop_height):
    """
    Crop video theo vùng chỉ định
    
    Args:
        input_path: Đường dẫn video gốc
        output_path: Đường dẫn video output
        crop_x, crop_y: Tọa độ góc trên bên trái
        crop_width, crop_height: Kích thước vùng crop
    """
    if not os.path.exists(input_path):
        print(f"❌ Không tìm thấy file: {input_path}")
        return False
    
    # Mở video
    cap = cv2.VideoCapture(input_path)
    if not cap.isOpened():
        print(f"❌ Không thể mở video: {input_path}")
        return False
    
    # Lấy thông tin video
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    print(f"📹 Video gốc: {width}x{height}, {fps} FPS, {total_frames} frames")
    
    # Kiểm tra và điều chỉnh crop parameters
    crop_x = max(0, min(crop_x, width))
    crop_y = max(0, min(crop_y, height))
    crop_width = max(1, min(crop_width, width - crop_x))
    crop_height = max(1, min(crop_height, height - crop_y))
    
    print(f"✂️  Crop: x={crop_x}, y={crop_y}, width={crop_width}, height={crop_height}")
    
    # Tạo video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (crop_width, crop_height))
    
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Crop frame
        cropped_frame = frame[crop_y:crop_y+crop_height, crop_x:crop_x+crop_width]
        
        # Ghi frame đã crop
        out.write(cropped_frame)
        frame_count += 1
        
        if frame_count % 100 == 0:
            print(f"⏳ Đã xử lý {frame_count}/{total_frames} frames...")
    
    cap.release()
    out.release()
    
    print(f"✅ Hoàn thành! Video đã được crop và lưu tại: {output_path}")
    print(f"📊 Kích thước mới: {crop_width}x{crop_height}")
    return True


if __name__ == '__main__':
    if len(sys.argv) < 7:
        print("📖 Cách sử dụng:")
        print("   python crop_video.py <input_video> <output_video> <crop_x> <crop_y> <crop_width> <crop_height>")
        print("\n📝 Ví dụ:")
        print("   python crop_video.py mukbang/input.mp4 mukbang/input_cropped.mp4 0 600 1920 200")
        print("\n💡 Để xác định vùng crop, dùng script: python preview_crop.py mukbang/input.mp4")
        sys.exit(1)
    
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    crop_x = int(sys.argv[3])
    crop_y = int(sys.argv[4])
    crop_width = int(sys.argv[5])
    crop_height = int(sys.argv[6])
    
    crop_video(input_path, output_path, crop_x, crop_y, crop_width, crop_height)

