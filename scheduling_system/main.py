"""
main.py
Main CLI interface for the School Scheduling System
Includes example simulation and interactive menu
"""

import sys
from schedule_manager import ScheduleManager
from utils import (
    generate_sample_teachers, generate_sample_courses, generate_sample_week,
    print_header, print_section, get_user_choice, confirm_action
)


class SchedulingCLI:
    """
    Command-line interface for the scheduling system.
    """
    
    def __init__(self):
        """Initialize the CLI"""
        self.manager = ScheduleManager(data_dir="data")
    
    def run(self):
        """Main CLI loop"""
        print_header("🎓 SCHOOL SCHEDULING ASSISTANT 🎓")
        print("Welcome to the Chemistry Department Scheduling System")
        
        while True:
            self.show_main_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.initialize_system()
            elif choice == '2':
                self.manage_teachers()
            elif choice == '3':
                self.manage_courses()
            elif choice == '4':
                self.manage_weeks()
            elif choice == '5':
                self.generate_schedule()
            elif choice == '6':
                self.view_reports()
            elif choice == '7':
                self.export_data()
            elif choice == '8':
                self.view_system_status()
            elif choice == '9':
                self.run_example_simulation()
            elif choice == '0':
                if confirm_action("Are you sure you want to exit?"):
                    print("\nThank you for using the Scheduling Assistant!")
                    sys.exit(0)
            else:
                print("\n❌ Invalid choice. Please try again.")
    
    def show_main_menu(self):
        """Display the main menu"""
        print("\n" + "="*100)
        print("MAIN MENU".center(100))
        print("="*100)
        print("  1. Initialize System with Sample Data")
        print("  2. Manage Teachers")
        print("  3. Manage Courses")
        print("  4. Manage Weeks")
        print("  5. Generate Weekly Schedule")
        print("  6. View Reports")
        print("  7. Export Data")
        print("  8. View System Status")
        print("  9. Run Example Simulation")
        print("  0. Exit")
        print("="*100)
    
    def initialize_system(self):
        """Initialize the system with sample data"""
        print_header("INITIALIZE SYSTEM")
        
        if self.manager.teachers or self.manager.courses:
            if not confirm_action("System already has data. Reinitialize with sample data?"):
                return
        
        print("Loading sample data...")
        
        # Add teachers
        teachers = generate_sample_teachers()
        for teacher_data in teachers:
            self.manager.add_teacher(teacher_data)
        
        # Add courses
        courses = generate_sample_courses()
        for course_data in courses:
            self.manager.add_course(course_data)
        
        print(f"\n✓ Initialized with {len(teachers)} teachers and {len(courses)} courses")
    
    def manage_teachers(self):
        """Teacher management menu"""
        print_header("MANAGE TEACHERS")
        
        options = [
            "View All Teachers",
            "Add New Teacher",
            "Update Teacher Status",
            "View Teacher Details",
            "Back to Main Menu"
        ]
        
        choice = get_user_choice("Teacher Management Options:", options)
        
        if choice == "View All Teachers":
            self.view_all_teachers()
        elif choice == "Add New Teacher":
            print("\n⚠ Manual teacher addition not implemented in this demo.")
            print("Use 'Initialize System' to load sample teachers.")
        elif choice == "Update Teacher Status":
            self.update_teacher_status()
        elif choice == "View Teacher Details":
            self.view_teacher_details()
    
    def view_all_teachers(self):
        """View all teachers"""
        print_section("ALL TEACHERS")
        
        if not self.manager.teachers:
            print("No teachers in the system.")
            return
        
        print(f"\n{'ID':<8} {'Name':<25} {'Specialization':<25} {'Status':<12} {'YTD Hours':<12}")
        print("-" * 100)
        
        for teacher in sorted(self.manager.teachers.values(), key=lambda t: t.name):
            ytd_hours = teacher.annual_contract['hours_completed_ytd']
            print(f"{teacher.teacher_id:<8} {teacher.name:<25} {teacher.specialization:<25} "
                  f"{teacher.status:<12} {ytd_hours:>10.1f}h")
    
    def update_teacher_status(self):
        """Update teacher status"""
        print_section("UPDATE TEACHER STATUS")
        
        if not self.manager.teachers:
            print("No teachers in the system.")
            return
        
        # List teachers
        self.view_all_teachers()
        
        teacher_id = input("\nEnter Teacher ID: ").strip()
        if teacher_id not in self.manager.teachers:
            print(f"❌ Teacher {teacher_id} not found.")
            return
        
        status_options = ["active", "on_leave"]
        new_status = get_user_choice("Select new status:", status_options)
        
        week_id = input("Enter Week ID (e.g., 2025-W45): ").strip()
        
        success = self.manager.update_teacher_status(teacher_id, new_status, week_id)
        if success:
            print(f"\n✓ Updated status for teacher {teacher_id} to {new_status}")
        else:
            print(f"\n❌ Failed to update teacher status")
    
    def view_teacher_details(self):
        """View detailed information about a teacher"""
        print_section("TEACHER DETAILS")
        
        if not self.manager.teachers:
            print("No teachers in the system.")
            return
        
        self.view_all_teachers()
        
        teacher_id = input("\nEnter Teacher ID: ").strip()
        if teacher_id not in self.manager.teachers:
            print(f"❌ Teacher {teacher_id} not found.")
            return
        
        teacher = self.manager.teachers[teacher_id]
        contract = teacher.annual_contract
        
        print(f"\n{'='*100}")
        print(f"Teacher: {teacher.name} ({teacher.teacher_id})")
        print(f"{'='*100}")
        print(f"Specialization: {teacher.specialization}")
        print(f"Status: {teacher.status}")
        print(f"Qualified Courses: {', '.join(teacher.qualified_courses)}")
        print(f"\nContract Information:")
        print(f"  Total Annual Hours: {contract['total_hours_per_year']}h")
        print(f"  Hours Completed YTD: {contract['hours_completed_ytd']}h")
        print(f"  Remaining Hours: {teacher.get_remaining_annual_hours()}h")
        print(f"  Holiday Days: {len(contract['taken_holidays'])}/{contract['allowed_holiday_days_per_year']}")
        print(f"\nAvailability:")
        for day, slots in teacher.availability.items():
            print(f"  {day}: {', '.join(slots)}")
    
    def manage_courses(self):
        """Course management menu"""
        print_header("MANAGE COURSES")
        
        options = [
            "View All Courses",
            "View Course Progress",
            "Update Course Status",
            "Back to Main Menu"
        ]
        
        choice = get_user_choice("Course Management Options:", options)
        
        if choice == "View All Courses":
            self.view_all_courses()
        elif choice == "View Course Progress":
            self.view_course_progress()
        elif choice == "Update Course Status":
            self.update_course_status()
    
    def view_all_courses(self):
        """View all courses"""
        print_section("ALL COURSES")
        
        if not self.manager.courses:
            print("No courses in the system.")
            return
        
        print(f"\n{'ID':<18} {'Name':<35} {'Type':<12} {'Total Hours':<12} {'Status':<10}")
        print("-" * 100)
        
        for course in sorted(self.manager.courses.values(), key=lambda c: c.name):
            print(f"{course.course_id:<18} {course.name:<35} {course.type:<12} "
                  f"{course.total_hours_per_year:>10}h "
                  f"{'Active' if course.active else 'Inactive':<10}")
    
    def view_course_progress(self):
        """View course progress"""
        print_section("COURSE PROGRESS")
        
        if not self.manager.courses:
            print("No courses in the system.")
            return
        
        print(f"\n{'Course Name':<35} {'Completed':<12} {'Remaining':<12} {'Progress':<10}")
        print("-" * 100)
        
        for course in sorted(self.manager.courses.values(), key=lambda c: c.name):
            print(f"{course.name:<35} {course.hours_completed_ytd:>10.1f}h "
                  f"{course.hours_remaining:>10.1f}h "
                  f"{course.get_completion_percentage():>8.1f}%")
    
    def update_course_status(self):
        """Update course active/inactive status"""
        print_section("UPDATE COURSE STATUS")
        
        if not self.manager.courses:
            print("No courses in the system.")
            return
        
        self.view_all_courses()
        
        course_id = input("\nEnter Course ID: ").strip()
        if course_id not in self.manager.courses:
            print(f"❌ Course {course_id} not found.")
            return
        
        current_status = "Active" if self.manager.courses[course_id].active else "Inactive"
        new_status = confirm_action(f"Current status: {current_status}. Toggle to {'Inactive' if current_status == 'Active' else 'Active'}?")
        
        if new_status:
            self.manager.update_course(course_id, {'active': not self.manager.courses[course_id].active})
            print(f"\n✓ Updated course status")
    
    def manage_weeks(self):
        """Week management menu"""
        print_header("MANAGE WEEKS")
        
        options = [
            "View All Weeks",
            "Create New Week",
            "Update Week Information",
            "Back to Main Menu"
        ]
        
        choice = get_user_choice("Week Management Options:", options)
        
        if choice == "View All Weeks":
            self.view_all_weeks()
        elif choice == "Create New Week":
            self.create_new_week()
        elif choice == "Update Week Information":
            print("\n⚠ Week update not implemented in this demo.")
    
    def view_all_weeks(self):
        """View all weeks"""
        print_section("ALL WEEKS")
        
        if not self.manager.weeks:
            print("No weeks in the system.")
            return
        
        print(f"\n{'Week ID':<12} {'Start Date':<12} {'End Date':<12} {'Status':<12} {'Active Courses':<15}")
        print("-" * 100)
        
        for week in sorted(self.manager.weeks.values(), key=lambda w: w.week_number):
            print(f"{week.week_id:<12} {week.start_date:<12} {week.end_date:<12} "
                  f"{week.status:<12} {len(week.active_courses):<15}")
    
    def create_new_week(self):
        """Create a new week"""
        print_section("CREATE NEW WEEK")
        
        try:
            week_num = int(input("Enter week number (1-52): ").strip())
            if not 1 <= week_num <= 52:
                print("❌ Week number must be between 1 and 52")
                return
            
            week_data = generate_sample_week(week_num)
            week = self.manager.create_new_week(week_data)
            
            print(f"\n✓ Created week {week.week_id}")
            print(f"  Start: {week.start_date}")
            print(f"  End: {week.end_date}")
            print(f"  Working days: {len(week.working_days)}")
            print(f"  Active courses: {len(week.active_courses)}")
            
        except ValueError:
            print("❌ Invalid week number")
    
    def generate_schedule(self):
        """Generate a weekly schedule"""
        print_header("GENERATE WEEKLY SCHEDULE")
        
        if not self.manager.weeks:
            print("No weeks available. Please create a week first.")
            return
        
        # Show available weeks
        print("\nAvailable weeks:")
        for week in sorted(self.manager.weeks.values(), key=lambda w: w.week_number):
            print(f"  {week.week_id} - {week.status}")
        
        week_id = input("\nEnter Week ID to schedule: ").strip()
        
        if week_id not in self.manager.weeks:
            print(f"❌ Week {week_id} not found.")
            return
        
        if not confirm_action(f"Generate schedule for {week_id}?"):
            return
        
        print("\nGenerating schedule...")
        try:
            schedule, stats = self.manager.generate_weekly_schedule(week_id)
            
            print(f"\n✓ Schedule generated successfully!")
            print(f"  Total entries: {stats['total_entries']}")
            print(f"  Total hours: {stats['total_hours']:.1f}h")
            print(f"  Courses scheduled: {stats['courses_scheduled']}")
            print(f"  Teachers used: {stats['teachers_used']}")
            
            if stats['conflicts'] > 0:
                print(f"\n⚠ WARNING: {stats['conflicts']} conflicts detected!")
            
            if stats['warnings'] > 0:
                print(f"\n⚠ {stats['warnings']} warnings generated")
            
            # Ask if user wants to approve
            if confirm_action("\nApprove this schedule and update hour counters?"):
                self.manager.approve_schedule(week_id)
                print("✓ Schedule approved and hours updated")
            
        except Exception as e:
            print(f"\n❌ Error generating schedule: {str(e)}")
    
    def view_reports(self):
        """View various reports"""
        print_header("VIEW REPORTS")
        
        options = [
            "Weekly Timetable",
            "Weekly Summary Report",
            "Course Progress Report",
            "Teacher Workload Report",
            "System Status",
            "Back to Main Menu"
        ]
        
        choice = get_user_choice("Report Options:", options)
        
        if choice == "Weekly Timetable":
            self.view_weekly_timetable()
        elif choice == "Weekly Summary Report":
            self.view_weekly_summary()
        elif choice == "Course Progress Report":
            self.view_course_progress_report()
        elif choice == "System Status":
            self.view_system_status()
    
    def view_weekly_timetable(self):
        """View weekly timetable"""
        print_section("WEEKLY TIMETABLE")
        
        if not self.manager.schedules:
            print("No schedules available.")
            return
        
        week_id = input("\nEnter Week ID: ").strip()
        
        if week_id not in self.manager.schedules:
            print(f"❌ No schedule found for {week_id}")
            return
        
        reports = self.manager.generate_reports(week_id)
        print(reports['timetable'])
        print(reports['detailed_schedule'])
    
    def view_weekly_summary(self):
        """View weekly summary"""
        print_section("WEEKLY SUMMARY")
        
        if not self.manager.schedules:
            print("No schedules available.")
            return
        
        week_id = input("\nEnter Week ID: ").strip()
        
        if week_id not in self.manager.schedules:
            print(f"❌ No schedule found for {week_id}")
            return
        
        reports = self.manager.generate_reports(week_id)
        print(reports['summary'])
    
    def view_course_progress_report(self):
        """View course progress report"""
        from report_generator import ReportGenerator
        
        print_section("COURSE PROGRESS REPORT")
        
        report_gen = ReportGenerator(self.manager.teachers, self.manager.courses)
        print(report_gen.generate_course_progress_report())
    
    def export_data(self):
        """Export data menu"""
        print_header("EXPORT DATA")
        
        options = [
            "Export Schedule to CSV",
            "Export All Reports",
            "Back to Main Menu"
        ]
        
        choice = get_user_choice("Export Options:", options)
        
        if choice == "Export Schedule to CSV":
            self.export_schedule_csv()
    
    def export_schedule_csv(self):
        """Export schedule to CSV"""
        print_section("EXPORT SCHEDULE TO CSV")
        
        if not self.manager.schedules:
            print("No schedules available.")
            return
        
        week_id = input("\nEnter Week ID: ").strip()
        
        if week_id not in self.manager.schedules:
            print(f"❌ No schedule found for {week_id}")
            return
        
        filename = f"schedule_{week_id}.csv"
        success = self.manager.export_schedule_csv(week_id, filename)
        
        if success:
            print(f"\n✓ Schedule exported to {filename}")
        else:
            print(f"\n❌ Export failed")
    
    def view_system_status(self):
        """View overall system status"""
        print_header("SYSTEM STATUS")
        
        print(f"Teachers: {len(self.manager.teachers)}")
        print(f"  Active: {len([t for t in self.manager.teachers.values() if t.status == 'active'])}")
        print(f"  On Leave: {len([t for t in self.manager.teachers.values() if t.status == 'on_leave'])}")
        
        print(f"\nCourses: {len(self.manager.courses)}")
        print(f"  Active: {len([c for c in self.manager.courses.values() if c.active])}")
        
        print(f"\nWeeks: {len(self.manager.weeks)}")
        print(f"  Planned: {len([w for w in self.manager.weeks.values() if w.status == 'planned'])}")
        print(f"  Scheduled: {len([w for w in self.manager.weeks.values() if w.status == 'scheduled'])}")
        print(f"  Completed: {len([w for w in self.manager.weeks.values() if w.status == 'completed'])}")
        
        print(f"\nSchedules Generated: {len(self.manager.schedules)}")
        
        total_hours = sum(
            sum(entry.hours for entry in schedule)
            for schedule in self.manager.schedules.values()
        )
        print(f"Total Hours Scheduled: {total_hours:.1f}h")
    
    def run_example_simulation(self):
        """Run a complete example simulation"""
        print_header("EXAMPLE SIMULATION")
        
        if not confirm_action("This will initialize the system and generate a sample schedule. Continue?"):
            return
        
        # Step 1: Initialize
        print("\n" + "─"*100)
        print("STEP 1: Initializing System with Sample Data")
        print("─"*100)
        
        teachers = generate_sample_teachers()
        for teacher_data in teachers:
            self.manager.add_teacher(teacher_data)
        
        courses = generate_sample_courses()
        for course_data in courses:
            self.manager.add_course(course_data)
        
        print(f"\n✓ Loaded {len(teachers)} teachers and {len(courses)} courses")
        
        # Step 2: Create week
        print("\n" + "─"*100)
        print("STEP 2: Creating Week 45")
        print("─"*100)
        
        week_data = generate_sample_week(45)
        week = self.manager.create_new_week(week_data)
        print(f"\n✓ Created {week.week_id}")
        
        # Step 3: Generate schedule
        print("\n" + "─"*100)
        print("STEP 3: Generating Schedule")
        print("─"*100)
        
        schedule, stats = self.manager.generate_weekly_schedule(week.week_id)
        
        # Step 4: Display results
        print("\n" + "─"*100)
        print("STEP 4: Results")
        print("─"*100)
        
        reports = self.manager.generate_reports(week.week_id)
        print(reports['timetable'])
        print(reports['summary'])
        
        # Step 5: Approve
        if confirm_action("\nApprove this schedule?"):
            self.manager.approve_schedule(week.week_id)
            print("\n✓ Schedule approved!")
            
            # Export
            if confirm_action("\nExport schedule to CSV?"):
                filename = f"schedule_{week.week_id}.csv"
                self.manager.export_schedule_csv(week.week_id, filename)
        
        print("\n" + "="*100)
        print("SIMULATION COMPLETE".center(100))
        print("="*100)


def main():
    """Main entry point"""
    try:
        cli = SchedulingCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
