"""
scheduling_engine.py
Core scheduling algorithm with constraint satisfaction and optimization
"""

from typing import List, Dict, Tuple, Optional
from collections import defaultdict
import random
from models import Teacher, Course, Week, ScheduleEntry, calculate_hours_from_slot


class SchedulingEngine:
    """
    Core scheduling algorithm with constraint satisfaction.
    Uses a greedy algorithm with backtracking for optimization.
    """
    
    def __init__(self, teachers: Dict[str, Teacher], courses: Dict[str, Course], week: Week):
        """
        Initialize the scheduling engine.
        
        Args:
            teachers: Dictionary of teacher_id -> Teacher
            courses: Dictionary of course_id -> Course
            week: Week object to schedule
        """
        self.teachers = teachers
        self.courses = courses
        self.week = week
        self.schedule: List[ScheduleEntry] = []
        self.teacher_workload: Dict[str, float] = defaultdict(float)
        self.course_hours_scheduled: Dict[str, float] = defaultdict(float)
        self.conflicts: List[Dict] = []
        self.warnings: List[str] = []
    
    def generate_schedule(self) -> List[ScheduleEntry]:
        """
        Generate a complete schedule for the week.
        
        Returns:
            List of ScheduleEntry objects
        """
        print(f"\n{'='*60}")
        print(f"Generating schedule for {self.week.week_id}")
        print(f"{'='*60}\n")
        
        # Reset state
        self.schedule = []
        self.teacher_workload = defaultdict(float)
        self.course_hours_scheduled = defaultdict(float)
        self.conflicts = []
        self.warnings = []
        
        # Step 1: Get active teachers
        active_teachers = self._get_active_teachers()
        print(f"Active teachers: {len(active_teachers)}")
        
        # Step 2: Get active courses
        active_courses = self._get_active_courses()
        print(f"Active courses: {len(active_courses)}")
        
        if not active_teachers:
            self.warnings.append("No active teachers available for scheduling")
            return self.schedule
        
        if not active_courses:
            self.warnings.append("No active courses to schedule")
            return self.schedule
        
        # Step 3: Prioritize courses
        prioritized_courses = self._prioritize_courses(active_courses)
        print(f"\nCourse Priority Order:")
        for i, course in enumerate(prioritized_courses, 1):
            urgency = course.get_urgency_score(self.week.get_weeks_remaining_in_year())
            print(f"  {i}. {course.name} (Urgency: {urgency:.2f}, Remaining: {course.hours_remaining}h)")
        
        # Step 4: Create schedule
        schedule_counter = 0
        for course in prioritized_courses:
            target_hours = self._calculate_target_hours_for_week(course)
            print(f"\nScheduling {course.name}: Target {target_hours}h this week")
            
            hours_scheduled = 0.0
            attempts = 0
            max_attempts = 20
            
            while hours_scheduled < target_hours and attempts < max_attempts:
                attempts += 1
                
                # Find best slot for this course
                slot_found = self._schedule_next_slot(course, active_teachers)
                
                if slot_found:
                    hours_scheduled += slot_found['hours']
                    schedule_counter += 1
                    print(f"  ✓ Scheduled {slot_found['hours']}h on {slot_found['day']} {slot_found['time_slot']} with {slot_found['teacher_name']}")
                else:
                    # No more available slots for this course
                    break
            
            if hours_scheduled < target_hours:
                shortfall = target_hours - hours_scheduled
                self.warnings.append(
                    f"Could only schedule {hours_scheduled}h for {course.name}, "
                    f"short by {shortfall}h"
                )
        
        print(f"\n{'='*60}")
        print(f"Schedule generation complete: {len(self.schedule)} entries created")
        print(f"{'='*60}\n")
        
        return self.schedule
    
    def _get_active_teachers(self) -> List[Teacher]:
        """Get list of active teachers for this week"""
        active = []
        for teacher in self.teachers.values():
            if teacher.status == "active" and teacher.teacher_id not in self.week.teachers_on_leave:
                active.append(teacher)
        return active
    
    def _get_active_courses(self) -> List[Course]:
        """Get list of active courses for this week"""
        active = []
        for course_id in self.week.active_courses:
            if course_id in self.courses:
                course = self.courses[course_id]
                if course.active and course.hours_remaining > 0:
                    active.append(course)
        return active
    
    def _prioritize_courses(self, courses: List[Course]) -> List[Course]:
        """
        Prioritize courses based on urgency.
        
        Args:
            courses: List of courses to prioritize
        
        Returns:
            Sorted list of courses (highest priority first)
        """
        weeks_remaining = self.week.get_weeks_remaining_in_year()
        
        # Calculate urgency scores
        course_priorities = []
        for course in courses:
            urgency = course.get_urgency_score(weeks_remaining)
            course_priorities.append((urgency, course))
        
        # Sort by urgency (descending)
        course_priorities.sort(key=lambda x: x[0], reverse=True)
        
        return [course for _, course in course_priorities]
    
    def _calculate_target_hours_for_week(self, course: Course) -> float:
        """
        Calculate target hours to schedule for a course this week.
        
        Args:
            course: Course object
        
        Returns:
            Target hours for the week
        """
        weeks_remaining = self.week.get_weeks_remaining_in_year()
        
        if weeks_remaining <= 0:
            return course.hours_remaining
        
        # Calculate ideal hours per week
        ideal_hours = course.hours_remaining / weeks_remaining
        
        # Cap at recommended weekly hours (with 20% flexibility)
        max_hours = course.weekly_hour_recommendations * 1.2
        
        # But ensure at least 2 hours if course is active
        min_hours = 2.0 if course.hours_remaining > 0 else 0
        
        target = max(min_hours, min(ideal_hours, max_hours))
        
        # Round to nearest 2 hours (typical class duration)
        return round(target / 2) * 2
    
    def _schedule_next_slot(self, course: Course, active_teachers: List[Teacher]) -> Optional[Dict]:
        """
        Find and schedule the next available slot for a course.
        
        Args:
            course: Course to schedule
            active_teachers: List of active teachers
        
        Returns:
            Dictionary with slot details if successful, None otherwise
        """
        # Get available days and time slots
        available_days = self.week.get_available_days()
        
        # Try each day and time slot
        for day in available_days:
            for time_slot in self.week.daily_time_slots:
                # Find qualified and available teachers
                qualified_teachers = [
                    t for t in active_teachers
                    if t.can_teach(course.course_id) and t.is_available(day, time_slot, self.week.week_id)
                ]
                
                if not qualified_teachers:
                    continue
                
                # Check if slot is already occupied
                if self._is_slot_occupied(day, time_slot):
                    continue
                
                # Select best teacher (load balancing)
                teacher = self._select_best_teacher(qualified_teachers, course)
                
                if teacher:
                    # Create schedule entry
                    hours = calculate_hours_from_slot(time_slot)
                    entry = self._create_schedule_entry(
                        day, time_slot, teacher, course, hours
                    )
                    
                    # Validate entry
                    is_valid, errors = self._check_constraints(entry)
                    
                    if is_valid:
                        self.schedule.append(entry)
                        self.teacher_workload[teacher.teacher_id] += hours
                        self.course_hours_scheduled[course.course_id] += hours
                        
                        return {
                            'day': day,
                            'time_slot': time_slot,
                            'teacher_name': teacher.name,
                            'hours': hours
                        }
        
        return None
    
    def _is_slot_occupied(self, day: str, time_slot: str) -> bool:
        """
        Check if a slot is already occupied in the schedule.
        
        Args:
            day: Day name
            time_slot: Time slot string
        
        Returns:
            True if occupied, False otherwise
        """
        for entry in self.schedule:
            if entry.day == day and entry.time_slot == time_slot:
                return True
        return False
    
    def _select_best_teacher(self, teachers: List[Teacher], course: Course) -> Optional[Teacher]:
        """
        Select the best teacher for a course based on workload balance.
        
        Args:
            teachers: List of qualified teachers
            course: Course to teach
        
        Returns:
            Selected teacher or None
        """
        if not teachers:
            return None
        
        # Score each teacher
        teacher_scores = []
        for teacher in teachers:
            current_load = self.teacher_workload[teacher.teacher_id]
            remaining_hours = teacher.get_remaining_annual_hours()
            
            # Prefer teachers with more remaining hours and less current workload
            # Normalize scores
            if remaining_hours > 0:
                load_factor = 1.0 - (current_load / remaining_hours)
            else:
                load_factor = 0.0
            
            teacher_scores.append((load_factor, teacher))
        
        # Sort by score (descending) and return best
        teacher_scores.sort(key=lambda x: x[0], reverse=True)
        return teacher_scores[0][1]
    
    def _create_schedule_entry(self, day: str, time_slot: str, teacher: Teacher, 
                               course: Course, hours: float) -> ScheduleEntry:
        """
        Create a schedule entry.
        
        Args:
            day: Day name
            time_slot: Time slot string
            teacher: Teacher object
            course: Course object
            hours: Duration in hours
        
        Returns:
            ScheduleEntry object
        """
        schedule_id = f"SCH_{self.week.week_id}_{len(self.schedule):03d}"
        
        return ScheduleEntry(
            schedule_id=schedule_id,
            week_id=self.week.week_id,
            day=day,
            time_slot=time_slot,
            teacher_id=teacher.teacher_id,
            course_id=course.course_id,
            hours=hours,
            status="scheduled"
        )
    
    def _check_constraints(self, entry: ScheduleEntry) -> Tuple[bool, List[str]]:
        """
        Check if a schedule entry satisfies all constraints.
        
        Args:
            entry: ScheduleEntry to validate
        
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Basic validation
        is_valid, validation_errors = entry.validate()
        if not is_valid:
            errors.extend(validation_errors)
            return False, errors
        
        # Check teacher availability
        teacher = self.teachers.get(entry.teacher_id)
        if not teacher:
            errors.append(f"Teacher {entry.teacher_id} not found")
            return False, errors
        
        if not teacher.is_available(entry.day, entry.time_slot, entry.week_id):
            errors.append(f"Teacher {teacher.name} not available at {entry.day} {entry.time_slot}")
        
        # Check teacher qualification
        if not teacher.can_teach(entry.course_id):
            errors.append(f"Teacher {teacher.name} not qualified for course {entry.course_id}")
        
        # Check for conflicts with existing schedule
        for existing_entry in self.schedule:
            if entry.conflicts_with(existing_entry):
                errors.append(f"Conflict with existing entry: {existing_entry.schedule_id}")
        
        # Check if it's a working day
        if not self.week.is_working_day(entry.day):
            errors.append(f"{entry.day} is not a working day")
        
        return len(errors) == 0, errors
    
    def detect_conflicts(self) -> List[Dict]:
        """
        Detect all conflicts in the current schedule.
        
        Returns:
            List of conflict dictionaries
        """
        conflicts = []
        
        for i, entry1 in enumerate(self.schedule):
            for entry2 in self.schedule[i+1:]:
                if entry1.conflicts_with(entry2):
                    conflicts.append({
                        'entry1': entry1.schedule_id,
                        'entry2': entry2.schedule_id,
                        'type': 'teacher_conflict' if entry1.teacher_id == entry2.teacher_id else 'room_conflict',
                        'day': entry1.day,
                        'time_slot': entry1.time_slot
                    })
        
        self.conflicts = conflicts
        return conflicts
    
    def get_scheduling_statistics(self) -> Dict:
        """
        Get statistics about the generated schedule.
        
        Returns:
            Dictionary with statistics
        """
        stats = {
            'total_entries': len(self.schedule),
            'total_hours': sum(entry.hours for entry in self.schedule),
            'courses_scheduled': len(set(entry.course_id for entry in self.schedule)),
            'teachers_used': len(set(entry.teacher_id for entry in self.schedule)),
            'conflicts': len(self.conflicts),
            'warnings': len(self.warnings),
            'teacher_workload': dict(self.teacher_workload),
            'course_hours': dict(self.course_hours_scheduled)
        }
        
        return stats
    
    def balance_workload(self) -> None:
        """
        Attempt to balance teacher workload by rearranging assignments.
        This is an optional optimization step.
        """
        # Get teacher workloads
        workloads = list(self.teacher_workload.items())
        if len(workloads) < 2:
            return
        
        # Sort by workload
        workloads.sort(key=lambda x: x[1])
        
        # Calculate standard deviation
        avg_load = sum(w[1] for w in workloads) / len(workloads)
        variance = sum((w[1] - avg_load) ** 2 for w in workloads) / len(workloads)
        std_dev = variance ** 0.5
        
        # If standard deviation is high, try to rebalance
        if std_dev > avg_load * 0.3:  # 30% threshold
            self.warnings.append(
                f"Workload imbalance detected (std dev: {std_dev:.2f}h). "
                f"Consider manual adjustment."
            )
