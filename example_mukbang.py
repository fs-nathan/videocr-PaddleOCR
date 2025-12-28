from videocr import save_subtitles_to_file

if __name__ == '__main__':
    # Sử dụng video đã crop để OCR nhanh hơn
    # Video đã được crop phần dưới 30% (vùng có phụ đề)
    save_subtitles_to_file(
        'mukbang/input_cropped.mp4',  # Video đã crop
        'mukbang/subtitles.srt',       # File output
        lang='ch',                     # Ngôn ngữ (thay đổi nếu cần: 'en', 'vi', etc.)
        # time_start='0:00',          # Bắt đầu từ đâu (bỏ comment nếu muốn)
        # time_end='',                 # Kết thúc ở đâu (bỏ comment nếu muốn)
        sim_threshold=80,              # Ngưỡng tương đồng (0-100)
        conf_threshold=50,             # Ngưỡng độ tin cậy OCR (0-100)
        use_fullframe=True,            # Dùng toàn bộ frame (vì đã crop rồi)
        brightness_threshold=210,       # Lọc frame tối
        similar_image_threshold=1000,  # Bỏ qua frame tương tự
        frames_to_skip=1               # Bỏ qua 1 frame giữa các lần OCR
    )
    
    print("✅ Hoàn thành! Phụ đề đã được lưu tại: mukbang/subtitles.srt")

