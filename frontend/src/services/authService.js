import api from './api'

const authService = {
  // Login user
  async login(credentials) {
    try {
      const response = await api.post('/auth/login', credentials)
      return response
    } catch (error) {
      throw this.handleError(error)
    }
  },

  // Register new user
  async register(userData) {
    try {
      const response = await api.post('/auth/register', userData)
      return response
    } catch (error) {
      throw this.handleError(error)
    }
  },

  // Get current user's profile
  async getCurrentUser() {
    try {
      const response = await api.get('/auth/me')
      return response.data
    } catch (error) {
      throw this.handleError(error)
    }
  },

  // Logout user
  logout() {
    // Clear local storage
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    
    // Remove auth header
    delete api.defaults.headers.common['Authorization']
  },

  // Check if user is authenticated
  isAuthenticated() {
    return !!localStorage.getItem('token')
  },

  // Get user from local storage
  getUser() {
    const user = localStorage.getItem('user')
    return user ? JSON.parse(user) : null
  },

  // Set auth token in axios headers
  setAuthHeader(token) {
    if (token) {
      api.defaults.headers.common['Authorization'] = `Bearer ${token}`
    }
  },

  // Remove auth token from axios headers
  removeAuthHeader() {
    delete api.defaults.headers.common['Authorization']
  },

  // Handle API errors
  handleError(error) {
    console.error('Auth Service Error:', error)
    
    // Handle network errors
    if (error.message === 'Network Error') {
      return new Error('Unable to connect to the server. Please check your internet connection.')
    }
    
    // Handle API response errors
    if (error.response) {
      // The request was made and the server responded with a status code
      // that falls out of the range of 2xx
      const { status, data } = error.response
      
      if (status === 400 && data.error) {
        return new Error(data.error || 'Invalid request. Please check your input.')
      } else if (status === 401) {
        return new Error('Session expired. Please log in again.')
      } else if (status === 403) {
        return new Error('You do not have permission to perform this action.')
      } else if (status === 404) {
        return new Error('The requested resource was not found.')
      } else if (status >= 500) {
        return new Error('A server error occurred. Please try again later.')
      }
    } else if (error.request) {
      // The request was made but no response was received
      return new Error('No response from server. Please try again.')
    }
    
    // Default error message
    return error.message || 'An unexpected error occurred.'
  }
}

export default authService
