import json
from pathlib import Path
from typing import List, Dict, Any


class Level:
      
    def __init__(self, level_id: int, start: List[List[str]]):
        self.id = level_id
        self.start = tuple(tuple(tube) for tube in start)
    
    def __repr__(self):
        return f"Level(id={self.id}, start={self.start})"


class LevelParser:
    
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.levels: Dict[int, Level] = {}
        self.parse()
    
    def parse(self) -> Dict[int, Level]:
        if not self.file_path.exists():
            raise FileNotFoundError(f"Level file not found: {self.file_path}")
        
        with open(self.file_path, 'r') as f:
            data = json.load(f)
        
        self._validate_json_structure(data)
        
        for level_data in data['levels']:
            level_id = level_data['id']
            start = level_data['start']
            self.levels[level_id] = Level(level_id, start)
        
        return self.levels
    
    def get_level(self, level_id: int) -> Level:
        if not self.levels:
            self.parse()
        
        if level_id not in self.levels:
            raise KeyError(f"Level {level_id} not found")
        
        return self.levels[level_id]
    
    
    def get_all_levels(self) -> Dict[int, Level]:
        if not self.levels:
            self.parse()
        
        return self.levels
    
    
    @staticmethod
    def _validate_json_structure(data: Dict[str, Any]) -> None:
        if 'levels' not in data:
            raise KeyError("JSON must contain 'levels' key")
        
        if not isinstance(data['levels'], list):
            raise TypeError("'levels' must be a list of level objects")
        
        for i, level in enumerate(data['levels']):
            required_fields = {'id', 'start'}
            if not all(field in level for field in required_fields):
                raise KeyError(
                    f"Level {i} missing required fields. "
                    f"Expected: {required_fields}, Got: {set(level.keys())}"
                )
