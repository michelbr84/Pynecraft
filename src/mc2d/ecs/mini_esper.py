
from typing import Type, TypeVar, List, Tuple, Optional, Any
import time

T = TypeVar('T')

class Processor:
    world: 'World'
    def process(self, dt: float):
        pass

class World:
    def __init__(self):
        self._next_entity_id = 0
        self._components = {} # Type -> {EntityID -> Component}
        self._entities = {} # EntityID -> {Type -> Component}
        self._processors = []
        self._dead_entities = set()

    def create_entity(self, *components) -> int:
        entity = self._next_entity_id
        self._next_entity_id += 1
        self._entities[entity] = {}
        for component in components:
            self.add_component(entity, component)
        return entity

    def delete_entity(self, entity: int):
        self._dead_entities.add(entity)

    def add_component(self, entity: int, component: Any):
        comp_type = type(component)
        if comp_type not in self._components:
            self._components[comp_type] = {}
        self._components[comp_type][entity] = component
        
        if entity not in self._entities:
            self._entities[entity] = {}
        self._entities[entity][comp_type] = component

    def remove_component(self, entity: int, comp_type: Type[T]):
        if comp_type in self._components and entity in self._components[comp_type]:
            del self._components[comp_type][entity]
            if entity in self._entities and comp_type in self._entities[entity]:
                del self._entities[entity][comp_type]

    def get_component(self, entity: int, comp_type: Type[T]) -> T:
        return self._components[comp_type][entity]

    def try_component(self, entity: int, comp_type: Type[T]) -> Optional[T]:
        if comp_type in self._components and entity in self._components[comp_type]:
            return self._components[comp_type][entity]
        return None

    def get_components(self, *component_types: Type) -> List[Tuple[int, List[Any]]]:
        if not component_types:
            return []
        
        # Get entities that have the first component
        first_type = component_types[0]
        if first_type not in self._components:
            return []
            
        entities = set(self._components[first_type].keys())
        
        # Intersect with other types
        for comp_type in component_types[1:]:
            if comp_type not in self._components:
                return []
            entities &= set(self._components[comp_type].keys())
            
        result = []
        for entity in entities:
            comps = [self._components[t][entity] for t in component_types]
            if len(comps) == 1:
                result.append((entity, comps[0])) # Helper for single component unpacking if needed, but standard esper returns list if multiple?
                # Wait, standard esper: get_components(A, B) -> [(ent, [a, b]), ...]
                # get_component(A) -> [(ent, a), ...]
            else:
                result.append((entity, comps))
        
        # Fix format to match standard esper behavior roughly
        # For get_components(A, B): List of (Entity, [A_instance, B_instance])
        # For get_components(A): List of (Entity, A_instance)
        
        final_res = []
        for entity in entities:
             comps = [self._components[t][entity] for t in component_types]
             if len(comps) == 1:
                 final_res.append((entity, comps[0]))
             else:
                 final_res.append((entity, comps))
        return final_res

    def add_processor(self, processor: Processor, priority=0):
        processor.world = self
        self._processors.append(processor)
        # Sort by priority if needed (not implemented here)

    def process(self, dt: float):
        for processor in self._processors:
            processor.process(dt)
        
        # Cleanup dead entities
        if self._dead_entities:
            for entity in self._dead_entities:
                if entity in self._entities:
                    for comp_type in list(self._entities[entity].keys()):
                        self.remove_component(entity, comp_type)
                    del self._entities[entity]
            self._dead_entities.clear()
