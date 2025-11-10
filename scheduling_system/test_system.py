"""
test_system.py
Quick test to verify the scheduling system works correctly
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from schedule_manager import ScheduleManager
from utils import generate_sample_teachers, generate_sample_courses, generate_sample_week


def test_basic_functionality():
    """Test basic system functionality"""
    print("="*100)
    print("TESTING SCHOOL SCHEDULING SYSTEM".center(100))
    print("="*100)
    
    # Test 1: Initialize Manager
    print("\n[TEST 1] Initializing ScheduleManager...")
    manager = ScheduleManager(data_dir="test_data")
    print("✓ ScheduleManager initialized successfully")
    
    # Test 2: Add Teachers
    print("\n[TEST 2] Adding teachers...")
    teachers = generate_sample_teachers()
    for teacher_data in teachers:
        teacher = manager.add_teacher(teacher_data)
        assert teacher is not None
    print(f"✓ Added {len(teachers)} teachers successfully")
    
    # Test 3: Add Courses
    print("\n[TEST 3] Adding courses...")
    courses = generate_sample_courses()
    for course_data in courses:
        course = manager.add_course(course_data)
        assert course is not None
    print(f"✓ Added {len(courses)} courses successfully")
    
    # Test 4: Create Week
    print("\n[TEST 4] Creating week...")
    week_data = generate_sample_week(45)
    week = manager.create_new_week(week_data)
    assert week is not None
    assert week.week_id == "2025-W45"
    print(f"✓ Created week {week.week_id} successfully")
    
    # Test 5: Generate Schedule
    print("\n[TEST 5] Generating schedule...")
    schedule, stats = manager.generate_weekly_schedule(week.week_id)
    assert len(schedule) > 0
    assert stats['total_entries'] > 0
    assert stats['total_hours'] > 0
    print(f"✓ Generated schedule with {len(schedule)} entries ({stats['total_hours']:.1f} hours)")
    
    # Test 6: Check for Conflicts
    print("\n[TEST 6] Checking for conflicts...")
    conflicts = stats.get('conflicts', 0)
    if conflicts == 0:
        print("✓ No conflicts detected")
    else:
        print(f"⚠ {conflicts} conflicts detected (may need review)")
    
    # Test 7: Generate Reports
    print("\n[TEST 7] Generating reports...")
    reports = manager.generate_reports(week.week_id)
    assert 'timetable' in reports
    assert 'summary' in reports
    assert 'detailed_schedule' in reports
    print("✓ All reports generated successfully")
    
    # Test 8: Approve Schedule
    print("\n[TEST 8] Approving schedule...")
    success = manager.approve_schedule(week.week_id)
    assert success
    
    # Verify hours were updated
    any_teacher = list(manager.teachers.values())[0]
    assert any_teacher.annual_contract['hours_completed_ytd'] > 0
    print("✓ Schedule approved and hours updated")
    
    # Test 9: Export to CSV
    print("\n[TEST 9] Exporting to CSV...")
    success = manager.export_schedule_csv(week.week_id, "test_data/test_schedule.csv")
    assert success
    print("✓ Schedule exported to CSV")
    
    # Test 10: Data Persistence
    print("\n[TEST 10] Testing data persistence...")
    manager.save_all_data()
    
    # Create new manager and load data
    manager2 = ScheduleManager(data_dir="test_data")
    assert len(manager2.teachers) == len(teachers)
    assert len(manager2.courses) == len(courses)
    assert week.week_id in manager2.weeks
    print("✓ Data persistence working correctly")
    
    # Final Summary
    print("\n" + "="*100)
    print("ALL TESTS PASSED!".center(100))
    print("="*100)
    print(f"\nFinal Statistics:")
    print(f"  Teachers: {len(manager.teachers)}")
    print(f"  Courses: {len(manager.courses)}")
    print(f"  Weeks: {len(manager.weeks)}")
    print(f"  Schedule Entries: {len(schedule)}")
    print(f"  Total Hours: {stats['total_hours']:.1f}h")
    print(f"  Conflicts: {conflicts}")
    
    # Display sample timetable
    print("\n" + "="*100)
    print("SAMPLE TIMETABLE".center(100))
    print("="*100)
    print(reports['timetable'])
    
    # Cleanup
    print("\nCleaning up test data...")
    import shutil
    if os.path.exists("test_data"):
        shutil.rmtree("test_data")
    print("✓ Cleanup complete")
    
    return True


if __name__ == "__main__":
    try:
        success = test_basic_functionality()
        if success:
            print("\n✅ All tests completed successfully!")
            sys.exit(0)
        else:
            print("\n❌ Some tests failed")
            sys.exit(1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
