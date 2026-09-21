from __future__ import annotations

from domain.missile.missile import Missile
from domain.universal.coords import Coords
from enum import Enum

class ObjectType(str, Enum):
    MISSILE = 0
    TARGET = 1
    
class Tracker:
    def __init__(self, objectType: ObjectType, objectId: str, coords: Coords):
        self.objectType = objectType
        self.objectId = objectId
        self.coords = coords
        
    @staticmethod
    def build(objectType: ObjectType, objectId: str, coords: Coords) -> Tracker:
        return Tracker(objectType, objectId, coords)
    
    @staticmethod
    def from_missile(missile: Missile) -> Tracker:
        return Tracker(ObjectType.MISSILE, missile.id, missile.coords)
    
    @staticmethod
    def combine(trackers: list[Tracker]):
        return "/".join(trackers)
        
    @property
    def inline(self):
        return f"{self.objectType},{self.objectId},{self.coords.x},{self.coords.y},{self.coords.z}"