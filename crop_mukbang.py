"""
Script tự động crop video mukbang/input.mp4
Crop phần dưới 30% (vùng thường có phụ đề)
"""
import cv2
import os

def auto_crop_bottom_third(input_path, output_path):
    """
    Tự động crop phần dưới 30% của video (vùng thường có phụ đề)
    """
    if not os.path.exists(input_path):
        print(f"❌ Không tìm thấy file: {input_path}")
        return False
    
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
    
    # Crop phần dưới 30% (giống như mặc định trong videocr)
    crop_y = height * 2 // 3  # Bắt đầu từ 2/3 chiều cao
    crop_height = height - crop_y  # Chiều cao = 1/3
    crop_x = 0
    crop_width = width
    
    print(f"✂️  Tự động crop phần dưới 30%:")
    print(f"   crop_x={crop_x}, crop_y={crop_y}, crop_width={crop_width}, crop_height={crop_height}")
    
    # Tạo video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (crop_width, crop_height))
    
    frame_count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Crop frame - chỉ lấy phần dưới 30%
        cropped_frame = frame[crop_y:crop_y+crop_height, crop_x:crop_x+crop_width]
        
        # Ghi frame đã crop
        out.write(cropped_frame)
        frame_count += 1
        
        if frame_count % 100 == 0:
            progress = (frame_count / total_frames) * 100
            print(f"⏳ Đã xử lý {frame_count}/{total_frames} frames ({progress:.1f}%)...")
    
    cap.release()
    out.release()
    
    print(f"\n✅ Hoàn thành! Video đã được crop và lưu tại: {output_path}")
    print(f"📊 Kích thước mới: {crop_width}x{crop_height}")
    print(f"📉 Giảm {((1 - (crop_width * crop_height) / (width * height)) * 100):.1f}% kích thước")
    return True


if __name__ == '__main__':
    input_path = 'mukbang/input.mp4'
    output_path = 'mukbang/input_cropped.mp4'
    
    print("🎬 Bắt đầu crop video...")
    print(f"📥 Input: {input_path}")
    print(f"📤 Output: {output_path}\n")
    
    success = auto_crop_bottom_third(input_path, output_path)
    
    if success:
        print("\n💡 Bây giờ bạn có thể dùng video đã crop để OCR nhanh hơn:")
        print("   python example.py  # (sửa đường dẫn video trong file)")
    else:
        print("\n❌ Có lỗi xảy ra khi crop video")

