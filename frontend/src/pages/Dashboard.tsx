import React from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const Dashboard: React.FC = () => {
  const { user } = useAuth()

  const stats = [
    { label: 'Pending Applications', value: '3', change: '+1', trend: 'up', color: 'amber' },
    { label: 'Approved Services', value: '12', change: '+2', trend: 'up', color: 'emerald' },
    { label: 'Total Applications', value: '28', change: '+5', trend: 'up', color: 'primary' },
    { label: 'Messages', value: '7', change: '+3', trend: 'up', color: 'violet' },
  ]

  const recentActivity = [
    { id: 1, title: 'Building Permit Application', status: 'In Review', date: '2 hours ago', icon: '🏗️' },
    { id: 2, title: 'Business License Renewal', status: 'Approved', date: 'Yesterday', icon: '✅' },
    { id: 3, title: 'Property Tax Payment', status: 'Completed', date: '3 days ago', icon: '🏠' },
    { id: 4, title: 'Water Service Request', status: 'Pending', date: '5 days ago', icon: '💧' },
  ]

  const quickActions = [
    { label: 'Apply for Permit', icon: '📋', to: '/services' },
    { label: 'View Applications', icon: '📄', to: '/applications' },
    { label: 'Browse Services', icon: '🏛️', to: '/services' },
    { label: 'Contact Support', icon: '💬', to: '#' },
  ]

  const colorMap: Record<string, string> = {
    amber: 'bg-amber-50 text-amber-700 border-amber-100',
    emerald: 'bg-emerald-50 text-emerald-700 border-emerald-100',
    primary: 'bg-primary-50 text-primary-700 border-primary-100',
    violet: 'bg-violet-50 text-violet-700 border-violet-100',
  }

  const statusColors: Record<string, string> = {
    'In Review': 'bg-amber-100 text-amber-700',
    Approved: 'bg-emerald-100 text-emerald-700',
    Completed: 'bg-slate-100 text-slate-700',
    Pending: 'bg-primary-100 text-primary-700',
  }

  return (
    <div className="space-y-8">
      <div className="flex items-start justify-between flex-wrap gap-4">
        <div>
          <h1 className="text-2xl md:text-3xl font-bold text-slate-900 mb-2">
            Welcome back, {user?.username || 'User'} 👋
          </h1>
          <p className="text-slate-600">
            Here's what's happening with your municipal services today.
          </p>
        </div>
        <Link
          to="/services"
          className="px-5 py-2.5 bg-primary-600 text-white font-medium rounded-xl hover:bg-primary-700 transition-colors flex items-center gap-2 shadow-sm"
        >
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 4v16m8-8H4" />
          </svg>
          New Application
        </Link>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-5">
        {stats.map((stat, idx) => (
          <div
            key={idx}
            className={`p-6 rounded-2xl border ${colorMap[stat.color]}`}
          >
            <div className="flex items-start justify-between mb-4">
              <p className="text-sm font-medium opacity-80">{stat.label}</p>
              <span className={`text-xs font-semibold ${stat.trend === 'up' ? 'text-emerald-600' : 'text-red-600'}`}>
                {stat.change}
              </span>
            </div>
            <p className="text-3xl font-bold">{stat.value}</p>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {quickActions.map((action, idx) => (
          <Link
            key={idx}
            to={action.to}
            className="bg-white p-5 rounded-2xl border border-slate-200 hover:shadow-lg hover:border-primary-100 transition-all group"
          >
            <div className="text-3xl mb-3">{action.icon}</div>
            <p className="font-semibold text-slate-800 group-hover:text-primary-700 transition-colors">
              {action.label}
            </p>
          </Link>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 bg-white rounded-2xl border border-slate-200 p-6">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-lg font-bold text-slate-900">Recent Activity</h2>
            <Link to="/applications" className="text-sm text-primary-600 hover:text-primary-700 font-medium">
              View all &rarr;
            </Link>
          </div>
          <div className="space-y-3">
            {recentActivity.map((activity) => (
              <div
                key={activity.id}
                className="flex items-center justify-between p-4 rounded-xl bg-slate-50 hover:bg-slate-100 transition-colors"
              >
                <div className="flex items-center gap-4">
                  <div className="w-11 h-11 bg-white rounded-xl flex items-center justify-center text-xl border border-slate-200">
                    {activity.icon}
                  </div>
                  <div>
                    <p className="font-semibold text-slate-900">{activity.title}</p>
                    <p className="text-sm text-slate-500">{activity.date}</p>
                  </div>
                </div>
                <span className={`px-3 py-1.5 text-xs font-semibold rounded-lg ${statusColors[activity.status]}`}>
                  {activity.status}
                </span>
              </div>
            ))}
          </div>
        </div>

        <div className="bg-white rounded-2xl border border-slate-200 p-6">
          <h2 className="text-lg font-bold text-slate-900 mb-6">Announcements</h2>
          <div className="space-y-5">
            <div className="p-4 bg-primary-50 rounded-xl border border-primary-100">
              <h3 className="font-semibold text-primary-800 mb-1">System Maintenance</h3>
              <p className="text-sm text-primary-700 mb-2">
                Scheduled maintenance on Saturday, 10 PM - 2 AM.
              </p>
              <p className="text-xs text-primary-600">Aug 28, 2026</p>
            </div>
            <div className="p-4 bg-emerald-50 rounded-xl border border-emerald-100">
              <h3 className="font-semibold text-emerald-800 mb-1">New Service Available</h3>
              <p className="text-sm text-emerald-700 mb-2">
                Online waste management scheduling is now available.
              </p>
              <p className="text-xs text-emerald-600">Aug 25, 2026</p>
            </div>
            <div className="p-4 bg-amber-50 rounded-xl border border-amber-100">
              <h3 className="font-semibold text-amber-800 mb-1">Tax Filing Deadline</h3>
              <p className="text-sm text-amber-700 mb-2">
                Property tax filing deadline approaching - Sep 30.
              </p>
              <p className="text-xs text-amber-600">Aug 20, 2026</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
