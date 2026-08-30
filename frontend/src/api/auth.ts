import apiClient from './client'
import type { User, Tokens } from '../types'

export interface RegisterData {
  username: string
  email: string
  password: string
  password2: string
  phone?: string
  municipality?: string
  role?: User['role']
}

export interface LoginData {
  email: string
  password: string
}

interface RawAuthResponse {
  user: User
  access: string
  refresh: string
}

export interface AuthResponse {
  user: User
  tokens: Tokens
}

const normalizeAuth = (raw: RawAuthResponse): AuthResponse => ({
  user: raw.user,
  tokens: { access: raw.access, refresh: raw.refresh },
})

export const register = async (data: RegisterData): Promise<AuthResponse> => {
  const response = await apiClient.post<RawAuthResponse>('/auth/register', data)
  return normalizeAuth(response.data)
}

export const login = async (data: LoginData): Promise<AuthResponse> => {
  const response = await apiClient.post<RawAuthResponse>('/auth/login', data)
  return normalizeAuth(response.data)
}

export const logout = async (): Promise<void> => {
  const refreshToken = localStorage.getItem('refresh_token')
  if (refreshToken) {
    await apiClient.post('/auth/logout', { refresh: refreshToken }).catch(() => {})
  }
}

export const getMe = async (): Promise<User> => {
  const response = await apiClient.get<User>('/auth/me')
  return response.data
}

export const refreshToken = async (): Promise<Tokens> => {
  const refresh = localStorage.getItem('refresh_token')
  const response = await apiClient.post<Tokens>('/auth/token/refresh/', { refresh })
  return response.data
}

