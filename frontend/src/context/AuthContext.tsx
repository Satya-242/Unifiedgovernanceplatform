import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react'
import { Navigate, Outlet, useLocation } from 'react-router-dom'
import * as authApi from '../api/auth'
import type { User, Tokens, AuthContextType, UserRole } from '../types'

const AuthContext = createContext<AuthContextType | undefined>(undefined)

interface AuthProviderProps {
  children: ReactNode
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null)
  const [tokens, setTokens] = useState<Tokens | null>(null)
  const [loading, setLoading] = useState(true)

  const isAuthenticated = !!user && !!tokens

  useEffect(() => {
    const storedTokens = localStorage.getItem('access_token')
    const storedRefresh = localStorage.getItem('refresh_token')
    const storedUser = localStorage.getItem('user')

    if (storedTokens && storedRefresh) {
      setTokens({ access: storedTokens, refresh: storedRefresh })
    }
    if (storedUser) {
      try {
        setUser(JSON.parse(storedUser))
      } catch {
        localStorage.removeItem('user')
      }
    }

    if (storedTokens && !storedUser) {
      loadUser().finally(() => setLoading(false))
    } else {
      setLoading(false)
    }
  }, [])

  const loadUser = async () => {
    try {
      const currentUser = await authApi.getMe()
      setUser(currentUser)
      localStorage.setItem('user', JSON.stringify(currentUser))
    } catch {
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      localStorage.removeItem('user')
      setTokens(null)
      setUser(null)
    }
  }

  const login = async (email: string, password: string) => {
    const response = await authApi.login({ email, password })
    setTokens(response.tokens)
    setUser(response.user)
    localStorage.setItem('access_token', response.tokens.access)
    localStorage.setItem('refresh_token', response.tokens.refresh)
    localStorage.setItem('user', JSON.stringify(response.user))
  }

  const register = async (data: {
    username: string
    email: string
    password: string
    confirm_password: string
    phone?: string
    municipality?: string
    role?: UserRole
  }) => {
    const response = await authApi.register(data)
    setTokens(response.tokens)
    setUser(response.user)
    localStorage.setItem('access_token', response.tokens.access)
    localStorage.setItem('refresh_token', response.tokens.refresh)
    localStorage.setItem('user', JSON.stringify(response.user))
  }

  const logout = async () => {
    await authApi.logout()
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    localStorage.removeItem('user')
    setUser(null)
    setTokens(null)
  }

  const value: AuthContextType = {
    user,
    tokens,
    isAuthenticated,
    loading,
    login,
    register,
    logout,
    loadUser,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = (): AuthContextType => {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}

interface ProtectedRouteProps {}

export const ProtectedRoute: React.FC<ProtectedRouteProps> = () => {
  const { isAuthenticated, loading } = useAuth()
  const location = useLocation()

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-50">
        <div className="animate-spin rounded-full h-12 w-12 border-4 border-primary-500 border-t-transparent"></div>
      </div>
    )
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" state={{ from: location }} replace />
  }

  return <Outlet />
}
