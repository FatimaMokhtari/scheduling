# 🚀 Quick Start Guide

## Installation (30 seconds)

```bash
# No installation needed! Just Python 3.8+
cd scheduling_system
python main.py
```

## Option 1: Run Example Simulation (Fastest)

```bash
python main.py
# Select: 9. Run Example Simulation
# This will automatically:
# - Load 4 teachers and 9 courses
# - Create a sample week
# - Generate a schedule
# - Show timetable and summary
```

## Option 2: Run Automated Test

```bash
python test_system.py
# Runs comprehensive tests and shows results
```

## Option 3: Run Complete Workflow

```bash
python example_workflow.py
# Generates 4 weeks of schedules automatically
```

## Option 4: Step-by-Step Manual Usage

### Step 1: Initialize System
```bash
python main.py
# Select: 1. Initialize System with Sample Data
```

### Step 2: Create a Week
```bash
# Select: 4. Manage Weeks
# Then: Create New Week
# Enter: 45 (for week number)
```

### Step 3: Generate Schedule
```bash
# Select: 5. Generate Weekly Schedule
# Enter: 2025-W45
# Approve: y
```

### Step 4: View Reports
```bash
# Select: 6. View Reports
# Choose your report type
```

## Programmatic Usage (Python Script)

```python
from schedule_manager import ScheduleManager
from utils import generate_sample_teachers, generate_sample_courses, generate_sample_week

# Quick setup
manager = ScheduleManager()

# Load sample data
for teacher in generate_sample_teachers():
    manager.add_teacher(teacher)

for course in generate_sample_courses():
    manager.add_course(course)

# Create and schedule a week
week = manager.create_new_week(generate_sample_week(45))
schedule, stats = manager.generate_weekly_schedule(week.week_id)

# View results
reports = manager.generate_reports(week.week_id)
print(reports['timetable'])

# Approve
manager.approve_schedule(week.week_id)
```

## What You'll Get

After running any option, you'll have:
- ✅ Complete working schedule
- ✅ Timetable view (grid format)
- ✅ Detailed schedule (list format)
- ✅ Summary report with statistics
- ✅ Course progress tracking
- ✅ Teacher workload tracking
- ✅ Data saved in `data/` directory

## Sample Data Included

**4 Teachers:**
- Dr. Sarah Johnson (Organic Chemistry)
- Prof. Michael Chen (Inorganic Chemistry)
- Dr. Emily Rodriguez (Physical Chemistry)
- Dr. James Wilson (Analytical Chemistry)

**9 Courses:**
- Organic Chemistry (Theory + Lab)
- Inorganic Chemistry (Theory + Lab)
- Physical Chemistry (Theory + Lab)
- Analytical Chemistry (Theory + Lab)
- General Chemistry

## Common Operations

### Add Teacher Manually
```python
manager.add_teacher({
    'teacher_id': 'T005',
    'name': 'Dr. New Teacher',
    'specialization': 'Biochemistry',
    'qualified_courses': ['BIOCHEM_101'],
    'annual_contract': {
        'total_hours_per_year': 700,
        'allowed_holiday_days_per_year': 20
    },
    'availability': {
        'Monday': ['08:00-10:00', '10:00-12:00'],
        'Tuesday': ['08:00-10:00']
    }
})
```

### Update Teacher Status
```python
# Mark teacher on leave
manager.update_teacher_status('T001', 'on_leave', '2025-W46')
```

### Export to CSV
```python
manager.export_schedule_csv('2025-W45', 'schedule.csv')
```

## File Locations

After running, check these directories:
```
data/
├── teachers.json              # All teachers
├── courses.json               # All courses
├── weeks/                     # Week definitions
├── schedules/                 # Generated schedules
└── summaries/                 # Weekly summaries
```

## Troubleshooting

**Problem**: No schedule generated
- **Solution**: Check that you have active teachers and courses

**Problem**: Conflicts detected
- **Solution**: Review teacher availability, may need more teachers

**Problem**: Low hours scheduled
- **Solution**: Teachers may have limited availability

## Next Steps

1. ✅ Run the example simulation
2. 📖 Read the full README.md
3. 🔧 Customize for your needs
4. 🚀 Add your own teachers and courses
5. 📊 Generate schedules for your department

## Need Help?

- Check `README.md` for detailed documentation
- Check `PROJECT_SUMMARY.md` for technical details
- View source code for inline documentation
- Run `python test_system.py` to verify installation

---

**That's it! You're ready to schedule! 🎓**
