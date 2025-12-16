
from dataclasses import dataclass

@dataclass
class DayNightCycle:
    """Manages the day/night cycle"""
    time: float = 0.0  # 0-24 (hours)
    day_length: float = 600.0  # Seconds for a full day
    
    @property
    def is_night(self) -> bool:
        return self.time >= 19.0 or self.time < 5.0
    
    @property
    def is_day(self) -> bool:
        return not self.is_night
    
    @property
    def light_level(self) -> float:
        """Returns light level 0.0 to 1.0"""
        if 6.0 <= self.time < 18.0:
            return 1.0  # Full day
        elif 18.0 <= self.time < 20.0:
            # Sunset
            return 1.0 - (self.time - 18.0) / 2.0 * 0.7
        elif 20.0 <= self.time or self.time < 4.0:
            return 0.3  # Night
        elif 4.0 <= self.time < 6.0:
            # Sunrise
            return 0.3 + (self.time - 4.0) / 2.0 * 0.7
        return 1.0
    
    def update(self, dt: float):
        """Update time by delta seconds"""
        self.time += (dt / self.day_length) * 24.0
        if self.time >= 24.0:
            self.time -= 24.0
    
    def get_overlay_color(self) -> tuple:
        """Returns RGBA overlay color for lighting effect"""
        level = self.light_level
        darkness = int((1.0 - level) * 180)
        # Night is blue-tinted
        if self.is_night:
            return (0, 0, 50, darkness)
        return (0, 0, 0, darkness)
    
    def get_time_string(self) -> str:
        hours = int(self.time)
        minutes = int((self.time % 1) * 60)
        return f"{hours:02d}:{minutes:02d}"
