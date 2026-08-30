import React from 'react'
import { Link } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

const NotFound: React.FC = () => {
  const { isAuthenticated } = useAuth()

  return (
    <div className="min-h-screen bg-slate-50 flex items-center justify-center px-4 py-12">
      <div className="w-full max-w-lg text-center">
        <div className="text-[120px] font-black text-primary-600 leading-none mb-2 select-none">
          404
        </div>
        <div className="relative h-2 w-48 mx-auto mb-8 bg-slate-200 rounded-full overflow-hidden">
          <div className="absolute inset-y-0 left-0 w-1/3 bg-primary-500 rounded-full animate-pulse"></div>
        </div>

        <h1 className="text-3xl md:text-4xl font-bold text-slate-900 mb-4">
          Page not found
        </h1>
        <p className="text-slate-600 text-lg mb-8 max-w-md mx-auto leading-relaxed">
          Sorry, we couldn't find the page you're looking for. It might have been moved or doesn't exist.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-3">
          <Link
            to={isAuthenticated ? '/dashboard' : '/'}
            className="w-full sm:w-auto px-8 py-3.5 bg-primary-600 text-white font-semibold rounded-xl hover:bg-primary-700 transition-colors shadow-lg shadow-primary-600/20"
          >
            {isAuthenticated ? 'Back to Dashboard' : 'Back to Home'}
          </Link>
          <Link
            to={isAuthenticated ? '/services' : '/login'}
            className="w-full sm:w-auto px-8 py-3.5 bg-white text-slate-800 font-semibold rounded-xl border border-slate-200 hover:bg-slate-50 transition-colors"
          >
            {isAuthenticated ? 'Browse Services' : 'Go to Login'}
          </Link>
        </div>

        <div className="mt-16 p-6 bg-white rounded-2xl border border-slate-200 text-left">
          <h3 className="font-semibold text-slate-900 mb-4 flex items-center gap-2">
            <span className="text-lg">💡</span>
            Quick Links
          </h3>
          <div className="grid grid-cols-2 gap-3 text-sm">
            {isAuthenticated ? (
              <>
                <Link to="/dashboard" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Dashboard
                </Link>
                <Link to="/applications" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Applications
                </Link>
                <Link to="/services" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Services
                </Link>
                <Link to="/profile" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Profile
                </Link>
              </>
            ) : (
              <>
                <Link to="/" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Home
                </Link>
                <Link to="/login" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Login
                </Link>
                <Link to="/register" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Register
                </Link>
                <Link to="/dashboard" className="px-4 py-2.5 bg-slate-50 rounded-lg hover:bg-slate-100 text-slate-700 font-medium transition-colors">
                  Dashboard
                </Link>
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default NotFound
