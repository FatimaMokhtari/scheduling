"""
schedule_manager.py
Main orchestrator for the entire scheduling system
"""

from typing import Dict, List, Tuple, Optional
from datetime import datetime, date
from models import Teacher, Course, Week, ScheduleEntry
from data_store import DataStore
from scheduling_engine import SchedulingEngine
from report_generator import ReportGenerator


class ScheduleManager:
    """
    Main orchestrator for the entire scheduling system.
    Manages teachers, courses, weeks, and coordinates scheduling operations.
    """
    
    def __init__(self, data_dir: str = "data"):
        """
        Initialize the schedule manager.
        
        Args:
            data_dir: Directory for data storage
        """
        self.data_store = DataStore(data_dir)
        self.teachers: Dict[str, Teacher] = {}
        self.courses: Dict[str, Course] = {}
        self.weeks: Dict[str, Week] = {}
        self.schedules: Dict[str, List[ScheduleEntry]] = {}
        self.config: Dict = {}
        self.current_year: int = 2025
        
        # Load existing data
        self.load_all_data()
    
    def load_all_data(self) -> None:
        """Load all data from storage"""
        print("Loading data from storage...")
        self.teachers = self.data_store.load_teachers()
        self.courses = self.data_store.load_courses()
        self.weeks = self.data_store.load_all_weeks()
        self.schedules = self.data_store.load_all_schedules()
        self.config = self.data_store.load_config()
        self.current_year = self.config.get('current_year', 2025)
        print(f"Loaded: {len(self.teachers)} teachers, {len(self.courses)} courses, {len(self.weeks)} weeks")
    
    def save_all_data(self) -> None:
        """Save all data to storage"""
        print("Saving data to storage...")
        self.data_store.save_teachers(self.teachers)
        self.data_store.save_courses(self.courses)
        self.data_store.save_config(self.config)
        print("Data saved successfully")
    
    def add_teacher(self, teacher_data: Dict) -> Teacher:
        """
        Add a new teacher to the system.
        
        Args:
            teacher_data: Dictionary with teacher information
        
        Returns:
            Created Teacher object
        """
        teacher = Teacher(**teacher_data)
        self.teachers[teacher.teacher_id] = teacher
        self.data_store.save_teachers(self.teachers)
        print(f"Added teacher: {teacher.name} ({teacher.teacher_id})")
        return teacher
    
    def update_teacher(self, teacher_id: str, updates: Dict) -> Optional[Teacher]:
        """
        Update teacher information.
        
        Args:
            teacher_id: Teacher identifier
            updates: Dictionary with fields to update
        
        Returns:
            Updated Teacher object or None if not found
        """
        if teacher_id not in self.teachers:
            print(f"Teacher {teacher_id} not found")
            return None
        
        teacher = self.teachers[teacher_id]
        for key, value in updates.items():
            if hasattr(teacher, key):
                setattr(teacher, key, value)
        
        self.data_store.save_teachers(self.teachers)
        print(f"Updated teacher: {teacher.name}")
        return teacher
    
    def remove_teacher(self, teacher_id: str, week_id: str) -> bool:
        """
        Mark a teacher as removed (soft delete).
        
        Args:
            teacher_id: Teacher identifier
            week_id: Week when teacher was removed
        
        Returns:
            True if successful, False otherwise
        """
        if teacher_id not in self.teachers:
            return False
        
        teacher = self.teachers[teacher_id]
        teacher.status = "removed"
        teacher.date_removed = date.today().isoformat()
        
        self.data_store.save_teachers(self.teachers)
        print(f"Removed teacher: {teacher.name}")
        return True
    
    def add_course(self, course_data: Dict) -> Course:
        """
        Add a new course to the system.
        
        Args:
            course_data: Dictionary with course information
        
        Returns:
            Created Course object
        """
        course = Course(**course_data)
        self.courses[course.course_id] = course
        self.data_store.save_courses(self.courses)
        print(f"Added course: {course.name} ({course.course_id})")
        return course
    
    def update_course(self, course_id: str, updates: Dict) -> Optional[Course]:
        """
        Update course information.
        
        Args:
            course_id: Course identifier
            updates: Dictionary with fields to update
        
        Returns:
            Updated Course object or None if not found
        """
        if course_id not in self.courses:
            print(f"Course {course_id} not found")
            return None
        
        course = self.courses[course_id]
        for key, value in updates.items():
            if hasattr(course, key):
                setattr(course, key, value)
        
        self.data_store.save_courses(self.courses)
        print(f"Updated course: {course.name}")
        return course
    
    def create_new_week(self, week_data: Dict) -> Week:
        """
        Create a new week for scheduling.
        
        Args:
            week_data: Dictionary with week information
        
        Returns:
            Created Week object
        """
        week = Week(**week_data)
        self.weeks[week.week_id] = week
        self.data_store.save_week(week)
        print(f"Created week: {week.week_id}")
        return week
    
    def update_week(self, week_id: str, updates: Dict) -> Optional[Week]:
        """
        Update week information.
        
        Args:
            week_id: Week identifier
            updates: Dictionary with fields to update
        
        Returns:
            Updated Week object or None if not found
        """
        if week_id not in self.weeks:
            print(f"Week {week_id} not found")
            return None
        
        week = self.weeks[week_id]
        for key, value in updates.items():
            if hasattr(week, key):
                setattr(week, key, value)
        
        self.data_store.save_week(week)
        print(f"Updated week: {week.week_id}")
        return week
    
    def update_teacher_status(self, teacher_id: str, status: str, week_id: str) -> bool:
        """
        Update teacher status for a specific week.
        
        Args:
            teacher_id: Teacher identifier
            status: New status (active/on_leave)
            week_id: Week identifier
        
        Returns:
            True if successful, False otherwise
        """
        if teacher_id not in self.teachers:
            return False
        
        teacher = self.teachers[teacher_id]
        teacher.status = status
        
        # If on leave, add to week's leave list
        if status == "on_leave" and week_id in self.weeks:
            week = self.weeks[week_id]
            if teacher_id not in week.teachers_on_leave:
                week.teachers_on_leave.append(teacher_id)
                self.data_store.save_week(week)
        
        self.data_store.save_teachers(self.teachers)
        return True
    
    def generate_weekly_schedule(self, week_id: str) -> Tuple[List[ScheduleEntry], Dict]:
        """
        Generate a schedule for a specific week.
        
        Args:
            week_id: Week identifier
        
        Returns:
            Tuple of (schedule_entries, statistics)
        """
        if week_id not in self.weeks:
            raise ValueError(f"Week {week_id} not found")
        
        week = self.weeks[week_id]
        
        # Create scheduling engine
        engine = SchedulingEngine(self.teachers, self.courses, week)
        
        # Generate schedule
        schedule = engine.generate_schedule()
        
        # Get statistics
        stats = engine.get_scheduling_statistics()
        
        # Check for conflicts
        conflicts = engine.detect_conflicts()
        if conflicts:
            print(f"\n⚠ WARNING: {len(conflicts)} conflicts detected!")
            for conflict in conflicts:
                print(f"  - {conflict}")
        
        # Store schedule
        self.schedules[week_id] = schedule
        self.data_store.save_schedule(week_id, schedule)
        
        # Generate and save summary
        report_gen = ReportGenerator(self.teachers, self.courses)
        summary = report_gen.generate_weekly_summary(week, schedule)
        summary['warnings'] = engine.warnings
        summary['conflicts'] = conflicts
        self.data_store.save_summary(week_id, summary)
        
        return schedule, stats
    
    def approve_schedule(self, week_id: str) -> bool:
        """
        Approve and finalize a schedule.
        Updates all teacher and course hour counters.
        
        Args:
            week_id: Week identifier
        
        Returns:
            True if successful, False otherwise
        """
        if week_id not in self.schedules:
            print(f"No schedule found for week {week_id}")
            return False
        
        schedule = self.schedules[week_id]
        
        # Update teacher hours
        teacher_hours = {}
        for entry in schedule:
            if entry.teacher_id not in teacher_hours:
                teacher_hours[entry.teacher_id] = 0
            teacher_hours[entry.teacher_id] += entry.hours
        
        for teacher_id, hours in teacher_hours.items():
            if teacher_id in self.teachers:
                self.teachers[teacher_id].add_hours(hours, week_id)
        
        # Update course hours
        course_hours = {}
        for entry in schedule:
            if entry.course_id not in course_hours:
                course_hours[entry.course_id] = 0
            course_hours[entry.course_id] += entry.hours
        
        for course_id, hours in course_hours.items():
            if course_id in self.courses:
                self.courses[course_id].add_completed_hours(hours, week_id)
        
        # Update week status
        if week_id in self.weeks:
            self.weeks[week_id].status = "scheduled"
            self.data_store.save_week(self.weeks[week_id])
        
        # Save all changes
        self.data_store.save_teachers(self.teachers)
        self.data_store.save_courses(self.courses)
        
        print(f"Schedule approved for week {week_id}")
        print(f"Updated hours for {len(teacher_hours)} teachers and {len(course_hours)} courses")
        
        return True
    
    def mark_week_completed(self, week_id: str) -> bool:
        """
        Mark a week as completed.
        
        Args:
            week_id: Week identifier
        
        Returns:
            True if successful, False otherwise
        """
        if week_id not in self.weeks:
            return False
        
        week = self.weeks[week_id]
        week.status = "completed"
        self.data_store.save_week(week)
        
        print(f"Week {week_id} marked as completed")
        return True
    
    def get_year_progress_report(self) -> Dict:
        """
        Get overall progress report for the year.
        
        Returns:
            Dictionary with progress information
        """
        report = {
            'year': self.current_year,
            'total_teachers': len(self.teachers),
            'active_teachers': len([t for t in self.teachers.values() if t.status == "active"]),
            'total_courses': len(self.courses),
            'active_courses': len([c for c in self.courses.values() if c.active]),
            'total_weeks_scheduled': len(self.weeks),
            'course_progress': {},
            'teacher_progress': {}
        }
        
        # Course progress
        for course_id, course in self.courses.items():
            report['course_progress'][course_id] = {
                'name': course.name,
                'completion_percentage': course.get_completion_percentage(),
                'hours_completed': course.hours_completed_ytd,
                'hours_remaining': course.hours_remaining
            }
        
        # Teacher progress
        for teacher_id, teacher in self.teachers.items():
            if teacher.status == "active":
                contract = teacher.annual_contract
                report['teacher_progress'][teacher_id] = {
                    'name': teacher.name,
                    'hours_completed': contract['hours_completed_ytd'],
                    'hours_remaining': teacher.get_remaining_annual_hours(),
                    'progress_percentage': (contract['hours_completed_ytd'] / 
                                          contract['total_hours_per_year'] * 100)
                }
        
        return report
    
    def validate_weekly_input(self, data: Dict) -> Tuple[bool, List[str]]:
        """
        Validate weekly input data before processing.
        
        Args:
            data: Dictionary with weekly input data
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Check required fields
        required_fields = ['week_id', 'working_days', 'daily_time_slots', 'active_courses']
        for field in required_fields:
            if field not in data:
                errors.append(f"Missing required field: {field}")
        
        # Validate teachers on leave
        if 'teachers_on_leave' in data:
            for teacher_id in data['teachers_on_leave']:
                if teacher_id not in self.teachers:
                    errors.append(f"Teacher on leave not found: {teacher_id}")
        
        # Validate active courses
        if 'active_courses' in data:
            for course_id in data['active_courses']:
                if course_id not in self.courses:
                    errors.append(f"Active course not found: {course_id}")
        
        # Validate time slots format
        if 'daily_time_slots' in data:
            for slot in data['daily_time_slots']:
                if '-' not in slot or ':' not in slot:
                    errors.append(f"Invalid time slot format: {slot}")
        
        return len(errors) == 0, errors
    
    def generate_reports(self, week_id: str) -> Dict[str, str]:
        """
        Generate all reports for a week.
        
        Args:
            week_id: Week identifier
        
        Returns:
            Dictionary with report names and content
        """
        if week_id not in self.weeks or week_id not in self.schedules:
            return {}
        
        week = self.weeks[week_id]
        schedule = self.schedules[week_id]
        
        report_gen = ReportGenerator(self.teachers, self.courses)
        
        reports = {
            'timetable': report_gen.generate_weekly_timetable(week, schedule),
            'detailed_schedule': report_gen.generate_detailed_schedule(week, schedule),
            'summary': report_gen.format_summary_report(
                self.data_store.load_summary(week_id) or 
                report_gen.generate_weekly_summary(week, schedule)
            )
        }
        
        return reports
    
    def export_schedule_csv(self, week_id: str, filename: str) -> bool:
        """
        Export schedule to CSV file.
        
        Args:
            week_id: Week identifier
            filename: Output filename
        
        Returns:
            True if successful, False otherwise
        """
        if week_id not in self.weeks or week_id not in self.schedules:
            return False
        
        week = self.weeks[week_id]
        schedule = self.schedules[week_id]
        
        report_gen = ReportGenerator(self.teachers, self.courses)
        report_gen.export_to_csv(week, schedule, filename)
        
        return True
    
    def get_teacher_schedule(self, teacher_id: str, week_id: str) -> List[ScheduleEntry]:
        """
        Get schedule entries for a specific teacher in a week.
        
        Args:
            teacher_id: Teacher identifier
            week_id: Week identifier
        
        Returns:
            List of ScheduleEntry objects
        """
        if week_id not in self.schedules:
            return []
        
        return [entry for entry in self.schedules[week_id] 
                if entry.teacher_id == teacher_id]
    
    def get_course_schedule(self, course_id: str, week_id: str) -> List[ScheduleEntry]:
        """
        Get schedule entries for a specific course in a week.
        
        Args:
            course_id: Course identifier
            week_id: Week identifier
        
        Returns:
            List of ScheduleEntry objects
        """
        if week_id not in self.schedules:
            return []
        
        return [entry for entry in self.schedules[week_id] 
                if entry.course_id == course_id]
