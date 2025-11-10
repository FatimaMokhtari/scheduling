"""
report_generator.py
Generate various reports and exports for the scheduling system
"""

from typing import List, Dict
from datetime import datetime
import csv
from collections import defaultdict
from models import Teacher, Course, Week, ScheduleEntry


class ReportGenerator:
    """
    Generates various reports and exports.
    """
    
    def __init__(self, teachers: Dict[str, Teacher], courses: Dict[str, Course]):
        """
        Initialize the report generator.
        
        Args:
            teachers: Dictionary of teacher_id -> Teacher
            courses: Dictionary of course_id -> Course
        """
        self.teachers = teachers
        self.courses = courses
    
    def generate_weekly_timetable(self, week: Week, schedule: List[ScheduleEntry]) -> str:
        """
        Generate a formatted weekly timetable.
        
        Args:
            week: Week object
            schedule: List of ScheduleEntry objects
        
        Returns:
            Formatted timetable string
        """
        # Create a matrix: days x time_slots
        timetable = {}
        for day in week.working_days:
            timetable[day] = {}
            for time_slot in week.daily_time_slots:
                timetable[day][time_slot] = []
        
        # Fill in the schedule
        for entry in schedule:
            if entry.day in timetable and entry.time_slot in timetable[entry.day]:
                teacher = self.teachers.get(entry.teacher_id)
                course = self.courses.get(entry.course_id)
                
                if teacher and course:
                    timetable[entry.day][entry.time_slot].append({
                        'teacher': teacher.name,
                        'course': course.name,
                        'type': course.type,
                        'hours': entry.hours
                    })
        
        # Format as text table
        output = []
        output.append(f"\n{'='*100}")
        output.append(f"WEEKLY TIMETABLE - {week.week_id}")
        output.append(f"Week {week.week_number}, {week.start_date} to {week.end_date}")
        output.append(f"{'='*100}\n")
        
        # Header
        header = f"{'Time Slot':<15}"
        for day in week.working_days:
            header += f"{day:<20}"
        output.append(header)
        output.append("-" * 100)
        
        # Rows
        for time_slot in week.daily_time_slots:
            row = f"{time_slot:<15}"
            for day in week.working_days:
                entries = timetable[day][time_slot]
                if entries:
                    # Take first entry (shouldn't be multiple in same slot)
                    entry = entries[0]
                    cell = f"{entry['course'][:15]}"
                    row += f"{cell:<20}"
                else:
                    row += f"{'---':<20}"
            output.append(row)
        
        output.append("\n" + "=" * 100)
        
        return "\n".join(output)
    
    def generate_detailed_schedule(self, week: Week, schedule: List[ScheduleEntry]) -> str:
        """
        Generate a detailed schedule listing.
        
        Args:
            week: Week object
            schedule: List of ScheduleEntry objects
        
        Returns:
            Formatted schedule string
        """
        output = []
        output.append(f"\n{'='*100}")
        output.append(f"DETAILED SCHEDULE - {week.week_id}")
        output.append(f"{'='*100}\n")
        
        # Group by day
        by_day = defaultdict(list)
        for entry in schedule:
            by_day[entry.day].append(entry)
        
        # Sort each day by time slot
        for day in week.working_days:
            if day not in by_day:
                continue
            
            output.append(f"\n{day.upper()}")
            output.append("-" * 100)
            
            entries = sorted(by_day[day], key=lambda e: e.time_slot)
            
            for entry in entries:
                teacher = self.teachers.get(entry.teacher_id)
                course = self.courses.get(entry.course_id)
                
                if teacher and course:
                    output.append(
                        f"  {entry.time_slot:<15} | "
                        f"{course.name:<30} | "
                        f"{teacher.name:<25} | "
                        f"{entry.hours}h | "
                        f"[{course.type}]"
                    )
        
        output.append("\n" + "=" * 100)
        
        return "\n".join(output)
    
    def generate_weekly_summary(self, week: Week, schedule: List[ScheduleEntry]) -> Dict:
        """
        Generate a comprehensive weekly summary.
        
        Args:
            week: Week object
            schedule: List of ScheduleEntry objects
        
        Returns:
            Summary dictionary
        """
        summary = {
            'summary_id': f"SUM_{week.week_id}",
            'week_id': week.week_id,
            'generation_date': datetime.now().isoformat(),
            'course_hours_summary': {},
            'teacher_hours_summary': {},
            'overall_statistics': {},
            'warnings': []
        }
        
        # Calculate course hours
        course_hours = defaultdict(float)
        for entry in schedule:
            course_hours[entry.course_id] += entry.hours
        
        for course_id, hours_scheduled in course_hours.items():
            course = self.courses.get(course_id)
            if course:
                summary['course_hours_summary'][course_id] = {
                    'course_name': course.name,
                    'hours_scheduled_this_week': hours_scheduled,
                    'hours_completed_before': course.hours_completed_ytd,
                    'hours_completed_after': course.hours_completed_ytd + hours_scheduled,
                    'hours_remaining_after': course.hours_remaining - hours_scheduled,
                    'completion_percentage': ((course.hours_completed_ytd + hours_scheduled) / 
                                             course.total_hours_per_year * 100)
                }
        
        # Calculate teacher hours
        teacher_hours = defaultdict(float)
        for entry in schedule:
            teacher_hours[entry.teacher_id] += entry.hours
        
        for teacher_id, hours_scheduled in teacher_hours.items():
            teacher = self.teachers.get(teacher_id)
            if teacher:
                ytd_before = teacher.annual_contract['hours_completed_ytd']
                ytd_after = ytd_before + hours_scheduled
                contract_hours = teacher.annual_contract['total_hours_per_year']
                
                summary['teacher_hours_summary'][teacher_id] = {
                    'teacher_name': teacher.name,
                    'hours_scheduled_this_week': hours_scheduled,
                    'ytd_hours_before': ytd_before,
                    'ytd_hours_after': ytd_after,
                    'remaining_hours': contract_hours - ytd_after,
                    'contract_progress': (ytd_after / contract_hours * 100) if contract_hours > 0 else 0
                }
        
        # Overall statistics
        summary['overall_statistics'] = {
            'total_classes_scheduled': len(schedule),
            'total_hours_scheduled': sum(entry.hours for entry in schedule),
            'courses_with_classes': len(course_hours),
            'teachers_assigned': len(teacher_hours),
            'average_hours_per_teacher': (sum(teacher_hours.values()) / len(teacher_hours)) 
                                         if teacher_hours else 0
        }
        
        return summary
    
    def format_summary_report(self, summary: Dict) -> str:
        """
        Format a summary dictionary as a readable text report.
        
        Args:
            summary: Summary dictionary
        
        Returns:
            Formatted report string
        """
        output = []
        output.append(f"\n{'='*100}")
        output.append(f"WEEKLY SUMMARY REPORT - {summary['week_id']}")
        output.append(f"Generated: {summary['generation_date']}")
        output.append(f"{'='*100}\n")
        
        # Overall statistics
        output.append("OVERALL STATISTICS")
        output.append("-" * 100)
        stats = summary['overall_statistics']
        output.append(f"  Total Classes Scheduled: {stats['total_classes_scheduled']}")
        output.append(f"  Total Hours Scheduled: {stats['total_hours_scheduled']}h")
        output.append(f"  Courses with Classes: {stats['courses_with_classes']}")
        output.append(f"  Teachers Assigned: {stats['teachers_assigned']}")
        output.append(f"  Average Hours per Teacher: {stats['average_hours_per_teacher']:.2f}h\n")
        
        # Course hours summary
        output.append("COURSE PROGRESS")
        output.append("-" * 100)
        output.append(f"{'Course Name':<35} {'This Week':<12} {'YTD':<12} {'Remaining':<12} {'Progress':<10}")
        output.append("-" * 100)
        
        for course_id, data in summary['course_hours_summary'].items():
            output.append(
                f"{data['course_name']:<35} "
                f"{data['hours_scheduled_this_week']:>10}h "
                f"{data['hours_completed_after']:>10}h "
                f"{data['hours_remaining_after']:>10}h "
                f"{data['completion_percentage']:>8.1f}%"
            )
        
        # Teacher hours summary
        output.append("\n\nTEACHER WORKLOAD")
        output.append("-" * 100)
        output.append(f"{'Teacher Name':<30} {'This Week':<12} {'YTD':<12} {'Remaining':<12} {'Progress':<10}")
        output.append("-" * 100)
        
        for teacher_id, data in summary['teacher_hours_summary'].items():
            output.append(
                f"{data['teacher_name']:<30} "
                f"{data['hours_scheduled_this_week']:>10}h "
                f"{data['ytd_hours_after']:>10.1f}h "
                f"{data['remaining_hours']:>10.1f}h "
                f"{data['contract_progress']:>8.1f}%"
            )
        
        # Warnings
        if summary.get('warnings'):
            output.append("\n\nWARNINGS")
            output.append("-" * 100)
            for warning in summary['warnings']:
                output.append(f"  ⚠ {warning}")
        
        output.append("\n" + "=" * 100 + "\n")
        
        return "\n".join(output)
    
    def export_to_csv(self, week: Week, schedule: List[ScheduleEntry], filename: str) -> None:
        """
        Export schedule to CSV file.
        
        Args:
            week: Week object
            schedule: List of ScheduleEntry objects
            filename: Output filename
        """
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            
            # Header
            writer.writerow([
                'Schedule ID', 'Week', 'Day', 'Time Slot', 
                'Teacher', 'Course', 'Course Type', 'Hours', 'Status'
            ])
            
            # Data rows
            for entry in schedule:
                teacher = self.teachers.get(entry.teacher_id)
                course = self.courses.get(entry.course_id)
                
                writer.writerow([
                    entry.schedule_id,
                    entry.week_id,
                    entry.day,
                    entry.time_slot,
                    teacher.name if teacher else entry.teacher_id,
                    course.name if course else entry.course_id,
                    course.type if course else '',
                    entry.hours,
                    entry.status
                ])
        
        print(f"Schedule exported to: {filename}")
    
    def generate_teacher_report(self, teacher_id: str, weeks: List[Week], 
                               schedules: Dict[str, List[ScheduleEntry]]) -> str:
        """
        Generate a report for a specific teacher across multiple weeks.
        
        Args:
            teacher_id: Teacher identifier
            weeks: List of Week objects
            schedules: Dictionary of week_id -> List[ScheduleEntry]
        
        Returns:
            Formatted report string
        """
        teacher = self.teachers.get(teacher_id)
        if not teacher:
            return f"Teacher {teacher_id} not found"
        
        output = []
        output.append(f"\n{'='*100}")
        output.append(f"TEACHER REPORT - {teacher.name}")
        output.append(f"Specialization: {teacher.specialization}")
        output.append(f"{'='*100}\n")
        
        # Contract information
        output.append("CONTRACT DETAILS")
        output.append("-" * 100)
        contract = teacher.annual_contract
        output.append(f"  Total Annual Hours: {contract['total_hours_per_year']}h")
        output.append(f"  Hours Completed YTD: {contract['hours_completed_ytd']}h")
        output.append(f"  Remaining Hours: {teacher.get_remaining_annual_hours()}h")
        output.append(f"  Progress: {(contract['hours_completed_ytd']/contract['total_hours_per_year']*100):.1f}%")
        output.append(f"  Holiday Days Used: {len(contract['taken_holidays'])}/{contract['allowed_holiday_days_per_year']}\n")
        
        # Weekly breakdown
        output.append("WEEKLY SCHEDULE HISTORY")
        output.append("-" * 100)
        
        total_hours = 0
        for week in sorted(weeks, key=lambda w: w.week_number):
            week_schedule = schedules.get(week.week_id, [])
            teacher_entries = [e for e in week_schedule if e.teacher_id == teacher_id]
            
            if teacher_entries:
                week_hours = sum(e.hours for e in teacher_entries)
                total_hours += week_hours
                output.append(f"  {week.week_id}: {week_hours}h ({len(teacher_entries)} classes)")
        
        output.append(f"\n  Total Hours in Reviewed Period: {total_hours}h")
        output.append("\n" + "=" * 100 + "\n")
        
        return "\n".join(output)
    
    def generate_course_progress_report(self) -> str:
        """
        Generate a progress report for all courses.
        
        Returns:
            Formatted report string
        """
        output = []
        output.append(f"\n{'='*100}")
        output.append(f"COURSE PROGRESS REPORT")
        output.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        output.append(f"{'='*100}\n")
        
        output.append(f"{'Course Name':<35} {'Type':<12} {'Completed':<12} {'Total':<12} {'Progress':<10} {'Status':<10}")
        output.append("-" * 100)
        
        for course in sorted(self.courses.values(), key=lambda c: c.name):
            status = "On Track" if course.get_completion_percentage() >= 50 else "Behind"
            if course.get_completion_percentage() >= 90:
                status = "Almost Done"
            if course.get_completion_percentage() >= 100:
                status = "Complete"
            
            output.append(
                f"{course.name:<35} "
                f"{course.type:<12} "
                f"{course.hours_completed_ytd:>10}h "
                f"{course.total_hours_per_year:>10}h "
                f"{course.get_completion_percentage():>8.1f}% "
                f"{status:<10}"
            )
        
        output.append("\n" + "=" * 100 + "\n")
        
        return "\n".join(output)
    
    def generate_annual_summary(self, weeks: List[Week], 
                               schedules: Dict[str, List[ScheduleEntry]]) -> str:
        """
        Generate an annual summary report.
        
        Args:
            weeks: List of all Week objects
            schedules: Dictionary of week_id -> List[ScheduleEntry]
        
        Returns:
            Formatted report string
        """
        output = []
        output.append(f"\n{'='*100}")
        output.append(f"ANNUAL SUMMARY REPORT")
        output.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        output.append(f"{'='*100}\n")
        
        # Calculate totals
        total_weeks = len(weeks)
        total_classes = sum(len(schedules.get(w.week_id, [])) for w in weeks)
        total_hours = sum(sum(e.hours for e in schedules.get(w.week_id, [])) for w in weeks)
        
        output.append("OVERALL STATISTICS")
        output.append("-" * 100)
        output.append(f"  Total Weeks Scheduled: {total_weeks}")
        output.append(f"  Total Classes: {total_classes}")
        output.append(f"  Total Hours: {total_hours}h")
        output.append(f"  Average Classes per Week: {total_classes/total_weeks:.1f}" if total_weeks > 0 else "  N/A")
        output.append(f"  Average Hours per Week: {total_hours/total_weeks:.1f}h\n" if total_weeks > 0 else "  N/A\n")
        
        output.append("COURSE COMPLETION STATUS")
        output.append("-" * 100)
        for course in self.courses.values():
            completion = course.get_completion_percentage()
            status = "✓" if completion >= 100 else "○"
            output.append(
                f"  {status} {course.name:<40} "
                f"{course.hours_completed_ytd:>6}h / {course.total_hours_per_year:>6}h "
                f"({completion:>5.1f}%)"
            )
        
        output.append("\n" + "=" * 100 + "\n")
        
        return "\n".join(output)
