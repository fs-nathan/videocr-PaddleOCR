"""
Script phân tích file SRT để tìm lỗi OCR
"""
import re

def analyze_srt(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Parse SRT
    pattern = r'(\d+)\n(\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3})\n(.*?)(?=\n\d+\n|\n*$)'
    matches = re.findall(pattern, content, re.DOTALL)
    
    issues = {
        'duplicates': [],
        'weird_chars': [],
        'missing_chars': [],
        'timestamp_issues': [],
        'total_subtitles': len(matches)
    }
    
    seen_texts = {}
    weird_char_pattern = re.compile(r'[A-Za-z]{1,3}[:\-]?[A-Za-z]{0,3}')
    
    for i, (num, timestamp, text) in enumerate(matches, 1):
        text = text.strip()
        
        # Check for duplicates
        text_key = text.replace(' ', '').replace('\n', '')
        if text_key in seen_texts:
            issues['duplicates'].append({
                'subtitle': int(num),
                'text': text[:50] + '...' if len(text) > 50 else text,
                'duplicate_of': seen_texts[text_key]
            })
        else:
            seen_texts[text_key] = int(num)
        
        # Check for weird characters (likely OCR errors from logos)
        weird_matches = weird_char_pattern.findall(text)
        if weird_matches:
            issues['weird_chars'].append({
                'subtitle': int(num),
                'text': text[:80] + '...' if len(text) > 80 else text,
                'weird_parts': weird_matches
            })
        
        # Check for missing characters (□)
        if '□' in text:
            issues['missing_chars'].append({
                'subtitle': int(num),
                'text': text
            })
        
        # Check timestamp duration
        time_match = re.match(r'(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> (\d{2}):(\d{2}):(\d{2}),(\d{3})', timestamp)
        if time_match:
            h1, m1, s1, ms1, h2, m2, s2, ms2 = map(int, time_match.groups())
            start_sec = h1 * 3600 + m1 * 60 + s1 + ms1 / 1000
            end_sec = h2 * 3600 + m2 * 60 + s2 + ms2 / 1000
            duration = end_sec - start_sec
            if duration < 0.1:  # Less than 100ms
                issues['timestamp_issues'].append({
                    'subtitle': int(num),
                    'duration': f'{duration:.3f}s',
                    'timestamp': timestamp
                })
    
    return issues, matches

if __name__ == '__main__':
    issues, matches = analyze_srt('mukbang/subtitles.srt')
    
    print("=" * 60)
    print("📊 PHÂN TÍCH FILE SRT")
    print("=" * 60)
    print(f"\n📝 Tổng số subtitle: {issues['total_subtitles']}")
    
    print(f"\n🔄 Subtitle bị duplicate: {len(issues['duplicates'])}")
    if issues['duplicates']:
        for dup in issues['duplicates'][:10]:  # Show first 10
            print(f"   - Subtitle #{dup['subtitle']} duplicate của #{dup['duplicate_of']}")
        if len(issues['duplicates']) > 10:
            print(f"   ... và {len(issues['duplicates']) - 10} subtitle duplicate khác")
    
    print(f"\n⚠️  Subtitle có ký tự lạ (OCR nhầm logo): {len(issues['weird_chars'])}")
    if issues['weird_chars']:
        for weird in issues['weird_chars'][:5]:  # Show first 5
            print(f"   - Subtitle #{weird['subtitle']}: {weird['weird_parts']}")
    
    print(f"\n❌ Subtitle có ký tự thiếu (□): {len(issues['missing_chars'])}")
    if issues['missing_chars']:
        for missing in issues['missing_chars']:
            print(f"   - Subtitle #{missing['subtitle']}: {missing['text'][:60]}")
    
    print(f"\n⏱️  Subtitle có timestamp ngắn (<0.1s): {len(issues['timestamp_issues'])}")
    if issues['timestamp_issues']:
        for ts in issues['timestamp_issues'][:5]:
            print(f"   - Subtitle #{ts['subtitle']}: {ts['duration']}")
    
    print("\n" + "=" * 60)
    print("💡 ĐÁNH GIÁ TỔNG QUAN")
    print("=" * 60)
    
    error_rate = (len(issues['duplicates']) + len(issues['weird_chars']) + len(issues['missing_chars'])) / issues['total_subtitles'] * 100
    
    if error_rate < 10:
        print("✅ Kết quả OCR TỐT - Có thể dùng được sau khi chỉnh sửa nhỏ")
    elif error_rate < 25:
        print("⚠️  Kết quả OCR TRUNG BÌNH - Cần chỉnh sửa một số phần")
    else:
        print("❌ Kết quả OCR KÉM - Cần chỉnh sửa nhiều")
    
    print(f"\n📈 Tỷ lệ lỗi: {error_rate:.1f}%")
    print(f"   - Duplicate: {len(issues['duplicates'])} ({len(issues['duplicates'])/issues['total_subtitles']*100:.1f}%)")
    print(f"   - Ký tự lạ: {len(issues['weird_chars'])} ({len(issues['weird_chars'])/issues['total_subtitles']*100:.1f}%)")
    print(f"   - Ký tự thiếu: {len(issues['missing_chars'])} ({len(issues['missing_chars'])/issues['total_subtitles']*100:.1f}%)")

