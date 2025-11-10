"""
utils.py
Utility functions and sample data generation
"""

from datetime import datetime, timedelta
from typing import Dict, List


def generate_sample_teachers() -> List[Dict]:
    """
    Generate sample teacher data for testing.
    
    Returns:
        List of teacher dictionaries
    """
    return [
        {
            'teacher_id': 'T001',
            'name': 'Dr. Sarah Johnson',
            'specialization': 'Organic Chemistry',
            'qualified_courses': ['ORG_CHEM_THEORY', 'ORG_CHEM_LAB', 'GENERAL_CHEM'],
            'annual_contract': {
                'total_hours_per_year': 720,
                'hours_completed_ytd': 0,
                'monthly_hour_targets': {
                    '2025-09': 60, '2025-10': 65, '2025-11': 60, '2025-12': 50,
                    '2026-01': 55, '2026-02': 60, '2026-03': 65, '2026-04': 60,
                    '2026-05': 65, '2026-06': 60
                },
                'allowed_holiday_days_per_year': 20,
                'taken_holidays': []
            },
            'availability': {
                'Monday': ['08:00-10:00', '10:00-12:00', '14:00-16:00'],
                'Tuesday': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Wednesday': ['08:00-10:00', '14:00-16:00', '16:00-18:00'],
                'Thursday': ['08:00-10:00', '10:00-12:00', '14:00-16:00'],
                'Friday': ['08:00-10:00', '10:00-12:00']
            },
            'status': 'active'
        },
        {
            'teacher_id': 'T002',
            'name': 'Prof. Michael Chen',
            'specialization': 'Inorganic Chemistry',
            'qualified_courses': ['INORG_CHEM_THEORY', 'INORG_CHEM_LAB', 'GENERAL_CHEM'],
            'annual_contract': {
                'total_hours_per_year': 680,
                'hours_completed_ytd': 0,
                'monthly_hour_targets': {
                    '2025-09': 55, '2025-10': 60, '2025-11': 58, '2025-12': 48,
                    '2026-01': 52, '2026-02': 58, '2026-03': 62, '2026-04': 58,
                    '2026-05': 62, '2026-06': 57
                },
                'allowed_holiday_days_per_year': 20,
                'taken_holidays': []
            },
            'availability': {
                'Monday': ['08:00-10:00', '10:00-12:00'],
                'Tuesday': ['08:00-10:00', '10:00-12:00', '14:00-16:00'],
                'Wednesday': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Thursday': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Friday': ['08:00-10:00', '10:00-12:00', '14:00-16:00']
            },
            'status': 'active'
        },
        {
            'teacher_id': 'T003',
            'name': 'Dr. Emily Rodriguez',
            'specialization': 'Physical Chemistry',
            'qualified_courses': ['PHYS_CHEM_THEORY', 'PHYS_CHEM_LAB', 'ANALYTICAL_CHEM'],
            'annual_contract': {
                'total_hours_per_year': 700,
                'hours_completed_ytd': 0,
                'monthly_hour_targets': {
                    '2025-09': 58, '2025-10': 62, '2025-11': 60, '2025-12': 50,
                    '2026-01': 54, '2026-02': 60, '2026-03': 64, '2026-04': 60,
                    '2026-05': 64, '2026-06': 58
                },
                'allowed_holiday_days_per_year': 20,
                'taken_holidays': []
            },
            'availability': {
                'Monday': ['10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Tuesday': ['08:00-10:00', '10:00-12:00', '14:00-16:00'],
                'Wednesday': ['08:00-10:00', '10:00-12:00'],
                'Thursday': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Friday': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00']
            },
            'status': 'active'
        },
        {
            'teacher_id': 'T004',
            'name': 'Dr. James Wilson',
            'specialization': 'Analytical Chemistry',
            'qualified_courses': ['ANALYTICAL_CHEM', 'ANALYTICAL_LAB', 'GENERAL_CHEM'],
            'annual_contract': {
                'total_hours_per_year': 660,
                'hours_completed_ytd': 0,
                'monthly_hour_targets': {
                    '2025-09': 54, '2025-10': 58, '2025-11': 56, '2025-12': 46,
                    '2026-01': 50, '2026-02': 56, '2026-03': 60, '2026-04': 56,
                    '2026-05': 60, '2026-06': 54
                },
                'allowed_holiday_days_per_year': 20,
                'taken_holidays': []
            },
            'availability': {
                'Monday': ['08:00-10:00', '14:00-16:00', '16:00-18:00'],
                'Tuesday': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Wednesday': ['10:00-12:00', '14:00-16:00', '16:00-18:00'],
                'Thursday': ['08:00-10:00', '14:00-16:00'],
                'Friday': ['08:00-10:00', '10:00-12:00', '14:00-16:00']
            },
            'status': 'active'
        }
    ]


