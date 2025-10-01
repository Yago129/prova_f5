
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict

@dataclass
class DomainEvent:
    category_id: str
    
    timestamp: datetime = field(default_factory=datetime.utcnow)
    
    def to_dict(self) -> Dict[str, Any]:
        data = self.__dict__.copy()
        data['timestamp'] = data['timestamp'].isoformat()
        data['event_type'] = self.__class__.__name__
        return data

@dataclass
class CategoryCreated(DomainEvent):
    pass

@dataclass
class CategoryUpdated(DomainEvent):
   
    changes: Dict[str, Any] = field(default_factory=dict) 

@dataclass
class CategoryActivated(DomainEvent):
    pass

@dataclass
class CategoryDeactivated(DomainEvent):
    pass