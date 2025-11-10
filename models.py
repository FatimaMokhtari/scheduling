"""
models.py
Core data models for the School Scheduling System
"""

from datetime import datetime, date
from typing import List, Dict, Optional, Tuple
import json
from dataclasses import dataclass, field, asdict


@dataclass
class Teacher:
    """
    Represents a teacher with contract, availability, and qualification data.
    """
    teacher_id: str
    name: str
    specialization: str
    qualified_courses: List[str]
    annual_contract: Dict
    availability: Dict[str, List[str]]  # day -> list of time slots
    status: str = "active"  # active, on_leave, removed, new
    date_added: str = None
    date_removed: Optional[str] = None
    
    def __post_init__(self):
        """Initialize computed fields"""
        if self.date_added is None:
            self.date_added = date.today().isoformat()
        
        # Ensure annual_contract has required fields
        if 'hours_completed_ytd' not in self.annual_contract:
            self.annual_contract['hours_completed_ytd'] = 0
        if 'taken_holidays' not in self.annual_contract:
            self.annual_contract['taken_holidays'] = []
    
    def is_available(self, day: str, time_slot: str, week_id: str) -> bool:
        """
        Check if teacher is available for a specific day and time slot.
        
        Args:
            day: Day of the week (e.g., "Monday")
            time_slot: Time slot (e.g., "08:00-10:00")
            week_id: Week identifier
        
        Returns:
            True if available, False otherwise
        """
        if self.status == "on_leave":
            return False
        
        if day not in self.availability:
            return False
        
        return time_slot in self.availability[day]
    
    def can_teach(self, course_id: str) -> bool:
        """
        Check if teacher is qualified to teach a specific course.
        
        Args:
            course_id: Course identifier
        
        Returns:
            True if qualified, False otherwise
        """
        return course_id in self.qualified_courses
    
    def add_hours(self, hours: float, week_id: str) -> None:
        """
        Add completed hours to teacher's record.
        
        Args:
            hours: Number of hours to add
            week_id: Week identifier
        """
        self.annual_contract['hours_completed_ytd'] += hours
    
    def get_remaining_annual_hours(self) -> float:
        """
        Get remaining hours needed to fulfill annual contract.
        
        Returns:
            Remaining hours
        """
        total = self.annual_contract['total_hours_per_year']
        completed = self.annual_contract['hours_completed_ytd']
        return total - completed
    
    def get_monthly_progress(self, month: str) -> float:
        """
        Get progress percentage for a specific month.
        
        Args:
            month: Month in format "YYYY-MM"
        
        Returns:
            Progress percentage (0-100)
        """
        if 'monthly_hour_targets' not in self.annual_contract:
            return 0.0
        
        target = self.annual_contract['monthly_hour_targets'].get(month, 0)
        if target == 0:
            return 0.0
        
        # This is simplified - in production, track monthly hours separately
        return (self.annual_contract['hours_completed_ytd'] / target) * 100
    
    def take_holiday(self, dates: List[str]) -> bool:
        """
        Record holiday dates for teacher.
        
        Args:
            dates: List of date strings
        
        Returns:
            True if holiday was recorded, False if exceeds allowance
        """
        current_days = len(self.annual_contract['taken_holidays'])
        allowed_days = self.annual_contract['allowed_holiday_days_per_year']
        
        if current_days + len(dates) > allowed_days:
            return False
        
        self.annual_contract['taken_holidays'].extend(dates)
        return True
    
    def get_available_slots(self, week) -> List[Tuple[str, str]]:
        """
        Get all available time slots for a given week.
        
        Args:
            week: Week object
        
        Returns:
            List of (day, time_slot) tuples
        """
        slots = []
        for day in week.working_days:
            if day in self.availability:
                for time_slot in self.availability[day]:
                    if time_slot in week.daily_time_slots:
                        slots.append((day, time_slot))
        return slots
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Teacher':
        """Create Teacher from dictionary"""
        return cls(**data)


@dataclass
class Course:
    """
    Represents a course with yearly hour requirements and progress tracking.
    """
    course_id: str
    name: str
    type: str  # theoretical or practical
    total_hours_per_year: int
    hours_completed_ytd: float = 0.0
    required_teacher_specializations: List[str] = field(default_factory=list)
    active: bool = True
    weekly_hour_recommendations: int = 4
    
    @property
    def hours_remaining(self) -> float:
        """Calculate remaining hours"""
        return self.total_hours_per_year - self.hours_completed_ytd
    
    def add_completed_hours(self, hours: float, week_id: str) -> None:
        """
        Add completed hours to course record.
        
        Args:
            hours: Number of hours to add
            week_id: Week identifier
        """
        self.hours_completed_ytd += hours
    
    def get_remaining_hours(self) -> float:
        """
        Get remaining hours for the course.
        
        Returns:
            Remaining hours
        """
        return max(0, self.hours_remaining)
    
    def get_completion_percentage(self) -> float:
        """
        Get course completion percentage.
        
        Returns:
            Completion percentage (0-100)
        """
        if self.total_hours_per_year == 0:
            return 0.0
        return (self.hours_completed_ytd / self.total_hours_per_year) * 100
    
    def calculate_weekly_target(self, weeks_remaining: int) -> float:
        """
        Calculate recommended hours per week based on remaining time.
        
        Args:
            weeks_remaining: Number of weeks left in the year
        
        Returns:
            Recommended hours per week
        """
        if weeks_remaining <= 0:
            return 0.0
        return self.hours_remaining / weeks_remaining
    
    def is_on_track(self, weeks_remaining: int) -> bool:
        """
        Check if course is on track to complete yearly hours.
        
        Args:
            weeks_remaining: Number of weeks left in the year
        
        Returns:
            True if on track, False if behind schedule
        """
        if weeks_remaining <= 0:
            return self.hours_remaining <= 0
        
        target = self.calculate_weekly_target(weeks_remaining)
        return target <= self.weekly_hour_recommendations * 1.2
    
    def get_urgency_score(self, weeks_remaining: int) -> float:
        """
        Calculate urgency score for prioritization.
        Higher score = more urgent
        
        Args:
            weeks_remaining: Number of weeks left in the year
        
        Returns:
            Urgency score
        """
        if weeks_remaining <= 0 or self.weekly_hour_recommendations == 0:
            return 999.0 if self.hours_remaining > 0 else 0.0
        
        weekly_target = self.calculate_weekly_target(weeks_remaining)
        return weekly_target / self.weekly_hour_recommendations
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Course':
        """Create Course from dictionary"""
        return cls(**data)


