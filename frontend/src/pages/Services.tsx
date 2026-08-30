import React, { useState } from 'react'

interface Service {
  id: number
  name: string
  description: string
  category: string
  icon: string
  processingTime: string
  fee: string
  status: 'available' | 'temporary_unavailable' | 'new'
}

const Services: React.FC = () => {
  const [searchQuery, setSearchQuery] = useState('')
  const [selectedCategory, setSelectedCategory] = useState('All')

  const services: Service[] = [
    {
      id: 1,
      name: 'Building Permit',
      description: 'Apply for construction, renovation, or demolition permits for residential and commercial properties.',
      category: 'Permits',
      icon: '🏗️',
      processingTime: '5-7 business days',
      fee: '$50 - $500',
      status: 'available',
    },
    {
      id: 2,
      name: 'Business License',
      description: 'Register or renew business operation licenses for various business types and sizes.',
      category: 'Licenses',
      icon: '💼',
      processingTime: '3-5 business days',
      fee: '$100 - $1000',
      status: 'available',
    },
    {
      id: 3,
      name: 'Birth Certificate',
      description: 'Request official birth certificates for official identification purposes.',
      category: 'Certificates',
      icon: '👶',
      processingTime: '2-3 business days',
      fee: '$25',
      status: 'available',
    },
    {
      id: 4,
      name: 'Marriage Certificate',
      description: 'Obtain official marriage registration certificates and related documents.',
      category: 'Certificates',
      icon: '💍',
      processingTime: '2-3 business days',
      fee: '$30',
      status: 'new',
    },
    {
      id: 5,
      name: 'Water & Sewer Connection',
      description: 'Apply for new water supply and sewerage connections for residential or commercial properties.',
      category: 'Utilities',
      icon: '💧',
      processingTime: '7-10 business days',
      fee: '$200 - $800',
      status: 'available',
    },
    {
      id: 6,
      name: 'Property Tax Payment',
      description: 'View and pay annual property taxes online with multiple payment options available.',
      category: 'Taxes',
      icon: '🏠',
      processingTime: 'Instant',
      fee: 'Varies',
      status: 'available',
    },
    {
      id: 7,
      name: 'Waste Management',
      description: 'Schedule waste collection, request special pickups, or report illegal dumping issues.',
      category: 'Utilities',
      icon: '🗑️',
      processingTime: '1-2 business days',
      fee: 'Free - $50',
      status: 'new',
    },
    {
      id: 8,
      name: 'Traffic Violation',
      description: 'View traffic violation details and pay fines online securely.',
      category: 'Payments',
      icon: '🚦',
      processingTime: 'Instant',
      fee: 'Varies',
      status: 'available',
    },
    {
      id: 9,
      name: 'Pet Registration',
      description: 'Register your pets and obtain official pet licenses required by the municipality.',
      category: 'Licenses',
      icon: '🐾',
      processingTime: '2 business days',
      fee: '$20 - $50',
      status: 'available',
    },
    {
      id: 10,
      name: 'Park & Facility Booking',
      description: 'Book public parks, community halls, sports facilities, and event venues.',
      category: 'Bookings',
      icon: '🌳',
      processingTime: '3-5 business days',
      fee: '$0 - $300',
      status: 'available',
    },
    {
      id: 11,
      name: 'Street Light Complaint',
      description: 'Report faulty or non-functional street lights in your neighborhood for repair.',
      category: 'Complaints',
      icon: '💡',
      processingTime: '1-3 business days',
      fee: 'Free',
      status: 'available',
    },
    {
      id: 12,
      name: 'Road Maintenance',
      description: 'Report potholes, road damage, or request road repair and maintenance services.',
      category: 'Complaints',
      icon: '🛣️',
      processingTime: '5-10 business days',
      fee: 'Free',
      status: 'temporary_unavailable',
    },
  ]

  const categories = ['All', 'Permits', 'Licenses', 'Certificates', 'Utilities', 'Taxes', 'Payments', 'Bookings', 'Complaints']

  const filteredServices = services.filter((service) => {
    const matchesSearch =
      service.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      service.description.toLowerCase().includes(searchQuery.toLowerCase())
    const matchesCategory = selectedCategory === 'All' || service.category === selectedCategory
    return matchesSearch && matchesCategory
  })

  const statusBadges: Record<Service['status'], string> = {
    available: 'bg-emerald-100 text-emerald-700',
    temporary_unavailable: 'bg-red-100 text-red-700',
    new: 'bg-primary-100 text-primary-700',
  }

  const statusLabels: Record<Service['status'], string> = {
    available: 'Available',
    temporary_unavailable: 'Temporarily Closed',
    new: 'New',
  }

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-2xl md:text-3xl font-bold text-slate-900 mb-2">Municipal Services</h1>
        <p className="text-slate-600">Browse and apply for all available government services.</p>
      </div>

      <div className="flex flex-col sm:flex-row gap-4">
        <div className="relative flex-1">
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
            placeholder="Search services by name or description..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            className="w-full pl-12 pr-4 py-3.5 bg-white rounded-xl border border-slate-200 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all"
          />
        </div>
        <select
          value={selectedCategory}
          onChange={(e) => setSelectedCategory(e.target.value)}
          className="px-4 py-3.5 bg-white rounded-xl border border-slate-200 focus:ring-2 focus:ring-primary-500 focus:border-transparent outline-none transition-all min-w-[180px]"
        >
          {categories.map((cat) => (
            <option key={cat} value={cat}>
              {cat}
            </option>
          ))}
        </select>
      </div>

      {filteredServices.length === 0 ? (
        <div className="bg-white rounded-2xl border border-slate-200 p-16 text-center">
          <div className="text-6xl mb-4">🔍</div>
          <h3 className="text-xl font-bold text-slate-900 mb-2">No services found</h3>
          <p className="text-slate-600">Try adjusting your search or filter criteria.</p>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {filteredServices.map((service) => (
            <div
              key={service.id}
              className="bg-white rounded-2xl border border-slate-200 p-6 hover:shadow-lg hover:border-primary-100 transition-all flex flex-col"
            >
              <div className="flex items-start justify-between mb-4">
                <div className="w-14 h-14 bg-slate-50 rounded-xl flex items-center justify-center text-3xl border border-slate-200">
                  {service.icon}
                </div>
                <span className={`px-3 py-1 text-xs font-semibold rounded-lg ${statusBadges[service.status]}`}>
                  {statusLabels[service.status]}
                </span>
              </div>

              <h3 className="text-lg font-bold text-slate-900 mb-2">{service.name}</h3>
              <span className="inline-block px-2.5 py-1 text-xs font-medium bg-slate-100 text-slate-600 rounded-lg w-fit mb-3">
                {service.category}
              </span>

              <p className="text-sm text-slate-600 mb-5 leading-relaxed flex-1">
                {service.description}
              </p>

              <div className="border-t border-slate-100 pt-4 mb-5 space-y-2">
                <div className="flex items-center justify-between text-sm">
                  <span className="text-slate-500">Processing Time</span>
                  <span className="font-medium text-slate-700">{service.processingTime}</span>
                </div>
                <div className="flex items-center justify-between text-sm">
                  <span className="text-slate-500">Fee Range</span>
                  <span className="font-medium text-slate-700">{service.fee}</span>
                </div>
              </div>

              <button
                disabled={service.status === 'temporary_unavailable'}
                className="w-full py-3 bg-primary-600 text-white font-semibold rounded-xl hover:bg-primary-700 transition-colors disabled:bg-slate-200 disabled:text-slate-400 disabled:cursor-not-allowed"
              >
                {service.status === 'temporary_unavailable' ? 'Unavailable' : 'Apply Now'}
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}

export default Services
