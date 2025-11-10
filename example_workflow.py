"""
example_workflow.py
Complete example workflow demonstrating the scheduling system
"""

from schedule_manager import ScheduleManager
from utils import generate_sample_teachers, generate_sample_courses, generate_sample_week


def main():
    print("\n" + "="*100)
    print("SCHOOL SCHEDULING ASSISTANT - EXAMPLE WORKFLOW".center(100))
    print("="*100)
    
    # Step 1: Initialize the system
    print("\n" + "─"*100)
    print("STEP 1: Initializing the System")
    print("─"*100)
    print("\nCreating ScheduleManager and loading sample data...")
    
    manager = ScheduleManager(data_dir="example_data")
    
    # Add teachers
    print("\nAdding 4 chemistry teachers...")
    teachers = generate_sample_teachers()
    for teacher_data in teachers:
        teacher = manager.add_teacher(teacher_data)
        print(f"  ✓ {teacher.name} - {teacher.specialization}")
    
    # Add courses
    print("\nAdding 9 chemistry courses...")
    courses = generate_sample_courses()
    for course_data in courses:
        course = manager.add_course(course_data)
        print(f"  ✓ {course.name} ({course.type}, {course.total_hours_per_year}h/year)")
    
    # Step 2: Create weeks
    print("\n" + "─"*100)
    print("STEP 2: Creating Academic Weeks")
    print("─"*100)
    
    print("\nCreating weeks 45-48 for November 2025...")
    weeks_created = []
    for week_num in range(45, 49):
        week_data = generate_sample_week(week_num)
        week = manager.create_new_week(week_data)
        weeks_created.append(week)
        print(f"  ✓ {week.week_id}: {week.start_date} to {week.end_date}")
    
    # Step 3: Generate schedules
    print("\n" + "─"*100)
    print("STEP 3: Generating Weekly Schedules")
    print("─"*100)
    
    all_schedules = {}
    for week in weeks_created:
        print(f"\nGenerating schedule for {week.week_id}...")
        schedule, stats = manager.generate_weekly_schedule(week.week_id)
        all_schedules[week.week_id] = (schedule, stats)
        
        print(f"  ✓ Scheduled {stats['total_entries']} classes ({stats['total_hours']:.1f}h)")
        print(f"    - Courses: {stats['courses_scheduled']}")
        print(f"    - Teachers: {stats['teachers_used']}")
        print(f"    - Conflicts: {stats['conflicts']}")
        print(f"    - Warnings: {stats['warnings']}")
    
    # Step 4: View detailed report for one week
    print("\n" + "─"*100)
    print("STEP 4: Viewing Detailed Reports")
    print("─"*100)
    
    sample_week_id = weeks_created[0].week_id
    print(f"\nDetailed report for {sample_week_id}:")
    
    reports = manager.generate_reports(sample_week_id)
    print(reports['timetable'])
    
    # Step 5: Approve schedules
    print("\n" + "─"*100)
    print("STEP 5: Approving Schedules")
    print("─"*100)
    
    print("\nApproving all generated schedules...")
    for week in weeks_created:
        success = manager.approve_schedule(week.week_id)
        if success:
            print(f"  ✓ Approved {week.week_id}")
    
    # Step 6: View progress
    print("\n" + "─"*100)
    print("STEP 6: Viewing Course Progress")
    print("─"*100)
    
    print("\nCourse completion status after 4 weeks:")
    print(f"\n{'Course Name':<40} {'Completed':<12} {'Remaining':<12} {'Progress':<10}")
    print("─"*100)
    
    for course in sorted(manager.courses.values(), key=lambda c: c.name):
        print(f"{course.name:<40} "
              f"{course.hours_completed_ytd:>10.1f}h "
              f"{course.hours_remaining:>10.1f}h "
              f"{course.get_completion_percentage():>8.1f}%")
    
    # Step 7: View teacher workload
    print("\n" + "─"*100)
    print("STEP 7: Viewing Teacher Workload")
    print("─"*100)
    
    print("\nTeacher workload after 4 weeks:")
    print(f"\n{'Teacher Name':<30} {'Hours Worked':<15} {'Remaining':<15} {'Progress':<10}")
    print("─"*100)
    
    for teacher in sorted(manager.teachers.values(), key=lambda t: t.name):
        contract = teacher.annual_contract
        progress = (contract['hours_completed_ytd'] / contract['total_hours_per_year'] * 100)
        print(f"{teacher.name:<30} "
              f"{contract['hours_completed_ytd']:>13.1f}h "
              f"{teacher.get_remaining_annual_hours():>13.1f}h "
              f"{progress:>8.1f}%")
    
    # Step 8: Export data
    print("\n" + "─"*100)
    print("STEP 8: Exporting Data")
    print("─"*100)
    
    print("\nExporting schedules to CSV files...")
    for week in weeks_created:
        filename = f"example_data/schedule_{week.week_id}.csv"
        success = manager.export_schedule_csv(week.week_id, filename)
        if success:
            print(f"  ✓ Exported {filename}")
    
    # Step 9: Generate summary report
    print("\n" + "─"*100)
    print("STEP 9: Summary Report")
    print("─"*100)
    
    sample_week = weeks_created[0]
    print(reports['summary'])
    
    # Final statistics
    print("\n" + "="*100)
    print("WORKFLOW COMPLETE - FINAL STATISTICS".center(100))
    print("="*100)
    
    total_scheduled_hours = sum(
        stats['total_hours'] 
        for schedule, stats in all_schedules.values()
    )
    
    print(f"\n  Total Weeks Scheduled: {len(weeks_created)}")
    print(f"  Total Classes Generated: {sum(stats['total_entries'] for _, stats in all_schedules.values())}")
    print(f"  Total Hours Scheduled: {total_scheduled_hours:.1f}h")
    print(f"  Average Hours per Week: {total_scheduled_hours/len(weeks_created):.1f}h")
    
    # Course with most progress
    most_progress_course = max(manager.courses.values(), 
                              key=lambda c: c.hours_completed_ytd)
    print(f"\n  Course with Most Progress: {most_progress_course.name}")
    print(f"    Hours Completed: {most_progress_course.hours_completed_ytd:.1f}h")
    print(f"    Progress: {most_progress_course.get_completion_percentage():.1f}%")
    
    # Teacher with most hours
    most_hours_teacher = max(manager.teachers.values(), 
                            key=lambda t: t.annual_contract['hours_completed_ytd'])
    print(f"\n  Teacher with Most Hours: {most_hours_teacher.name}")
    print(f"    Hours Completed: {most_hours_teacher.annual_contract['hours_completed_ytd']:.1f}h")
    print(f"    Progress: {(most_hours_teacher.annual_contract['hours_completed_ytd']/most_hours_teacher.annual_contract['total_hours_per_year']*100):.1f}%")
    
    print("\n" + "="*100)
    print("\n✅ Example workflow completed successfully!")
    print("\nData saved in: example_data/")
    print("  - teachers.json")
    print("  - courses.json")
    print("  - weeks/*.json")
    print("  - schedules/*.json")
    print("  - summaries/*.json")
    print("  - schedule_*.csv (exported schedules)")
    
    print("\n" + "="*100 + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
