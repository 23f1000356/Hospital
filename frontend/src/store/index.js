import { createStore } from 'vuex'
import authService from '../services/authService'
import router from '../router'

const store = createStore({
  state: {
    user: null,
    token: localStorage.getItem('token') || null,
    isAuthenticated: !!localStorage.getItem('token')
  },

  mutations: {
    SET_TOKEN(state, token) {
      state.token = token
      state.isAuthenticated = !!token
      if (token) {
        localStorage.setItem('token', token)
      } else {
        localStorage.removeItem('token')
      }
    },

    SET_USER(state, user) {
      state.user = user
      if (user) {
        localStorage.setItem('user', JSON.stringify(user))
      } else {
        localStorage.removeItem('user')
      }
    },

    LOGOUT(state) {
      state.user = null
      state.token = null
      state.isAuthenticated = false
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    }
  },

  actions: {
    async login({ commit }, { email, password }) {
      try {
        const response = await authService.login({ email, password })
        const { access_token, user } = response.data
        
        commit('SET_TOKEN', access_token)
        commit('SET_USER', user)
        
        // Set default authorization header for axios
        authService.setAuthHeader(access_token)
        
        return Promise.resolve(user)
      } catch (error) {
        commit('LOGOUT')
        return Promise.reject(error)
      }
    },

    async register({ commit }, userData) {
      try {
        const response = await authService.register(userData)
        const { access_token, user } = response.data
        
        commit('SET_TOKEN', access_token)
        commit('SET_USER', user)
        authService.setAuthHeader(access_token)
        
        return Promise.resolve(user)
      } catch (error) {
        return Promise.reject(error)
      }
    },

    logout({ commit }) {
      commit('LOGOUT')
      authService.removeAuthHeader()
      router.push('/login')
    },

    initialize({ commit }) {
      const token = localStorage.getItem('token')
      const userStr = localStorage.getItem('user')
      
      if (token && userStr) {
        try {
          const user = JSON.parse(userStr)
          commit('SET_TOKEN', token)
          commit('SET_USER', user)
          authService.setAuthHeader(token)
        } catch (e) {
          commit('LOGOUT')
        }
      } else {
        commit('LOGOUT')
      }
    }
  },

  getters: {
    isAuthenticated: state => state.isAuthenticated,
    currentUser: state => state.user,
    userRole: state => state.user?.role,
    token: state => state.token,
    isAdmin: state => state.user?.role === 'admin',
    isDoctor: state => state.user?.role === 'doctor',
    isPatient: state => state.user?.role === 'patient'
  }
})

// Initialize store when app starts
store.dispatch('initialize')

export default store
