"""
data_store.py
Data persistence layer for the School Scheduling System
Handles loading and saving data to JSON files
"""

import json
import os
from typing import Dict, List, Optional
from pathlib import Path
from models import Teacher, Course, Week, ScheduleEntry


class DataStore:
    """
    Handles data persistence using JSON files.
    Can be easily extended to use SQLite or other databases.
    """
    
    def __init__(self, data_dir: str = "data"):
        """
        Initialize the data store.
        
        Args:
            data_dir: Directory where data files are stored
        """
        self.data_dir = Path(data_dir)
        self._ensure_directories()
    
    def _ensure_directories(self):
        """Create necessary directories if they don't exist"""
        self.data_dir.mkdir(exist_ok=True)
        (self.data_dir / "weeks").mkdir(exist_ok=True)
        (self.data_dir / "schedules").mkdir(exist_ok=True)
        (self.data_dir / "summaries").mkdir(exist_ok=True)
    
    def save_teachers(self, teachers: Dict[str, Teacher]) -> None:
        """
        Save teachers to JSON file.
        
        Args:
            teachers: Dictionary of teacher_id -> Teacher
        """
        data = {tid: teacher.to_dict() for tid, teacher in teachers.items()}
        file_path = self.data_dir / "teachers.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def load_teachers(self) -> Dict[str, Teacher]:
        """
        Load teachers from JSON file.
        
        Returns:
            Dictionary of teacher_id -> Teacher
        """
        file_path = self.data_dir / "teachers.json"
        if not file_path.exists():
            return {}
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return {tid: Teacher.from_dict(tdata) for tid, tdata in data.items()}
    
    def save_courses(self, courses: Dict[str, Course]) -> None:
        """
        Save courses to JSON file.
        
        Args:
            courses: Dictionary of course_id -> Course
        """
        data = {cid: course.to_dict() for cid, course in courses.items()}
        file_path = self.data_dir / "courses.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def load_courses(self) -> Dict[str, Course]:
        """
        Load courses from JSON file.
        
        Returns:
            Dictionary of course_id -> Course
        """
        file_path = self.data_dir / "courses.json"
        if not file_path.exists():
            return {}
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return {cid: Course.from_dict(cdata) for cid, cdata in data.items()}
    
    def save_week(self, week: Week) -> None:
        """
        Save a week to JSON file.
        
        Args:
            week: Week object
        """
        file_path = self.data_dir / "weeks" / f"{week.week_id}.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(week.to_dict(), f, indent=2, ensure_ascii=False)
    
    def load_week(self, week_id: str) -> Optional[Week]:
        """
        Load a specific week from JSON file.
        
        Args:
            week_id: Week identifier
        
        Returns:
            Week object or None if not found
        """
        file_path = self.data_dir / "weeks" / f"{week_id}.json"
        if not file_path.exists():
            return None
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return Week.from_dict(data)
    
    def load_all_weeks(self) -> Dict[str, Week]:
        """
        Load all weeks from JSON files.
        
        Returns:
            Dictionary of week_id -> Week
        """
        weeks = {}
        weeks_dir = self.data_dir / "weeks"
        
        if not weeks_dir.exists():
            return weeks
        
        for file_path in weeks_dir.glob("*.json"):
            week_id = file_path.stem
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            weeks[week_id] = Week.from_dict(data)
        
        return weeks
    
    def save_schedule(self, week_id: str, schedule: List[ScheduleEntry]) -> None:
        """
        Save a schedule for a specific week.
        
        Args:
            week_id: Week identifier
            schedule: List of ScheduleEntry objects
        """
        data = [entry.to_dict() for entry in schedule]
        file_path = self.data_dir / "schedules" / f"{week_id}.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def load_schedule(self, week_id: str) -> List[ScheduleEntry]:
        """
        Load schedule for a specific week.
        
        Args:
            week_id: Week identifier
        
        Returns:
            List of ScheduleEntry objects
        """
        file_path = self.data_dir / "schedules" / f"{week_id}.json"
        if not file_path.exists():
            return []
        
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return [ScheduleEntry.from_dict(entry) for entry in data]
    
    def load_all_schedules(self) -> Dict[str, List[ScheduleEntry]]:
        """
        Load all schedules from JSON files.
        
        Returns:
            Dictionary of week_id -> List[ScheduleEntry]
        """
        schedules = {}
        schedules_dir = self.data_dir / "schedules"
        
        if not schedules_dir.exists():
            return schedules
        
        for file_path in schedules_dir.glob("*.json"):
            week_id = file_path.stem
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            schedules[week_id] = [ScheduleEntry.from_dict(entry) for entry in data]
        
        return schedules
    
    def save_summary(self, week_id: str, summary: Dict) -> None:
        """
        Save a weekly summary.
        
        Args:
            week_id: Week identifier
            summary: Summary dictionary
        """
        file_path = self.data_dir / "summaries" / f"{week_id}.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
    
    def load_summary(self, week_id: str) -> Optional[Dict]:
        """
        Load summary for a specific week.
        
        Args:
            week_id: Week identifier
        
        Returns:
            Summary dictionary or None if not found
        """
        file_path = self.data_dir / "summaries" / f"{week_id}.json"
        if not file_path.exists():
            return None
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def save_config(self, config: Dict) -> None:
        """
        Save system configuration.
        
        Args:
            config: Configuration dictionary
        """
        file_path = self.data_dir / "config.json"
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    
    def load_config(self) -> Dict:
        """
        Load system configuration.
        
        Returns:
            Configuration dictionary
        """
        file_path = self.data_dir / "config.json"
        if not file_path.exists():
            return {
                'current_year': 2025,
                'academic_year_start': '2025-09-01',
                'academic_year_end': '2026-06-30',
                'total_academic_weeks': 40
            }
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def backup_data(self, backup_dir: str) -> None:
        """
        Create a backup of all data.
        
        Args:
            backup_dir: Directory for backup files
        """
        import shutil
        from datetime import datetime
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = Path(backup_dir) / f"backup_{timestamp}"
        shutil.copytree(self.data_dir, backup_path)
        print(f"Backup created at: {backup_path}")
    
    def clear_all_data(self) -> None:
        """
        WARNING: Delete all data files. Use with caution!
        """
        import shutil
        if self.data_dir.exists():
            shutil.rmtree(self.data_dir)
        self._ensure_directories()
