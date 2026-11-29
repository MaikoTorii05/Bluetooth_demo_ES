import asyncio
import hashlib
import os
from bleak import BleakScanner, BleakClient

MAC = "B1:B3:BC:09:5B:5B"
CHAR_UUID = "0000ffe1-0000-1000-8000-00805f9b34fb"
FILES_TO_SEND = ["test_send.txt", "lidar_sample.csv"]  
OUTPUT_DIR = "received"
CHUNK_SIZE = 20

async def transfer_file(client: BleakClient, file_path: str):
    if not os.path.exists(file_path):
        print(f"[BO QUA] Khong tim thay file: {file_path}")
        return

    with open(file_path, "rb") as f:
        data = f.read()

    received = bytearray()
    done_event = asyncio.Event()

    def on_notify(_, payload: bytearray):
        received.extend(payload)
        if len(received) >= len(data):
            done_event.set()

    print(f"\n--- Dang gui: {file_path} ({len(data)} bytes) ---")
    await client.start_notify(CHAR_UUID, on_notify)

    for i in range(0, len(data), CHUNK_SIZE):
        await client.write_gatt_char(CHAR_UUID, data[i:i + CHUNK_SIZE], response=True)
        await asyncio.sleep(0.05)

    try:
        await asyncio.wait_for(done_event.wait(), timeout=5.0)
    except asyncio.TimeoutError:
        pass

    await client.stop_notify(CHAR_UUID)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, f"recv_{os.path.basename(file_path)}")
    with open(out_path, "wb") as f:
        f.write(received)

    ok = hashlib.sha256(data).hexdigest() == hashlib.sha256(received).hexdigest()
    print(f"Nhan lai: {len(received)}/{len(data)} bytes | Luu tai: {out_path}")
    print("KET QUA: KHOP 100% (SHA-256 OK)" if ok else "KET QUA: CHUA KHOP!")

async def main():
    print(f"Dang quet BLE {MAC}...")
    device = await BleakScanner.find_device_by_address(MAC, timeout=5.0)
    if not device:
        print("Khong tim thay module HC-05!")
        return

    async with BleakClient(device, pair=True) as client:
        print("Da ket noi BLE thanh cong!")
        for path in FILES_TO_SEND:
            await transfer_file(client, path)
            await asyncio.sleep(0.5)

asyncio.run(main())