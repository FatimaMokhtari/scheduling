'use client'

import { useState, useEffect } from 'react'
import { Calendar, Users, BookOpen, TrendingUp, Plus, Play } from 'lucide-react'

export default function SchedulingApp() {
  const [teachers, setTeachers] = useState([])
  const [courses, setCourses] = useState([])
  const [schedule, setSchedule] = useState([])
  const [loading, setLoading] = useState(false)
  const [activeTab, setActiveTab] = useState('dashboard')
  const [stats, setStats] = useState({
    totalTeachers: 0,
    totalCourses: 0,
    hoursScheduled: 0,
    conflicts: 0
  })

  // Load initial data
  useEffect(() => {
    loadSampleData()
  }, [])

  const loadSampleData = () => {
    // Sample teachers
    setTeachers([
      {
        id: 'T001',
        name: 'Dr. Sarah Johnson',
        specialization: 'Organic Chemistry',
        qualified_courses: ['Organic Chemistry', 'General Chemistry'],
        availability: ['Monday 8-12', 'Tuesday 8-12', 'Wednesday 8-12']
      },
      {
        id: 'T002',
        name: 'Prof. Michael Chen',
        specialization: 'Inorganic Chemistry',
        qualified_courses: ['Inorganic Chemistry', 'General Chemistry'],
        availability: ['Monday 2-6', 'Tuesday 2-6', 'Thursday 8-12']
      },
      {
        id: 'T003',
        name: 'Dr. Emily Rodriguez',
        specialization: 'Physical Chemistry',
        qualified_courses: ['Physical Chemistry', 'Analytical Chemistry'],
        availability: ['Wednesday 2-6', 'Thursday 2-6', 'Friday 8-12']
      }
    ])

    // Sample courses
    setCourses([
      { id: 'C001', name: 'Organic Chemistry - Theory', type: 'theoretical', hours_per_year: 120, hours_completed: 0 },
      { id: 'C002', name: 'Inorganic Chemistry - Theory', type: 'theoretical', hours_per_year: 100, hours_completed: 0 },
      { id: 'C003', name: 'Physical Chemistry - Lab', type: 'practical', hours_per_year: 75, hours_completed: 0 }
    ])

    setStats({
      totalTeachers: 3,
      totalCourses: 3,
      hoursScheduled: 0,
      conflicts: 0
    })
  }

  const generateSchedule = async () => {
    setLoading(true)
    
    // Simulate schedule generation
    setTimeout(() => {
      const newSchedule = [
        { day: 'Monday', time: '08:00-10:00', teacher: 'Dr. Sarah Johnson', course: 'Organic Chemistry - Theory' },
        { day: 'Monday', time: '10:00-12:00', teacher: 'Dr. Sarah Johnson', course: 'Organic Chemistry - Theory' },
        { day: 'Monday', time: '14:00-16:00', teacher: 'Prof. Michael Chen', course: 'Inorganic Chemistry - Theory' },
        { day: 'Tuesday', time: '08:00-10:00', teacher: 'Dr. Sarah Johnson', course: 'General Chemistry' },
        { day: 'Wednesday', time: '14:00-16:00', teacher: 'Dr. Emily Rodriguez', course: 'Physical Chemistry - Lab' }
      ]
      
      setSchedule(newSchedule)
      setStats(prev => ({ ...prev, hoursScheduled: newSchedule.length * 2 }))
      setLoading(false)
    }, 2000)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-purple-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <div className="w-10 h-10 bg-gradient-to-r from-blue-600 to-purple-600 rounded-lg flex items-center justify-center">
                <Calendar className="w-6 h-6 text-white" />
              </div>
              <h1 className="text-2xl font-bold text-gray-900">School Scheduling Assistant</h1>
            </div>
            <button
              onClick={generateSchedule}
              disabled={loading}
              className="flex items-center space-x-2 px-6 py-2 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:from-blue-700 hover:to-purple-700 disabled:opacity-50 transition-all"
            >
              <Play className="w-4 h-4" />
              <span>{loading ? 'Generating...' : 'Generate Schedule'}</span>
            </button>
          </div>
        </div>
      </header>

      {/* Navigation Tabs */}
      <div className="max-w-7xl mx-auto px-4 mt-6">
        <div className="flex space-x-1 bg-white rounded-lg p-1 shadow-sm">
          {['dashboard', 'teachers', 'courses', 'schedule'].map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`flex-1 py-2 px-4 rounded-md font-medium transition-all ${
                activeTab === tab
                  ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white'
                  : 'text-gray-600 hover:bg-gray-100'
              }`}
            >
              {tab.charAt(0).toUpperCase() + tab.slice(1)}
            </button>
          ))}
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-4 py-6">
        {/* Dashboard Tab */}
        {activeTab === 'dashboard' && (
          <div className="space-y-6">
            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
              <StatCard icon={Users} title="Total Teachers" value={stats.totalTeachers} color="blue" />
              <StatCard icon={BookOpen} title="Total Courses" value={stats.totalCourses} color="purple" />
              <StatCard icon={Calendar} title="Hours Scheduled" value={stats.hoursScheduled} color="green" />
              <StatCard icon={TrendingUp} title="Conflicts" value={stats.conflicts} color="red" />
            </div>

            {/* Quick Actions */}
            <div className="bg-white rounded-xl shadow-sm p-6">
              <h2 className="text-xl font-bold text-gray-900 mb-4">Quick Actions</h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <ActionCard title="Add Teacher" description="Register a new teacher" icon={Plus} onClick={() => setActiveTab('teachers')} />
                <ActionCard title="Add Course" description="Create a new course" icon={Plus} onClick={() => setActiveTab('courses')} />
                <ActionCard title="View Schedule" description="See generated timetable" icon={Calendar} onClick={() => setActiveTab('schedule')} />
              </div>
            </div>
          </div>
        )}

        {/* Teachers Tab */}
        {activeTab === 'teachers' && (
          <div className="bg-white rounded-xl shadow-sm p-6">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-2xl font-bold text-gray-900">Teachers</h2>
              <button className="flex items-center space-x-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">
                <Plus className="w-4 h-4" />
                <span>Add Teacher</span>
              </button>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {teachers.map((teacher) => (
                <TeacherCard key={teacher.id} teacher={teacher} />
              ))}
            </div>
          </div>
        )}

        {/* Courses Tab */}
        {activeTab === 'courses' && (
          <div className="bg-white rounded-xl shadow-sm p-6">
            <div className="flex justify-between items-center mb-6">
              <h2 className="text-2xl font-bold text-gray-900">Courses</h2>
              <button className="flex items-center space-x-2 px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700">
                <Plus className="w-4 h-4" />
                <span>Add Course</span>
              </button>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              {courses.map((course) => (
                <CourseCard key={course.id} course={course} />
              ))}
            </div>
          </div>
        )}

        {/* Schedule Tab */}
        {activeTab === 'schedule' && (
          <div className="bg-white rounded-xl shadow-sm p-6">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">Weekly Schedule</h2>
            {schedule.length === 0 ? (
              <div className="text-center py-12">
                <Calendar className="w-16 h-16 text-gray-300 mx-auto mb-4" />
                <p className="text-gray-500 text-lg">No schedule generated yet</p>
                <button
                  onClick={generateSchedule}
                  className="mt-4 px-6 py-2 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-lg hover:from-blue-700 hover:to-purple-700"
                >
                  Generate Schedule Now
                </button>
              </div>
            ) : (
              <ScheduleTable schedule={schedule} />
            )}
          </div>
        )}
      </div>
    </div>
  )
}

