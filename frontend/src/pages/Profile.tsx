import React, { useState } from 'react'
import { useAuth } from '../context/AuthContext'

const Profile: React.FC = () => {
  const { user } = useAuth()
  const [isEditing, setIsEditing] = useState(false)

  const [formData, setFormData] = useState({
    username: user?.username || '',
    email: user?.email || '',
    phone: user?.phone || '',
    municipality: user?.municipality || '',
  })
  const [saved, setSaved] = useState(false)

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData({ ...formData, [e.target.name]: e.target.value })
  }

  const handleSave = () => {
    setSaved(true)
    setIsEditing(false)
    setTimeout(() => setSaved(false), 3000)
  }

  const roleLabels: Record<string, string> = {
    CITIZEN: 'Citizen',
    BUSINESS_OWNER: 'Business Owner',
    MUNICIPAL_OFFICER: 'Municipal Officer',
    DEPARTMENT_ADMIN: 'Department Admin',
    MUNICIPAL_ADMIN: 'Municipal Admin',
  }

  const accountActivity = [
    { action: 'Logged in', date: 'Today, 14:32', type: 'auth' },
    { action: 'Updated password', date: '2 days ago', type: 'security' },
    { action: 'Submitted Building Permit application', date: '3 days ago', type: 'application' },
    { action: 'Logged in from new device', date: '5 days ago', type: 'auth' },
    { action: 'Registered account', date: 'Aug 15, 2026', type: 'auth' },
  ]

  const activityIcons: Record<string, string> = {
    auth: '🔐',
    security: '🛡️',
    application: '📄',
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl md:text-3xl font-bold text-slate-900 mb-2">My Profile</h1>
        <p className="text-slate-600">Manage your account settings and personal information.</p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1 space-y-6">
          <div className="bg-white rounded-2xl border border-slate-200 p-6 text-center">
            <div className="relative inline-block mb-4">
              <div className="w-28 h-28 bg-primary-100 rounded-full flex items-center justify-center mx-auto border-4 border-white shadow-lg">
                <span className="text-4xl font-bold text-primary-700">
                  {user?.username?.charAt(0).toUpperCase() || 'U'}
                </span>
              </div>
              <button className="absolute bottom-0 right-0 w-10 h-10 bg-primary-600 text-white rounded-full flex items-center justify-center hover:bg-primary-700 transition-colors shadow-lg">
                <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 9a2 2 0 012-2h.93a2 2 0 001.664-.89l.812-1.22A2 2 0 0110.07 4h3.86a2 2 0 011.664.89l.812 1.22A2 2 0 0018.07 7H19a2 2 0 012 2v9a2 2 0 01-2 2H5a2 2 0 01-2-2V9z" />
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 13a3 3 0 11-6 0 3 3 0 016 0z" />
                </svg>
              </button>
            </div>

            <h2 className="text-xl font-bold text-slate-900">{user?.username}</h2>
            <p className="text-slate-500 text-sm mb-3">{user?.email}</p>
            <span className="inline-block px-3 py-1 bg-primary-50 text-primary-700 text-xs font-semibold rounded-full border border-primary-100">
              {roleLabels[user?.role || 'CITIZEN']}
            </span>

            <div className="mt-6 pt-6 border-t border-slate-100">
              <div className="flex items-center justify-center gap-2">
                {user?.is_verified ? (
                  <>
                    <span className="w-2 h-2 bg-emerald-500 rounded-full"></span>
                    <span className="text-sm text-emerald-600 font-medium">Account Verified</span>
                  </>
                ) : (
                  <>
                    <span className="w-2 h-2 bg-amber-500 rounded-full"></span>
                    <span className="text-sm text-amber-600 font-medium">Verification Pending</span>
                  </>
                )}
              </div>
            </div>
          </div>

          <div className="bg-white rounded-2xl border border-slate-200 p-6">
            <h3 className="font-bold text-slate-900 mb-5">Quick Actions</h3>
            <div className="space-y-2">
              <button className="w-full text-left px-4 py-3 rounded-xl hover:bg-slate-50 transition-colors flex items-center gap-3 text-slate-700">
                <span className="text-xl">🔑</span>
                <span className="font-medium">Change Password</span>
              </button>
              <button className="w-full text-left px-4 py-3 rounded-xl hover:bg-slate-50 transition-colors flex items-center gap-3 text-slate-700">
                <span className="text-xl">🔔</span>
                <span className="font-medium">Notification Settings</span>
              </button>
              <button className="w-full text-left px-4 py-3 rounded-xl hover:bg-slate-50 transition-colors flex items-center gap-3 text-slate-700">
                <span className="text-xl">🛡️</span>
                <span className="font-medium">Security Settings</span>
              </button>
              <button className="w-full text-left px-4 py-3 rounded-xl hover:bg-slate-50 transition-colors flex items-center gap-3 text-slate-700">
                <span className="text-xl">📦</span>
                <span className="font-medium">Download My Data</span>
              </button>
              <button className="w-full text-left px-4 py-3 rounded-xl hover:bg-red-50 transition-colors flex items-center gap-3 text-red-600">
                <span className="text-xl">⚠️</span>
                <span className="font-medium">Delete Account</span>
              </button>
            </div>
          </div>
        </div>

        <div className="lg:col-span-2 space-y-6">
          <div className="bg-white rounded-2xl border border-slate-200 p-6">
            <div className="flex items-center justify-between mb-6">
              <h3 className="text-lg font-bold text-slate-900">Personal Information</h3>
              {!isEditing ? (
                <button
                  onClick={() => setIsEditing(true)}
                  className="px-4 py-2 text-sm font-medium text-primary-600 border border-primary-200 bg-primary-50 rounded-lg hover:bg-primary-100 transition-colors"
                >
                  Edit Profile
                </button>
              ) : (
                <div className="flex gap-2">
                  <button
                    onClick={() => setIsEditing(false)}
                    className="px-4 py-2 text-sm font-medium text-slate-600 border border-slate-200 rounded-lg hover:bg-slate-50 transition-colors"
                  >
                    Cancel
                  </button>
                  <button
                    onClick={handleSave}
                    className="px-4 py-2 text-sm font-medium text-white bg-primary-600 rounded-lg hover:bg-primary-700 transition-colors"
                  >
                    Save Changes
                  </button>
                </div>
              )}
            </div>

            {saved && (
              <div className="mb-6 p-4 bg-emerald-50 border border-emerald-100 rounded-xl">
                <p className="text-sm text-emerald-700 font-medium">✓ Profile updated successfully!</p>
              </div>
            )}

            <div className="grid grid-cols-1 md:grid-cols-2 gap-5">
              <div>
                <label className="block text-sm font-medium text-slate-500 mb-2">Username</label>
                <input
                  type="text"
                  name="username"
                  value={formData.username}
                  onChange={handleChange}
                  disabled={!isEditing}
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 bg-slate-50 disabled:bg-slate-50 disabled:text-slate-900 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-500 mb-2">Email Address</label>
                <input
                  type="email"
                  name="email"
                  value={formData.email}
                  onChange={handleChange}
                  disabled={!isEditing}
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 bg-slate-50 disabled:bg-slate-50 disabled:text-slate-900 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-500 mb-2">Phone Number</label>
                <input
                  type="tel"
                  name="phone"
                  value={formData.phone}
                  onChange={handleChange}
                  disabled={!isEditing}
                  placeholder="+1 (555) 000-0000"
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 bg-slate-50 disabled:bg-slate-50 disabled:text-slate-900 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-500 mb-2">Municipality</label>
                <input
                  type="text"
                  name="municipality"
                  value={formData.municipality}
                  onChange={handleChange}
                  disabled={!isEditing}
                  placeholder="City / Municipality"
                  className="w-full px-4 py-3 rounded-xl border border-slate-200 bg-slate-50 disabled:bg-slate-50 disabled:text-slate-900 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-500 mb-2">Role</label>
                <div className="px-4 py-3 rounded-xl border border-slate-200 bg-slate-50 text-slate-900">
                  {roleLabels[user?.role || 'CITIZEN']}
                </div>
              </div>
              <div>
                <label className="block text-sm font-medium text-slate-500 mb-2">User ID</label>
                <div className="px-4 py-3 rounded-xl border border-slate-200 bg-slate-50 text-slate-900 font-mono text-sm">
                  UG-{String(user?.id || '000001').padStart(6, '0')}
                </div>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-2xl border border-slate-200 p-6">
            <h3 className="text-lg font-bold text-slate-900 mb-6">Account Activity</h3>
            <div className="space-y-0">
              {accountActivity.map((activity, idx) => (
                <div
                  key={idx}
                  className={`flex items-center gap-4 py-4 ${
                    idx !== accountActivity.length - 1 ? 'border-b border-slate-100' : ''
                  }`}
                >
                  <div className="w-10 h-10 bg-slate-50 rounded-xl flex items-center justify-center text-lg border border-slate-200 flex-shrink-0">
                    {activityIcons[activity.type] || '📌'}
                  </div>
                  <div className="flex-1">
                    <p className="font-medium text-slate-800">{activity.action}</p>
                  </div>
                  <p className="text-sm text-slate-500 whitespace-nowrap">{activity.date}</p>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Profile
