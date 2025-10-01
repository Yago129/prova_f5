# category.py
import uuid
from dataclasses import dataclass, field
from typing import Dict, Any, List
from events.category_events import (
    DomainEvent,
    CategoryCreated,
    CategoryUpdated,
    CategoryActivated,
    CategoryDeactivated
)


@dataclass(frozen=True) 
class Category:
    
    id: str = field(default_factory=lambda: str(uuid.uuid4()), init=False)
    name: str
    description: str
    is_active: bool
    

    events: List[DomainEvent] = field(default_factory=list, init=False)

    def __post_init__(self):
        
        if not self.name:
            raise ValueError("O nome da Categoria não pode ser vazio.")
            
       
        if not self.events:
             self._register_event(CategoryCreated(category_id=self.id))

    def _register_event(self, event: DomainEvent):
       
        self.events.append(event)
        
    
    def to_dict(self) -> Dict[str, Any]:
      
        return {
            "class_name": self.__class__.__name__,
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "is_active": self.is_active,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Category':
      
        instance = cls(
            name=data['name'], 
            description=data['description'], 
            is_active=data['is_active']
        )
        object.__setattr__(instance, 'id', data['id'])
        return instance

    
    
    def update(self, name: str, description: str):
        
        changes = {}
        
       
        if self.name != name:
            object.__setattr__(self, 'name', name)
            changes['name'] = name
            
        if self.description != description:
            object.__setattr__(self, 'description', description)
            changes['description'] = description
            
        if changes:
            self._register_event(CategoryUpdated(category_id=self.id, changes=changes))

    def activate(self):
        """Muda o is_active para True e registra o evento CategoryActivated."""
        if not self.is_active:
            object.__setattr__(self, 'is_active', True)
            self._register_event(CategoryActivated(category_id=self.id))

    def deactivate(self):
        """Muda o is_active para False e registra o evento CategoryDeactivated."""
        if self.is_active:
            object.__setattr__(self, 'is_active', False)
            self._register_event(CategoryDeactivated(category_id=self.id))