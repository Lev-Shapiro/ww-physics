from websockets import ServerConnection
from domain.dto.tracker import Tracker
from domain.missile.missile import Missile

class RealityLive:    
    connected_clients: set[ServerConnection] = []
        
    def join(self, client: ServerConnection):
       self.connected_clients.append(client)
       
    def terminate(self, client: ServerConnection):
        self.connected_clients.remove(client)
        
    async def visualmissiles_sync(self, missiles: list[Missile]):
        for client in self.connected_clients:
            await client.send(Tracker.combine([Tracker.from_missile(missile) for missile in missiles]))