import json
from pathlib import Path
from typing import List, Dict, Any


class Level:
      
    def __init__(self, level_id: int, start: List[List[str]], difficulty: str = "medium"):
        self.id = level_id
        self.start = tuple(tuple(tube) for tube in start)
        self.difficulty = difficulty
    
    def __repr__(self):
        return f"Level(id={self.id}, difficulty={self.difficulty}, start={self.start})"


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
        
        for difficulty, level_list in data['levels'].items():
            for level_data in level_list:
                level_id = level_data['id']
                start = level_data['start']
                self.levels[level_id] = Level(level_id, start, difficulty)
        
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
        
        if not isinstance(data['levels'], dict):
            raise KeyError("'levels' must be a dictionary with difficulty keys")
        
        for difficulty, level_list in data['levels'].items():
            if not isinstance(level_list, list):
                raise KeyError(f"Levels under '{difficulty}' must be a list")
            
            for i, level in enumerate(level_list):
                required_fields = {'id', 'start'}
                if not all(field in level for field in required_fields):
                    raise KeyError(
                        f"Level {i} under '{difficulty}' missing required fields. "
                        f"Expected: {required_fields}, Got: {set(level.keys())}"
                    )
