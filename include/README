# Tiva C BLE File Transfer Demo

Demo truyền/nhận nhiều file qua BLE giữa PC (Windows 11) và **Tiva C (TM4C123G)** dùng module **HC-05 (chip Zhuhai Jieli)** cho project RC Car + LiDAR.

## Đấu dây (UART1)
- `VCC` -> `5V` | `GND` -> `GND`
- `TXD` -> `PB0` (RX1) | `RXD` -> `PB1` (TX1)

## Thông số
- **Baudrate:** `38400 bps`
- **BLE UUID:** `0000ffe1-0000-1000-8000-00805f9b34fb` (Write/Notify)
- **Lưu ý Windows 11:** Bắt buộc dùng `pair=True` trong `bleak` để bật được Notify.

## Cách chạy
1. Nạp `src/main.cpp` vào Tiva C bằng PlatformIO rồi bấm **RESET**.
2. Cài thư viện: `pip install bleak`
3. Chạy test: `py pc_client/demo_bt.py` (tự đối chiếu SHA-256 và lưu kết quả vào `received/`).