// Component: Stat Card
function StatCard({ icon: Icon, title, value, color }) {
  const colors = {
    blue: 'from-blue-500 to-blue-600',
    purple: 'from-purple-500 to-purple-600',
    green: 'from-green-500 to-green-600',
    red: 'from-red-500 to-red-600'
  }

  return (
    <div className="bg-white rounded-xl shadow-sm p-6 border border-gray-100">
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-gray-600 mb-1">{title}</p>
          <p className="text-3xl font-bold text-gray-900">{value}</p>
        </div>
        <div className={`w-12 h-12 bg-gradient-to-br ${colors[color]} rounded-lg flex items-center justify-center`}>
          <Icon className="w-6 h-6 text-white" />
        </div>
      </div>
    </div>
  )
}

// Component: Action Card
function ActionCard({ title, description, icon: Icon, onClick }) {
  return (
    <button
      onClick={onClick}
      className="p-4 border-2 border-gray-200 rounded-xl hover:border-blue-500 hover:shadow-md transition-all text-left"
    >
      <Icon className="w-8 h-8 text-blue-600 mb-2" />
      <h3 className="font-semibold text-gray-900">{title}</h3>
      <p className="text-sm text-gray-600 mt-1">{description}</p>
    </button>
  )
}

// Component: Teacher Card
function TeacherCard({ teacher }) {
  return (
    <div className="border border-gray-200 rounded-xl p-4 hover:shadow-lg transition-all">
      <div className="flex items-start justify-between mb-3">
        <div className="w-12 h-12 bg-gradient-to-br from-blue-500 to-purple-500 rounded-full flex items-center justify-center text-white font-bold text-lg">
          {teacher.name.split(' ').map(n => n[0]).join('')}
        </div>
        <span className="px-3 py-1 bg-blue-100 text-blue-700 text-xs rounded-full font-medium">
          {teacher.id}
        </span>
      </div>
      <h3 className="font-bold text-gray-900 mb-1">{teacher.name}</h3>
      <p className="text-sm text-gray-600 mb-3">{teacher.specialization}</p>
      <div className="space-y-2">
        <div>
          <p className="text-xs text-gray-500 font-medium">Qualified Courses:</p>
          <div className="flex flex-wrap gap-1 mt-1">
            {teacher.qualified_courses.map((course, idx) => (
              <span key={idx} className="px-2 py-1 bg-purple-50 text-purple-700 text-xs rounded">
                {course}
              </span>
            ))}
          </div>
        </div>
        <div>
          <p className="text-xs text-gray-500 font-medium">Availability:</p>
          <p className="text-xs text-gray-700 mt-1">{teacher.availability.length} slots</p>
        </div>
      </div>
    </div>
  )
}

