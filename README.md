# Video Downloader - YouTube & TikTok

Một ứng dụng web đơn giản để tải video từ YouTube và TikTok được xây dựng với Flask và yt-dlp.

## Tính năng

- ✅ Tải video từ YouTube (bao gồm Shorts)
- ✅ Tải video từ TikTok
- ✅ Chọn chất lượng video (1080p, 720p, 480p, v.v.)
- ✅ Tải chỉ âm thanh (MP3, M4A)
- ✅ Giao diện hiện đại, responsive
- ✅ Hiển thị thông tin video trước khi tải

## Yêu cầu

- Python 3.8+
- pip

## Cài đặt

```bash
# Clone hoặc vào thư mục dự án
cd video-downloader

# Tạo môi trường ảo (khuyến nghị)
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Cài đặt dependencies
pip install -r requirements.txt
```

## Chạy ứng dụng

```bash
python app.py
```

Sau đó mở trình duyệt và truy cập: `http://localhost:5000`

## Cấu trúc dự án

```
video-downloader/
├── app.py              # Flask backend
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Frontend
├── downloads/          # Thư mục lưu video tạm (tự tạo)
└── README.md
```

## API Endpoints

- `GET /` - Trang chủ
- `POST /api/info` - Lấy thông tin video
  - Body: `{ "url": "..." }`
- `POST /api/download` - Tải video
  - Body: `{ "url": "...", "format_id": "..." }`
- `GET /download/<filename>` - Tải file đã download

## Lưu ý

- Ứng dụng này chỉ dành cho mục đích cá nhân và học tập
- Tuân thủ Điều khoản dịch vụ của YouTube và TikTok
- Không sử dụng cho mục đích thương mại hoặc vi phạm bản quyền

## Troubleshooting

### Lỗi "Video unavailable" hoặc "Private video"
- Video có thể bị riêng tư, bị xóa hoặc bị giới hạn khu vực
- Thử với video công khai khác

### Lỗi TikTok "Sign in to confirm your age"
- TikTok đôi khi yêu cầu đăng nhập để xem video 18+
- yt-dlp có thể không tải được video này

### Tốc độ tải chậm
- Phụ thuộc vào kết nối mạng và server của YouTube/TikTok
- Có thể thử lại sau