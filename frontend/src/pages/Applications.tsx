import React, { useState } from 'react'

interface Application {
  id: string
  service: string
  submittedAt: string
  status: 'submitted' | 'in_review' | 'approved' | 'rejected' | 'pending_payment' | 'completed'
  referenceNo: string
  assignee: string
  icon: string
}

const Applications: React.FC = () => {
  const [filter, setFilter] = useState<'all' | 'pending' | 'approved' | 'rejected'>('all')
  const [searchQuery, setSearchQuery] = useState('')

  const applications: Application[] = [
    {
      id: '1',
      service: 'Building Permit',
      submittedAt: '2026-08-28 14:30',
      status: 'in_review',
      referenceNo: 'BP-2026-0828-001',
      assignee: 'Eng. Robert Kimani',
      icon: '🏗️',
    },
    {
      id: '2',
      service: 'Business License Renewal',
      submittedAt: '2026-08-27 09:15',
      status: 'approved',
      referenceNo: 'BLR-2026-0827-003',
      assignee: 'Ms. Sarah Johnson',
      icon: '💼',
    },
    {
      id: '3',
      service: 'Water Service Connection',
      submittedAt: '2026-08-25 11:45',
      status: 'pending_payment',
      referenceNo: 'WSC-2026-0825-007',
      assignee: 'Water Department',
      icon: '💧',
    },
    {
      id: '4',
      service: 'Birth Certificate Request',
      submittedAt: '2026-08-24 16:20',
      status: 'completed',
      referenceNo: 'BCR-2026-0824-012',
      assignee: 'Civil Registry',
      icon: '👶',
    },
    {
      id: '5',
      service: 'Property Tax Payment',
      submittedAt: '2026-08-22 10:00',
      status: 'completed',
      referenceNo: 'PTP-2026-0822-045',
      assignee: 'Revenue Department',
      icon: '🏠',
    },
    {
      id: '6',
      service: 'Park Facility Booking',
      submittedAt: '2026-08-20 15:30',
      status: 'rejected',
      referenceNo: 'PFB-2026-0820-008',
      assignee: 'Recreation Department',
      icon: '🌳',
    },
    {
      id: '7',
      service: 'Pet Registration',
      submittedAt: '2026-08-18 08:45',
      status: 'submitted',
      referenceNo: 'PR-2026-0818-023',
      assignee: 'Animal Control',
      icon: '🐾',
    },
  ]

  const statusConfig: Record<Application['status'], { label: string; badge: string; bar: string }> = {
    submitted: {
      label: 'Submitted',
      badge: 'bg-slate-100 text-slate-700',
      bar: 'w-1/5 bg-slate-500',
    },
    in_review: {
      label: 'In Review',
      badge: 'bg-amber-100 text-amber-700',
      bar: 'w-2/5 bg-amber-500',
    },
    pending_payment: {
      label: 'Pending Payment',
      badge: 'bg-violet-100 text-violet-700',
      bar: 'w-3/5 bg-violet-500',
    },
    approved: {
      label: 'Approved',
      badge: 'bg-primary-100 text-primary-700',
      bar: 'w-4/5 bg-primary-500',
    },
    rejected: {
      label: 'Rejected',
      badge: 'bg-red-100 text-red-700',
      bar: 'w-1/5 bg-red-500',
    },
    completed: {
      label: 'Completed',
      badge: 'bg-emerald-100 text-emerald-700',
      bar: 'w-full bg-emerald-500',
    },
  }

  const filteredApplications = applications.filter((app) => {
    const matchesSearch =
      app.service.toLowerCase().includes(searchQuery.toLowerCase()) ||
      app.referenceNo.toLowerCase().includes(searchQuery.toLowerCase())

    const matchesFilter =
      filter === 'all' ||
      (filter === 'pending' && ['submitted', 'in_review', 'pending_payment'].includes(app.status)) ||
      (filter === 'approved' && app.status === 'approved') ||
      (filter === 'rejected' && app.status === 'rejected')

    return matchesSearch && matchesFilter
  })

  const filterCounts = {
    all: applications.length,
    pending: applications.filter((a) => ['submitted', 'in_review', 'pending_payment'].includes(a.status)).length,
    approved: applications.filter((a) => a.status === 'approved').length,
    rejected: applications.filter((a) => a.status === 'rejected').length,
  }

  const filters: Array<{ key: typeof filter; label: string }> = [
    { key: 'all', label: 'All' },
    { key: 'pending', label: 'Pending' },
    { key: 'approved', label: 'Approved' },
    { key: 'rejected', label: 'Rejected' },
  ]

  return (
    <div className="space-y-8">
      <div className="flex items-start justify-between flex-wrap gap-4">
        <div>
          <h1 className="text-2xl md:text-3xl font-bold text-slate-900 mb-2">My Applications</h1>
          <p className="text-slate-600">Track and manage all your service applications in one place.</p>
        </div>
        <button className="px-5 py-2.5 bg-white border border-slate-200 text-slate-700 font-medium rounded-xl hover:bg-slate-50 transition-colors flex items-center gap-2">
          <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 10v6m0 0l-3-3m3 3l3-3m2 8H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
          </svg>
          Export Report
        </button>
      </div>

      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {filters.map((f) => (
          <button
            key={f.key}
            onClick={() => setFilter(f.key)}
            className={`p-5 rounded-2xl border text-left transition-all ${
              filter === f.key
                ? 'bg-primary-50 border-primary-200'
                : 'bg-white border-slate-200 hover:bg-slate-50'
            }`}
          >
            <p className={`text-sm font-medium mb-1 ${filter === f.key ? 'text-primary-600' : 'text-slate-500'}`}>
              {f.label}
            </p>
            <p className={`text-3xl font-bold ${filter === f.key ? 'text-primary-700' : 'text-slate-900'}`}>
              {filterCounts[f.key]}
            </p>
          </button>
        ))}
      </div>

      <div className="relative">
        <svg
          className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-slate-400"
          fill="none"
          stroke="currentColor"
          viewBox="0 0 24 24"
        >
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
        </svg>
        <input
          type="text"
          placeholder="Search by service name or reference number..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="w-full pl-12 pr-4 py-3.5 bg-white rounded-xl border border-slate-200 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all"
        />
      </div>

      {filteredApplications.length === 0 ? (
        <div className="bg-white rounded-2xl border border-slate-200 p-16 text-center">
          <div className="text-6xl mb-4">📋</div>
          <h3 className="text-xl font-bold text-slate-900 mb-2">No applications found</h3>
          <p className="text-slate-600 mb-6">You don't have any applications matching your criteria.</p>
        </div>
      ) : (
        <div className="space-y-4">
          {filteredApplications.map((app) => (
            <div
              key={app.id}
              className="bg-white rounded-2xl border border-slate-200 p-6 hover:shadow-md transition-shadow"
            >
              <div className="flex flex-col md:flex-row md:items-center gap-4 md:gap-6">
                <div className="w-14 h-14 bg-slate-50 rounded-xl flex items-center justify-center text-3xl border border-slate-200 flex-shrink-0">
                  {app.icon}
                </div>

                <div className="flex-1 min-w-0">
                  <div className="flex items-start justify-between gap-4 mb-2">
                    <div>
                      <h3 className="font-bold text-slate-900 text-lg">{app.service}</h3>
                      <p className="text-sm text-slate-500">Ref: {app.referenceNo}</p>
                    </div>
                    <span className={`px-3 py-1.5 text-xs font-semibold rounded-lg whitespace-nowrap ${statusConfig[app.status].badge}`}>
                      {statusConfig[app.status].label}
                    </span>
                  </div>

                  <div className="mt-4 mb-3">
                    <div className="h-2 bg-slate-100 rounded-full overflow-hidden">
                      <div className={`h-full rounded-full transition-all ${statusConfig[app.status].bar}`}></div>
                    </div>
                  </div>

                  <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-sm">
                    <div>
                      <p className="text-slate-500 mb-0.5">Submitted</p>
                      <p className="font-medium text-slate-700">{app.submittedAt}</p>
                    </div>
                    <div>
                      <p className="text-slate-500 mb-0.5">Assigned To</p>
                      <p className="font-medium text-slate-700">{app.assignee}</p>
                    </div>
                    <div className="flex items-end justify-end col-span-2 md:col-span-1 gap-2">
                      <button className="px-4 py-2 text-sm font-medium text-slate-700 border border-slate-200 rounded-lg hover:bg-slate-50 transition-colors">
                        View Details
                      </button>
                      {app.status === 'pending_payment' && (
                        <button className="px-4 py-2 text-sm font-medium text-white bg-primary-600 rounded-lg hover:bg-primary-700 transition-colors">
                          Pay Now
                        </button>
                      )}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default Applications
