
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class ItemStack:
    item_id: int
    count: int = 1
    max_stack: int = 64

@dataclass
class Inventory:
    slots: List[Optional[ItemStack]] = field(default_factory=list)
    size: int = 36 # 9 hotbar + 27 main
    
    def __post_init__(self):
        if not self.slots:
            self.slots = [None] * self.size

    def add_item(self, item_id: int, count: int = 1) -> int:
        """Returns remaining count that couldn't be added"""
        remaining = count
        
        # 1. Stack with existing
        for slot in self.slots:
            if slot and slot.item_id == item_id:
                space = slot.max_stack - slot.count
                to_add = min(remaining, space)
                slot.count += to_add
                remaining -= to_add
                if remaining == 0:
                    return 0
                    
        # 2. Add to empty
        for i, slot in enumerate(self.slots):
            if slot is None:
                to_add = min(remaining, 64) # Assuming 64 max for new stacks
                self.slots[i] = ItemStack(item_id, to_add)
                remaining -= to_add
                if remaining == 0:
                    return 0
        
        return remaining

    def remove_item(self, item_id: int, count: int = 1) -> bool:
        # Check if we have enough
        total = sum(s.count for s in self.slots if s and s.item_id == item_id)
        if total < count:
            return False
            
        remaining = count
        for i, slot in enumerate(self.slots):
            if slot and slot.item_id == item_id:
                to_take = min(remaining, slot.count)
                slot.count -= to_take
                remaining -= to_take
                if slot.count == 0:
                    self.slots[i] = None
                if remaining == 0:
                    break
        return True
