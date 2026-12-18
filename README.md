# de03

Ứng dụng web đơn giản dùng Python (Flask) và PostgreSQL với bảng `user(id, name)`.

## 1. Cách chạy local

### Bằng Docker Compose
```bash
docker compose up --build
```
Mở trình duyệt tại: `http://localhost:5000`

### Bằng Python
```bash
pip install -r requirements.txt
# Tạo file .env: DATABASE_URL=postgresql://postgres:postgres@localhost:5432/de03
python app.py
```

## 2. Cách deploy (Render + CI/CD)
1. Trên **Render**: tạo **PostgreSQL** (copy **Internal Database URL**) và tạo **Web Service** nối repo `de03`, chọn Runtime `Docker`, thêm biến môi trường `DATABASE_URL`.
2. Copy **Deploy Hook** trong **Settings** của Web Service → dán vào GitHub **Settings → Secrets and variables → Actions** với tên `RENDER_DEPLOY_HOOK_URL`.
3. Mỗi khi push lên `main` hoặc merge Pull Request, GitHub Actions tự chạy **CI** (`.github/workflows/ci.yml`) và **CD** (`.github/workflows/cd.yml`) để đẩy image lên GHCR và deploy lên Render.

## 3. Chạy từ Docker Image
```bash
docker compose -f docker-compose.image.yml pull
docker compose -f docker-compose.image.yml up -d
```
