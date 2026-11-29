import asyncio
from bleak import BleakScanner, BleakClient

async def main():
    print("Dang quet thiet bi BLE...")
    devices = await BleakScanner.discover(timeout=5.0)
    target = None
    for d in devices:
        if d.name and "HC-05" in d.name:
            target = d
            print(f"Tim thay: {d.name} | MAC: {d.address}")
            break

    if not target:
        print("Khong thay HC-05! Kiem tra lai nguon module.")
        return

    async with BleakClient(target.address) as client:
        print(f"Da ket noi: {client.is_connected}")
        for service in client.services:
            for char in service.characteristics:
                print(f"  UUID: {char.uuid} | Props: {char.properties}")

asyncio.run(main())