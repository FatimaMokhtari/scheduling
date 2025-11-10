# 🎓 School Scheduling Assistant

A comprehensive Python-based scheduling system for managing chemistry department courses, teachers, and weekly schedules.

## 📋 Table of Contents

- [Features](#features)
- [Architecture](#architecture)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage](#usage)
- [Data Models](#data-models)
- [API Reference](#api-reference)
- [Examples](#examples)

## ✨ Features

- **Dynamic Teacher Management**: Add, update, and track teachers with availability schedules, qualifications, and contract hours
- **Course Progress Tracking**: Monitor yearly hour requirements and completion rates for all courses
- **Intelligent Scheduling**: Automated constraint-based scheduling algorithm that:
  - Prioritizes courses based on urgency
  - Balances teacher workload
  - Respects availability and qualifications
  - Detects and reports conflicts
- **Weekly Updates**: Flexible system for updating parameters each week (teachers on leave, active courses, holidays)
- **Comprehensive Reporting**: Generate timetables, summaries, progress reports, and export to CSV
- **Data Persistence**: JSON-based storage system (easily adaptable to SQLite)

## 🏗️ Architecture

The system is built with a modular, object-oriented design:

```
scheduling_system/
├── models.py              # Core data models (Teacher, Course, Week, ScheduleEntry)
├── data_store.py          # Data persistence layer (JSON/SQLite)
├── scheduling_engine.py   # Scheduling algorithm and constraint satisfaction
├── schedule_manager.py    # Main orchestrator
├── report_generator.py    # Report generation and exports
├── utils.py               # Utility functions and sample data generators
├── main.py                # CLI interface
└── data/                  # Data storage directory
    ├── teachers.json
    ├── courses.json
    ├── weeks/
    ├── schedules/
    └── summaries/
```

### Core Classes

1. **Teacher**: Manages teacher information, availability, qualifications, and contract hours
2. **Course**: Tracks course requirements, progress, and scheduling needs
3. **Week**: Represents a scheduling week with constraints and active entities
4. **ScheduleEntry**: Individual class session in the schedule
5. **SchedulingEngine**: Core algorithm for generating schedules
6. **ScheduleManager**: Orchestrates all operations
7. **ReportGenerator**: Creates various reports and exports
8. **DataStore**: Handles data persistence

## 📦 Installation

### Requirements

- Python 3.8 or higher
- No external dependencies required (uses only standard library)

### Setup

```bash
# Clone or download the repository
cd scheduling_system

# The system will create the data directory automatically on first run
python main.py
```

## 🚀 Quick Start

### Run the Example Simulation

The fastest way to see the system in action:

```bash
python main.py
```

Then select option **9. Run Example Simulation**

This will:
1. Initialize the system with 4 sample teachers and 9 sample courses
2. Create a sample week (Week 45)
3. Generate an optimized schedule
4. Display timetable and summary reports
5. Optionally approve the schedule and export to CSV

### Manual Step-by-Step

1. **Initialize the system**:
   ```bash
   python main.py
   # Select: 1. Initialize System with Sample Data
   ```

2. **Create a week**:
   ```bash
   # Select: 4. Manage Weeks
   # Then: Create New Week
   # Enter week number (e.g., 45)
   ```

3. **Generate schedule**:
   ```bash
   # Select: 5. Generate Weekly Schedule
   # Enter the week ID (e.g., 2025-W45)
   ```

4. **View reports**:
   ```bash
   # Select: 6. View Reports
   # Choose your report type
   ```

## 📖 Usage

### Command-Line Interface

The CLI provides an interactive menu system:

```
MAIN MENU
1. Initialize System with Sample Data
2. Manage Teachers
3. Manage Courses
4. Manage Weeks
5. Generate Weekly Schedule
6. View Reports
7. Export Data
8. View System Status
9. Run Example Simulation
0. Exit
```

### Programmatic Usage

You can also use the system programmatically:

```python
from schedule_manager import ScheduleManager
from utils import generate_sample_teachers, generate_sample_courses, generate_sample_week

# Initialize manager
manager = ScheduleManager(data_dir="data")

# Add teachers
teachers = generate_sample_teachers()
for teacher_data in teachers:
    manager.add_teacher(teacher_data)

# Add courses
courses = generate_sample_courses()
for course_data in courses:
    manager.add_course(course_data)

# Create a week
week_data = generate_sample_week(45)
week = manager.create_new_week(week_data)

# Generate schedule
schedule, stats = manager.generate_weekly_schedule(week.week_id)

# View reports
reports = manager.generate_reports(week.week_id)
print(reports['timetable'])
print(reports['summary'])

# Approve schedule
manager.approve_schedule(week.week_id)

# Export to CSV
manager.export_schedule_csv(week.week_id, "schedule.csv")
```

## 📊 Data Models

### Teacher Model

```python
{
    'teacher_id': 'T001',
    'name': 'Dr. Sarah Johnson',
    'specialization': 'Organic Chemistry',
    'qualified_courses': ['ORG_CHEM_THEORY', 'ORG_CHEM_LAB'],
    'annual_contract': {
        'total_hours_per_year': 720,
        'hours_completed_ytd': 0,
        'monthly_hour_targets': {...},
        'allowed_holiday_days_per_year': 20,
        'taken_holidays': []
    },
    'availability': {
        'Monday': ['08:00-10:00', '10:00-12:00'],
        'Tuesday': ['08:00-10:00', '14:00-16:00'],
        ...
    },
    'status': 'active'  # active, on_leave, removed
}
```

### Course Model

```python
{
    'course_id': 'ORG_CHEM_THEORY',
    'name': 'Organic Chemistry - Theory',
    'type': 'theoretical',  # or 'practical'
    'total_hours_per_year': 120,
    'hours_completed_ytd': 0,
    'required_teacher_specializations': ['Organic Chemistry'],
    'active': True,
    'weekly_hour_recommendations': 4
}
```

### Week Model

```python
{
    'week_id': '2025-W45',
    'week_number': 45,
    'year': 2025,
    'start_date': '2025-11-03',
    'end_date': '2025-11-09',
    'working_days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    'holidays': [],
    'daily_time_slots': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
    'teachers_on_leave': [],
    'active_courses': ['ORG_CHEM_THEORY', 'ORG_CHEM_LAB', ...],
    'status': 'planned'  # planned, scheduled, completed
}
```

## 🔧 API Reference

### ScheduleManager

Main orchestrator class for the scheduling system.

#### Methods

- `add_teacher(teacher_data: Dict) -> Teacher`: Add a new teacher
- `update_teacher(teacher_id: str, updates: Dict) -> Teacher`: Update teacher information
- `add_course(course_data: Dict) -> Course`: Add a new course
- `create_new_week(week_data: Dict) -> Week`: Create a new week
- `generate_weekly_schedule(week_id: str) -> Tuple[List[ScheduleEntry], Dict]`: Generate schedule
- `approve_schedule(week_id: str) -> bool`: Approve and finalize schedule
- `generate_reports(week_id: str) -> Dict[str, str]`: Generate all reports
- `export_schedule_csv(week_id: str, filename: str) -> bool`: Export to CSV

### SchedulingEngine

Core scheduling algorithm.

#### Methods

- `generate_schedule() -> List[ScheduleEntry]`: Generate complete schedule
- `detect_conflicts() -> List[Dict]`: Detect scheduling conflicts
- `get_scheduling_statistics() -> Dict`: Get scheduling statistics

#### Algorithm

1. **Prioritization**: Courses are prioritized by urgency score
   ```
   urgency_score = (hours_remaining / weeks_remaining) / weekly_target
   ```
   - Score > 1.2: Behind schedule (high priority)
   - Score < 0.8: Ahead of schedule (low priority)

2. **Teacher Selection**: Best teacher selected based on:
   - Qualification for the course
   - Availability in the time slot
   - Current workload balance
   - Remaining contract hours

3. **Constraint Satisfaction**:
   - No teacher double-booking
   - Respect availability windows
   - Honor leaves and holidays
   - Maintain qualification requirements

4. **Optimization**:
   - Group same-course sessions for continuity
   - Minimize teacher idle time
   - Balance workload across teachers

## 💡 Examples

### Example 1: Adding a New Teacher

```python
teacher_data = {
    'teacher_id': 'T005',
    'name': 'Dr. Lisa Martinez',
    'specialization': 'Biochemistry',
    'qualified_courses': ['BIOCHEM_101', 'BIOCHEM_LAB'],
    'annual_contract': {
        'total_hours_per_year': 650,
        'monthly_hour_targets': {
            '2025-09': 55, '2025-10': 60, ...
        },
        'allowed_holiday_days_per_year': 20
    },
    'availability': {
        'Monday': ['08:00-10:00', '10:00-12:00'],
        'Tuesday': ['14:00-16:00', '16:00-18:00'],
        ...
    }
}

manager.add_teacher(teacher_data)
```

### Example 2: Updating Teacher Status for Leave

```python
# Mark teacher as on leave for a specific week
manager.update_teacher_status('T001', 'on_leave', '2025-W46')

# Or update through the week
week = manager.weeks['2025-W46']
week.teachers_on_leave.append('T001')
manager.update_week('2025-W46', {'teachers_on_leave': week.teachers_on_leave})
```

### Example 3: Generating Multiple Weeks

```python
# Generate schedules for multiple weeks
for week_num in range(45, 50):
    week_data = generate_sample_week(week_num)
    week = manager.create_new_week(week_data)
    
    schedule, stats = manager.generate_weekly_schedule(week.week_id)
    
    print(f"Week {week_num}: {stats['total_hours']:.1f} hours scheduled")
    
    manager.approve_schedule(week.week_id)
```

### Example 4: Custom Scheduling Constraints

```python
# Create a week with custom constraints
week_data = {
    'week_id': '2025-W47',
    'week_number': 47,
    'year': 2025,
    'start_date': '2025-11-17',
    'end_date': '2025-11-23',
    'working_days': ['Monday', 'Tuesday', 'Thursday', 'Friday'],  # No Wednesday
    'holidays': ['Thursday'],  # Thanksgiving
    'daily_time_slots': ['08:00-10:00', '10:00-12:00', '14:00-16:00'],
    'teachers_on_leave': ['T002'],  # Teacher T002 on vacation
    'active_courses': ['ORG_CHEM_THEORY', 'INORG_CHEM_THEORY'],  # Limited courses
    'status': 'planned'
}

week = manager.create_new_week(week_data)
schedule, stats = manager.generate_weekly_schedule(week.week_id)
```

## 📈 Sample Output

### Weekly Timetable

```
====================================================================================================
                              WEEKLY TIMETABLE - 2025-W45
                      Week 45, 2025-11-03 to 2025-11-09
====================================================================================================

Time Slot      Monday              Tuesday             Wednesday           Thursday            Friday             
----------------------------------------------------------------------------------------------------
08:00-10:00    Organic Chemistry   Inorganic Chemis    Physical Chemist    Analytical Chemi    General Chemistr
10:00-12:00    Organic Chemistry   Inorganic Chemis    ---                 Physical Chemist    Analytical Chemi
14:00-16:00    Physical Chemistry  Organic Chemistry   Analytical Chemi    Inorganic Chemis    Organic Chemistry
16:00-18:00    ---                 Physical Chemistry  Physical Chemist    Analytical Chemi    Inorganic Chemis

====================================================================================================
```

### Weekly Summary

```
====================================================================================================
                         WEEKLY SUMMARY REPORT - 2025-W45
                      Generated: 2025-11-03T14:30:45.123456
====================================================================================================

OVERALL STATISTICS
----------------------------------------------------------------------------------------------------
  Total Classes Scheduled: 18
  Total Hours Scheduled: 36.0h
  Courses with Classes: 9
  Teachers Assigned: 4
  Average Hours per Teacher: 9.00h

COURSE PROGRESS
----------------------------------------------------------------------------------------------------
Course Name                         This Week    YTD          Remaining    Progress  
----------------------------------------------------------------------------------------------------
Organic Chemistry - Theory                  4h           4h         116h      3.3%
Organic Chemistry - Laboratory              2h           2h          78h      2.5%
Inorganic Chemistry - Theory                4h           4h          96h      4.0%
...

TEACHER WORKLOAD
----------------------------------------------------------------------------------------------------
Teacher Name                   This Week    YTD          Remaining    Progress  
----------------------------------------------------------------------------------------------------
Dr. Sarah Johnson                      10h        10.0h       710.0h      1.4%
Prof. Michael Chen                      8h         8.0h       672.0h      1.2%
Dr. Emily Rodriguez                     10h        10.0h       690.0h      1.4%
Dr. James Wilson                        8h         8.0h       652.0h      1.2%
```

## 🔍 Troubleshooting

### Common Issues

1. **No schedule generated**: Check that you have active teachers and courses
2. **Conflicts detected**: Review teacher availability and ensure no double-booking
3. **Low hours scheduled**: May indicate limited teacher availability or course-teacher mismatches

### Debug Mode

To see detailed scheduling process:

```python
# The scheduling engine prints detailed logs during generation
schedule, stats = manager.generate_weekly_schedule(week_id)
```

## 🚦 Future Enhancements

Potential improvements for production use:

1. **Room Management**: Add room booking and conflict detection
2. **Student Groups**: Handle multiple student sections
3. **Multi-Department**: Support for multiple departments
4. **Web Interface**: Streamlit or Flask-based UI
5. **Database Backend**: PostgreSQL or SQLite for larger deployments
6. **API Layer**: RESTful API for integration
7. **Email Notifications**: Automatic schedule distribution
8. **Calendar Integration**: Export to Google Calendar, Outlook
9. **Advanced Analytics**: Workload trends, efficiency metrics
10. **Machine Learning**: Predictive scheduling based on historical data

## 📝 License

This is a demonstration project for educational purposes.

## 👥 Contributing

This is a sample implementation. Feel free to adapt and extend for your specific needs.

## 📧 Support

For questions or issues, please refer to the inline documentation in the source code.
