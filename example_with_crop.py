from videocr import save_subtitles_to_file

if __name__ == '__main__':
    # Ví dụ 1: Dùng crop parameters (nhanh hơn, chỉ xử lý vùng có phụ đề)
    # Giả sử phụ đề ở phần dưới của video:
    # crop_x=0: bắt đầu từ cạnh trái
    # crop_y=600: bắt đầu từ pixel 600 (phần dưới)
    # crop_width=1920: chiều rộng toàn màn hình (hoặc chỉ vùng có phụ đề)
    # crop_height=200: chiều cao vùng phụ đề
    save_subtitles_to_file(
        'example_cropped.mp4',  # hoặc video gốc của bạn
        'example_cropped.srt', 
        lang='ch', 
        time_start='7:10', 
        time_end='7:34',
        sim_threshold=80, 
        conf_threshold=50, 
        use_fullframe=False,  # Bật crop mode
        crop_x=0,             # Tọa độ X bắt đầu
        crop_y=600,           # Tọa độ Y bắt đầu (phần dưới video)
        crop_width=1920,      # Chiều rộng vùng crop
        crop_height=200,      # Chiều cao vùng crop
        brightness_threshold=210, 
        similar_image_threshold=1000, 
        frames_to_skip=1
    )
    
    # Ví dụ 2: Tự động dùng 30% phần dưới (không cần chỉ định crop)
    # save_subtitles_to_file(
    #     'example_cropped.mp4',
    #     'example_auto_crop.srt',
    #     lang='ch',
    #     use_fullframe=False,  # Tự động crop 30% phần dưới
    #     sim_threshold=80,
    #     conf_threshold=50,
    # )