def generate_sample_courses() -> List[Dict]:
    """
    Generate sample course data for testing.
    
    Returns:
        List of course dictionaries
    """
    return [
        {
            'course_id': 'ORG_CHEM_THEORY',
            'name': 'Organic Chemistry - Theory',
            'type': 'theoretical',
            'total_hours_per_year': 120,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Organic Chemistry', 'General Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 4
        },
        {
            'course_id': 'ORG_CHEM_LAB',
            'name': 'Organic Chemistry - Laboratory',
            'type': 'practical',
            'total_hours_per_year': 80,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Organic Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 3
        },
        {
            'course_id': 'INORG_CHEM_THEORY',
            'name': 'Inorganic Chemistry - Theory',
            'type': 'theoretical',
            'total_hours_per_year': 100,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Inorganic Chemistry', 'General Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 4
        },
        {
            'course_id': 'INORG_CHEM_LAB',
            'name': 'Inorganic Chemistry - Laboratory',
            'type': 'practical',
            'total_hours_per_year': 70,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Inorganic Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 2
        },
        {
            'course_id': 'PHYS_CHEM_THEORY',
            'name': 'Physical Chemistry - Theory',
            'type': 'theoretical',
            'total_hours_per_year': 110,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Physical Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 4
        },
        {
            'course_id': 'PHYS_CHEM_LAB',
            'name': 'Physical Chemistry - Laboratory',
            'type': 'practical',
            'total_hours_per_year': 75,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Physical Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 2
        },
        {
            'course_id': 'ANALYTICAL_CHEM',
            'name': 'Analytical Chemistry - Theory',
            'type': 'theoretical',
            'total_hours_per_year': 90,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Analytical Chemistry', 'Physical Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 3
        },
        {
            'course_id': 'ANALYTICAL_LAB',
            'name': 'Analytical Chemistry - Laboratory',
            'type': 'practical',
            'total_hours_per_year': 60,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Analytical Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 2
        },
        {
            'course_id': 'GENERAL_CHEM',
            'name': 'General Chemistry',
            'type': 'theoretical',
            'total_hours_per_year': 95,
            'hours_completed_ytd': 0,
            'required_teacher_specializations': ['Organic Chemistry', 'Inorganic Chemistry', 
                                                'General Chemistry', 'Analytical Chemistry'],
            'active': True,
            'weekly_hour_recommendations': 3
        }
    ]


def generate_sample_week(week_number: int = 45) -> Dict:
    """
    Generate sample week data for testing.
    
    Args:
        week_number: Week number in the year
    
    Returns:
        Week dictionary
    """
    # Calculate dates for the week
    year = 2025
    jan_1 = datetime(year, 1, 1)
    start_date = jan_1 + timedelta(weeks=week_number-1)
    end_date = start_date + timedelta(days=6)
    
    return {
        'week_id': f'{year}-W{week_number:02d}',
        'week_number': week_number,
        'year': year,
        'start_date': start_date.strftime('%Y-%m-%d'),
        'end_date': end_date.strftime('%Y-%m-%d'),
        'working_days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
        'holidays': [],
        'daily_time_slots': ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00'],
        'teachers_on_leave': [],
        'active_courses': [
            'ORG_CHEM_THEORY', 'ORG_CHEM_LAB',
            'INORG_CHEM_THEORY', 'INORG_CHEM_LAB',
            'PHYS_CHEM_THEORY', 'PHYS_CHEM_LAB',
            'ANALYTICAL_CHEM', 'ANALYTICAL_LAB',
            'GENERAL_CHEM'
        ],
        'status': 'planned'
    }


def print_header(text: str, char: str = '=') -> None:
    """
    Print a formatted header.
    
    Args:
        text: Header text
        char: Character to use for border
    """
    width = 100
    print(f"\n{char * width}")
    print(f"{text.center(width)}")
    print(f"{char * width}\n")


def print_section(title: str) -> None:
    """
    Print a formatted section title.
    
    Args:
        title: Section title
    """
    print(f"\n{'─' * 100}")
    print(f"  {title}")
    print(f"{'─' * 100}")


def format_hours(hours: float) -> str:
    """
    Format hours for display.
    
    Args:
        hours: Number of hours
    
    Returns:
        Formatted string
    """
    return f"{hours:.1f}h"


def get_user_choice(prompt: str, options: List[str]) -> str:
    """
    Get user choice from a list of options.
    
    Args:
        prompt: Prompt message
        options: List of valid options
    
    Returns:
        Selected option
    """
    while True:
        print(f"\n{prompt}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        
        try:
            choice = input("\nEnter your choice (number): ").strip()
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return options[idx]
            else:
                print("Invalid choice. Please try again.")
        except (ValueError, IndexError):
            print("Invalid input. Please enter a number.")


def confirm_action(message: str) -> bool:
    """
    Ask user to confirm an action.
    
    Args:
        message: Confirmation message
    
    Returns:
        True if confirmed, False otherwise
    """
    while True:
        response = input(f"\n{message} (y/n): ").strip().lower()
        if response in ['y', 'yes']:
            return True
        elif response in ['n', 'no']:
            return False
        else:
            print("Please enter 'y' or 'n'.")
