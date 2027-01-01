# Operations — Hướng dẫn mở trên VS Code & Deploy Zalo Mini App

## 1. Mở project trên VS Code
1. Clone hoặc copy thư mục `Mini-Zalo-App` về máy local.
2. Mở VS Code → **File → Open Folder...** → chọn thư mục `Mini-Zalo-App`.
3. VS Code sẽ gợi ý cài các extension trong `.vscode/extensions.json`:
   - **Zalo Mini App** (`zalo-mini-app.zalo-mini-app`)
   - **Prettier**, **ESLint**, **Tailwind CSS IntelliSense**, **DotENV**.

## 2. Chạy ứng dụng local
Mở Terminal trong VS Code (hoặc dùng `Terminal → Run Task... → ZMP: Start Dev Server`):
```bash
yarn install
yarn build:css
yarn start
# hoặc chọn port cố định:
yarn dev
```
Ứng dụng mặc định chạy với dữ liệu mẫu **Sense Of Life — Texas Roadhouse Landmark 81** (không bắt buộc phải có Airtable API token).

## 3. Kết nối API thật (Tùy chọn)
Tạo file `.env` ở thư mục gốc nếu muốn lấy dữ liệu từ Airtable/Backend riêng:
```env
API_SERVER=https://api.airtable.com/v0
API_TOKEN=your_secret_token_here
```

## 4. Build & Deploy lên Zalo Mini App Platform
1. Tạo Mini App ID trên https://mini.zalo.me/
2. Cập nhật `app-config.json` & `zmp-cli.json` (nếu cần).
3. Chạy:
```bash
yarn deploy
```
Quét mã QR bằng ứng dụng Zalo để kiểm thử trên thiết bị thật.
