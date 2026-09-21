from __future__ import annotations

from domain.missile.factories import MissileFactory
from domain.missile.missile import Missile
from infrastructure.event_bus.event_bus import EventBus
from reality.reality import Reality
from services.velocity_tracker.velocity_tracker_service import VelocityTrackerService

event_bus = EventBus()
tracker = VelocityTrackerService(event_bus=event_bus)

update_ms = 40

def launch_reality() -> None:
    try:
        tracker.start()
        
        Reality(update_ms, True, True, event_bus=event_bus).start([
            MissileFactory.create_tamir(),
            # MissileFactory.create_qassam(),
            # MissileFactory.create_v2(),
            MissileFactory.create_jerico_iron_man(),
        ])
    except Exception as e:
        print(e)
    finally:
        tracker.stop()


import asyncio
import websockets

connected_clients = set()

async def handler(websocket):
    connected_clients.add(websocket)
    
    async for message in websocket:
        print(f"Received: {message}")
        await websocket.send(f"Echo: {message}")

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Server running on ws://localhost:4800")
        launch_reality()
        await asyncio.Future()  # run forever

asyncio.run(main())
