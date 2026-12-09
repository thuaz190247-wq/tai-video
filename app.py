from flask import Flask, render_template, request, jsonify, send_file
import yt_dlp
import os
import tempfile
import re
from urllib.parse import urlparse

app = Flask(__name__)

# Create downloads directory
DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'downloads')
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def is_valid_youtube_url(url):
    """Check if URL is a valid YouTube URL"""
    youtube_patterns = [
        r'(?:https?://)?(?:www\.)?youtube\.com/watch\?v=[\w-]+',
        r'(?:https?://)?(?:www\.)?youtu\.be/[\w-]+',
        r'(?:https?://)?(?:www\.)?youtube\.com/shorts/[\w-]+',
        r'(?:https?://)?(?:www\.)?youtube\.com/embed/[\w-]+',
    ]
    return any(re.match(pattern, url) for pattern in youtube_patterns)

def is_valid_tiktok_url(url):
    """Check if URL is a valid TikTok URL"""
    tiktok_patterns = [
        r'(?:https?://)?(?:www\.)?tiktok\.com/@[\w.-]+/video/\d+',
        r'(?:https?://)?(?:www\.)?tiktok\.com/t/[\w-]+',
        r'(?:https?://)?(?:vm\.)?tiktok\.com/[\w-]+',
        r'(?:https?://)?(?:www\.)?tiktok\.com/@[\w.-]+',
    ]
    return any(re.match(pattern, url) for pattern in tiktok_patterns)

def get_platform(url):
    """Determine platform from URL"""
    if is_valid_youtube_url(url):
        return 'youtube'
    elif is_valid_tiktok_url(url):
        return 'tiktok'
    return None

def get_video_info(url):
    """Get video information using yt-dlp"""
    ydl_opts = {
        'quiet': True,
        'no_warnings': True,
        'skip_download': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            info = ydl.extract_info(url, download=False)
            return {
                'title': info.get('title', 'Unknown'),
                'duration': info.get('duration', 0),
                'thumbnail': info.get('thumbnail', ''),
                'uploader': info.get('uploader', 'Unknown'),
                'view_count': info.get('view_count', 0),
                'formats': [
                    {
                        'format_id': f.get('format_id'),
                        'ext': f.get('ext'),
                        'resolution': f.get('resolution'),
                        'filesize': f.get('filesize'),
                        'vcodec': f.get('vcodec'),
                        'acodec': f.get('acodec'),
                        'format_note': f.get('format_note'),
                    }
                    for f in info.get('formats', [])
                    if f.get('vcodec') != 'none' or f.get('acodec') != 'none'
                ]
            }
        except Exception as e:
            raise Exception(f"Không thể lấy thông tin video: {str(e)}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/info', methods=['POST'])
def api_info():
    data = request.get_json()
    url = data.get('url', '').strip()

    if not url:
        return jsonify({'success': False, 'error': 'Vui lòng nhập URL'})

    platform = get_platform(url)
    if not platform:
        return jsonify({'success': False, 'error': 'URL không hợp lệ. Chỉ hỗ trợ YouTube và TikTok'})

    try:
        info = get_video_info(url)
        info['platform'] = platform
        return jsonify({'success': True, 'data': info})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/download', methods=['POST'])
def api_download():
    data = request.get_json()
    url = data.get('url', '').strip()
    format_id = data.get('format_id')

    if not url:
        return jsonify({'success': False, 'error': 'Vui lòng nhập URL'})

    platform = get_platform(url)
    if not platform:
        return jsonify({'success': False, 'error': 'URL không hợp lệ'})

    try:
        # Create temp file for download
        temp_dir = tempfile.mkdtemp(dir=DOWNLOAD_DIR)

        ydl_opts = {
            'outtmpl': os.path.join(temp_dir, '%(title)s.%(ext)s'),
            'quiet': True,
            'no_warnings': True,
        }

        if format_id:
            ydl_opts['format'] = format_id

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        # Return file path relative to downloads directory
        rel_path = os.path.relpath(filename, DOWNLOAD_DIR)

        return jsonify({
            'success': True,
            'file': rel_path,
            'title': info.get('title', 'video')
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/download/<path:filename>')
def download_file(filename):
    """Serve downloaded file"""
    file_path = os.path.join(DOWNLOAD_DIR, filename)
    if os.path.exists(file_path):
        return send_file(file_path, as_attachment=True)
    return jsonify({'success': False, 'error': 'File không tồn tại'}), 404

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)