@dataclass
class Week:
    """
    Represents a specific week with its constraints and context.
    """
    week_id: str  # Format: YYYY-WXX
    week_number: int
    year: int
    start_date: str
    end_date: str
    working_days: List[str]
    holidays: List[str] = field(default_factory=list)
    daily_time_slots: List[str] = field(default_factory=list)
    teachers_on_leave: List[str] = field(default_factory=list)
    active_courses: List[str] = field(default_factory=list)
    status: str = "planned"  # planned, scheduled, completed
    
    def get_total_available_slots(self) -> int:
        """
        Calculate total number of available time slots for the week.
        
        Returns:
            Total slots
        """
        working_days_count = len([d for d in self.working_days if d not in self.holidays])
        return working_days_count * len(self.daily_time_slots)
    
    def is_working_day(self, day: str) -> bool:
        """
        Check if a specific day is a working day.
        
        Args:
            day: Day name (e.g., "Monday")
        
        Returns:
            True if working day, False otherwise
        """
        return day in self.working_days and day not in self.holidays
    
    def get_available_days(self) -> List[str]:
        """
        Get list of available working days (excluding holidays).
        
        Returns:
            List of day names
        """
        return [day for day in self.working_days if day not in self.holidays]
    
    def get_weeks_remaining_in_year(self) -> int:
        """
        Calculate weeks remaining in the academic year.
        Assumes academic year has ~40 working weeks.
        
        Returns:
            Number of weeks remaining
        """
        # Simplified calculation - in production, use actual academic calendar
        total_weeks = 40
        return max(0, total_weeks - self.week_number)
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Week':
        """Create Week from dictionary"""
        return cls(**data)


@dataclass
class ScheduleEntry:
    """
    Represents a single scheduled class session.
    """
    schedule_id: str
    week_id: str
    day: str
    time_slot: str
    teacher_id: str
    course_id: str
    hours: float
    room: Optional[str] = None
    status: str = "scheduled"  # scheduled, completed, cancelled
    created_at: str = None
    
    def __post_init__(self):
        """Initialize created_at if not provided"""
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
    
    def conflicts_with(self, other: 'ScheduleEntry') -> bool:
        """
        Check if this entry conflicts with another entry.
        
        Args:
            other: Another ScheduleEntry
        
        Returns:
            True if there's a conflict, False otherwise
        """
        # Same teacher, same time
        if (self.teacher_id == other.teacher_id and 
            self.day == other.day and 
            self.time_slot == other.time_slot and
            self.week_id == other.week_id):
            return True
        
        # Same room, same time (if rooms are specified)
        if (self.room and other.room and 
            self.room == other.room and 
            self.day == other.day and 
            self.time_slot == other.time_slot and
            self.week_id == other.week_id):
            return True
        
        return False
    
    def validate(self) -> Tuple[bool, List[str]]:
        """
        Validate the schedule entry.
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        if not self.teacher_id:
            errors.append("Teacher ID is required")
        
        if not self.course_id:
            errors.append("Course ID is required")
        
        if self.hours <= 0:
            errors.append("Hours must be positive")
        
        if not self.day:
            errors.append("Day is required")
        
        if not self.time_slot:
            errors.append("Time slot is required")
        
        return len(errors) == 0, errors
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization"""
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'ScheduleEntry':
        """Create ScheduleEntry from dictionary"""
        return cls(**data)


def parse_time_slot(time_slot: str) -> Tuple[int, int, int, int]:
    """
    Parse a time slot string into hours and minutes.
    
    Args:
        time_slot: Time slot in format "HH:MM-HH:MM"
    
    Returns:
        Tuple of (start_hour, start_min, end_hour, end_min)
    """
    start, end = time_slot.split('-')
    start_hour, start_min = map(int, start.split(':'))
    end_hour, end_min = map(int, end.split(':'))
    return start_hour, start_min, end_hour, end_min


def calculate_hours_from_slot(time_slot: str) -> float:
    """
    Calculate duration in hours from a time slot.
    
    Args:
        time_slot: Time slot in format "HH:MM-HH:MM"
    
    Returns:
        Duration in hours
    """
    start_hour, start_min, end_hour, end_min = parse_time_slot(time_slot)
    start_total = start_hour * 60 + start_min
    end_total = end_hour * 60 + end_min
    duration_minutes = end_total - start_total
    return duration_minutes / 60.0