// Component: Course Card
function CourseCard({ course }) {
  const progress = (course.hours_completed / course.hours_per_year) * 100

  return (
    <div className="border border-gray-200 rounded-xl p-4 hover:shadow-lg transition-all">
      <div className="flex items-start justify-between mb-3">
        <span className={`px-3 py-1 text-xs rounded-full font-medium ${
          course.type === 'theoretical' 
            ? 'bg-blue-100 text-blue-700' 
            : 'bg-green-100 text-green-700'
        }`}>
          {course.type}
        </span>
        <span className="text-xs text-gray-500">{course.id}</span>
      </div>
      <h3 className="font-bold text-gray-900 mb-2">{course.name}</h3>
      <div className="space-y-2">
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">Total Hours:</span>
          <span className="font-semibold">{course.hours_per_year}h</span>
        </div>
        <div className="flex justify-between text-sm">
          <span className="text-gray-600">Completed:</span>
          <span className="font-semibold">{course.hours_completed}h</span>
        </div>
        <div>
          <div className="w-full bg-gray-200 rounded-full h-2">
            <div
              className="bg-gradient-to-r from-blue-500 to-purple-500 h-2 rounded-full transition-all"
              style={{ width: `${progress}%` }}
            />
          </div>
          <p className="text-xs text-gray-500 mt-1 text-right">{progress.toFixed(1)}%</p>
        </div>
      </div>
    </div>
  )
}

// Component: Schedule Table
function ScheduleTable({ schedule }) {
  const days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
  const times = ['08:00-10:00', '10:00-12:00', '14:00-16:00', '16:00-18:00']

  const getScheduleEntry = (day, time) => {
    return schedule.find(s => s.day === day && s.time === time)
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse">
        <thead>
          <tr>
            <th className="border border-gray-300 bg-gray-100 p-3 text-left font-semibold">Time</th>
            {days.map(day => (
              <th key={day} className="border border-gray-300 bg-gray-100 p-3 text-left font-semibold">
                {day}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {times.map(time => (
            <tr key={time}>
              <td className="border border-gray-300 p-3 font-medium bg-gray-50">{time}</td>
              {days.map(day => {
                const entry = getScheduleEntry(day, time)
                return (
                  <td key={`${day}-${time}`} className="border border-gray-300 p-3">
                    {entry ? (
                      <div className="bg-gradient-to-br from-blue-50 to-purple-50 p-2 rounded-lg">
                        <p className="font-semibold text-sm text-gray-900">{entry.course}</p>
                        <p className="text-xs text-gray-600 mt-1">{entry.teacher}</p>
                      </div>
                    ) : (
                      <span className="text-gray-400 text-sm">—</span>
                    )}
                  </td>
                )
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
