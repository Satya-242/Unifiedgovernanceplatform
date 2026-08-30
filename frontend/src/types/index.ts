export type UserRole =
  | 'CITIZEN'
  | 'BUSINESS_OWNER'
  | 'MUNICIPAL_OFFICER'
  | 'DEPARTMENT_ADMIN'
  | 'MUNICIPAL_ADMIN'

export interface User {
  id: string | number
  username: string
  email: string
  role: UserRole
  phone?: string
  municipality?: string
  is_verified: boolean
}

export interface Tokens {
  access: string
  refresh: string
}

export interface AuthContextType {
  user: User | null
  tokens: Tokens | null
  isAuthenticated: boolean
  loading: boolean
  login: (email: string, password: string) => Promise<void>
  register: (data: {
    username: string
    email: string
    password: string
    confirm_password: string
    phone?: string
    municipality?: string
    role?: UserRole
  }) => Promise<void>
  logout: () => Promise<void>
  loadUser: () => Promise<void>
}
