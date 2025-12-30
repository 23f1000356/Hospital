<template>
  <div class="d-flex min-vh-100 bg-light">
    <Sidebar :role="userRole" :isOpen="sidebarOpen" @close="closeSidebar" />
    
    <!-- Mobile Menu Button -->
    <button
      @click="sidebarOpen = !sidebarOpen"
      class="position-fixed top-0 start-0 d-md-none p-2 rounded-2 bg-white border shadow-sm m-3"
      style="z-index: 1050;"
      aria-label="Toggle menu"
    >
      <span class="fs-4">☰</span>
    </button>

    <!-- Mobile Overlay -->
    <div
      v-if="sidebarOpen"
      class="position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-md-none"
      style="z-index: 1040;"
      @click="sidebarOpen = false"
    ></div>
    
    <main class="flex-fill p-3 p-md-4 pt-5 pt-md-3">
      <!-- Header -->
      <div class="mb-4">
        <h1 class="fs-2 fw-bold text-dark mb-0">Settings</h1>
        <p class="text-secondary mt-2 mb-0">Manage your account settings and preferences</p>
      </div>

      <div class="row g-3">
        <!-- Profile Card -->
        <div class="col-lg-3">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="p-4">
              <div class="d-flex flex-column align-items-center text-center">
                <div class="rounded-circle border border-primary overflow-hidden bg-light mb-3 d-flex align-items-center justify-content-center" style="width: 6rem; height: 6rem;">
                  <img 
                    src="https://i.pravatar.cc/150?img=8" 
                    alt="Profile"
                    @error="handleImageError"
                    class="w-100 h-100 object-fit-cover"
                  />
                  <span class="text-primary fs-4 position-absolute">{{ getInitials(patientData.name) }}</span>
                </div>
                <h3 class="fs-5 fw-bold text-dark mb-0">{{ patientData.name || 'Loading...' }}</h3>
                <p class="small text-secondary mt-1 mb-0">Patient ID: PT-{{ String(patientData.id || '').padStart(6, '0') }}</p>
                <span class="mt-3 px-3 py-1 bg-primary text-white border-0 rounded-2 small">Active</span>
                
                <button class="mt-4 w-100 px-3 py-2 border rounded-2 bg-white text-secondary">
                  Change Photo
                </button>
                
                <div class="mt-4 w-100 text-start">
                  <div class="d-flex align-items-center gap-3 small mb-2">
                    <span class="text-secondary">✉️</span>
                    <span class="text-secondary">{{ userEmail || 'N/A' }}</span>
                  </div>
                  <div class="d-flex align-items-center gap-3 small mb-2">
                    <span class="text-secondary">📞</span>
                    <span class="text-secondary">{{ patientData.contact || 'N/A' }}</span>
                  </div>
                  <div class="d-flex align-items-center gap-3 small">
                    <span class="text-secondary">📍</span>
                    <span class="text-secondary">{{ patientData.address || 'N/A' }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Settings Tabs -->
        <div class="col-lg-9">
          <div>
            <div class="d-flex gap-2 bg-light p-1 rounded-2 mb-4">
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'personal' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'personal'"
              >
                Personal Info
              </button>
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'security' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'security'"
              >
                Security
              </button>
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'notifications' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'notifications'"
              >
                Notifications
              </button>
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'payment' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'payment'"
              >
                Payment
              </button>
            </div>

            <!-- Personal Info Tab -->
            <div v-if="activeTab === 'personal'" class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Personal Details</h2>
              </div>
              <div class="p-4">
                <div>
                  <div class="row g-3 mb-3">
                    <div class="col-md-6">
                      <label for="name" class="small fw-medium d-block mb-2">Full Name</label>
                      <input
                        id="name"
                        type="text"
                        v-model="patientForm.name"
                        class="form-control"
                      />
                    </div>
                    <div class="col-md-6">
                      <label for="age" class="small fw-medium d-block mb-2">Age</label>
                      <input
                        id="age"
                        type="number"
                        v-model.number="patientForm.age"
                        class="form-control"
                      />
                    </div>
                  </div>

                  <div class="row g-3 mb-3">
                    <div class="col-md-6">
                      <label for="gender" class="small fw-medium d-block mb-2">Gender</label>
                      <select v-model="patientForm.gender" class="form-select">
                        <option value="" disabled>Select gender</option>
                        <option value="Male">Male</option>
                        <option value="Female">Female</option>
                        <option value="Other">Other</option>
                      </select>
                    </div>
                    <div class="col-md-6">
                      <label for="bloodGroup" class="small fw-medium d-block mb-2">Blood Group</label>
                      <select v-model="patientForm.blood_group" class="form-select">
                        <option value="">Select blood group</option>
                        <option value="A+">A+</option>
                        <option value="A-">A-</option>
                        <option value="B+">B+</option>
                        <option value="B-">B-</option>
                        <option value="O+">O+</option>
                        <option value="O-">O-</option>
                        <option value="AB+">AB+</option>
                        <option value="AB-">AB-</option>
                      </select>
                    </div>
                  </div>

                  <div class="row g-3 mb-3">
                    <div class="col-md-6">
                      <label for="contact" class="small fw-medium d-block mb-2">Contact Number</label>
                      <input
                        id="contact"
                        type="tel"
                        v-model="patientForm.contact"
                        placeholder="+91 98765 43210"
                        class="form-control"
                      />
                    </div>
                    <div class="col-md-6">
                      <label for="allergies" class="small fw-medium d-block mb-2">Allergies</label>
                      <input
                        id="allergies"
                        type="text"
                        v-model="patientForm.allergies"
                        placeholder="List any allergies"
                        class="form-control"
                      />
                    </div>
                  </div>

                  <div>
                    <label for="address" class="small fw-medium d-block mb-2">Address</label>
                    <input
                      id="address"
                      type="text"
                      v-model="patientForm.address"
                      placeholder="Enter your address"
                      class="form-control"
                    />
                  </div>

                  <button 
                    class="btn btn-primary mt-3 d-inline-flex align-items-center gap-2" 
                    @click="handleSave"
                    :disabled="isSaving"
                  >
                    <span v-if="isSaving" class="spinner-border spinner-border-sm" role="status"></span>
                    <span v-else>💾</span>
                    <span>{{ isSaving ? 'Saving...' : 'Save Changes' }}</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Security Tab -->
            <div v-if="activeTab === 'security'" class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Security & Privacy</h2>
              </div>
              <div class="p-4">
                <!-- Password -->
                <div class="border rounded-3 p-3 mb-3 bg-light">
                  <div class="d-flex justify-content-between align-items-center">
                    <div>
                      <h4 class="fw-semibold mb-1">Password</h4>
                      <p class="small text-secondary mb-0">Last changed 30 days ago</p>
                    </div>
                    <button class="btn btn-outline-secondary btn-sm">Change Password</button>
                  </div>
                </div>

                <!-- Two Factor -->
                <div class="border rounded-3 p-3 mb-3">
                  <div class="d-flex justify-content-between align-items-center">
                    <div>
                      <h4 class="fw-semibold mb-1">Two-Factor Authentication</h4>
                      <p class="small text-secondary mb-0">Add an extra layer of security</p>
                    </div>
                    <div class="form-check form-switch mb-0">
                      <input class="form-check-input" type="checkbox" v-model="security.twoFactor" id="twoFactorSwitch">
                      <label class="form-check-label small" for="twoFactorSwitch">Enabled</label>
                    </div>
                  </div>
                </div>

                <!-- Login Alerts -->
                <div class="border rounded-3 p-3 mb-3">
                  <div class="d-flex justify-content-between align-items-center">
                    <div>
                      <h4 class="fw-semibold mb-1">Login Alerts</h4>
                      <p class="small text-secondary mb-0">Get notified of new logins</p>
                    </div>
                    <div class="form-check form-switch mb-0">
                      <input class="form-check-input" type="checkbox" v-model="security.loginAlerts" id="loginAlertsSwitch">
                      <label class="form-check-label small" for="loginAlertsSwitch">Enabled</label>
                    </div>
                  </div>
                </div>

                <!-- Connected Devices -->
                <div class="border rounded-3 p-3">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <div>
                      <h4 class="fw-semibold mb-1">Connected Devices</h4>
                      <p class="small text-secondary mb-0">Manage your active sessions</p>
                    </div>
                    <button class="btn btn-outline-danger btn-sm">Logout All</button>
                  </div>
                  <div class="border rounded-2 p-3 bg-light">
                    <p class="small fw-medium mb-1">Current Device - Chrome on Windows</p>
                    <p class="small text-secondary mb-0">Active now</p>
                  </div>
                </div>
              </div>
            </div>

            <!-- Notifications Tab -->
            <div v-if="activeTab === 'notifications'" class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Notification Preferences</h2>
              </div>
              <div class="p-4">
                <div class="d-flex flex-column gap-3">
                  <div 
                    v-for="(value, key) in notifications" 
                    :key="key"
                    class="border rounded-3 p-3 d-flex justify-content-between align-items-center"
                  >
                    <div>
                      <h4 class="fw-semibold mb-1">{{ getNotificationLabel(key) }}</h4>
                      <p class="small text-secondary mb-0">{{ getNotificationDescription(key) }}</p>
                    </div>
                    <div class="form-check form-switch mb-0">
                      <input class="form-check-input" type="checkbox" v-model="notifications[key]" :id="`notif-${key}`">
                    </div>
                  </div>

                  <button class="btn btn-primary mt-2 d-inline-flex align-items-center gap-2" @click="handleSave">
                    <span>💾</span>
                    <span>Save Preferences</span>
                  </button>
                </div>
              </div>
            </div>

            <!-- Payment Tab -->
            <div v-if="activeTab === 'payment'" class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Payment Methods</h2>
              </div>
              <div class="p-4">
                <!-- Saved Card -->
                <div class="border rounded-3 p-3 mb-3 bg-light">
                  <div class="d-flex justify-content-between align-items-start mb-2">
                    <div class="d-flex align-items-center gap-3">
                      <div class="rounded-3 bg-primary text-white d-flex align-items-center justify-content-center" style="width: 3rem; height: 3rem;">
                        💳
                      </div>
                      <div>
                        <h4 class="fw-semibold mb-1">Visa **** 4242</h4>
                        <p class="small text-secondary mb-0">Expires 12/2025</p>
                      </div>
                    </div>
                    <span class="badge bg-primary">Primary</span>
                  </div>
                  <div class="d-flex gap-2">
                    <button class="btn btn-outline-secondary btn-sm">Edit</button>
                    <button class="btn btn-outline-danger btn-sm">Remove</button>
                  </div>
                </div>

                <div class="border rounded-3 p-3 mb-3">
                  <h4 class="fw-semibold mb-1">Mastercard **** 8888</h4>
                  <p class="small text-secondary mb-2">Expires 06/2026</p>
                  <button class="btn btn-outline-secondary btn-sm">Set as Primary</button>
                  <button class="btn btn-outline-danger btn-sm ms-2">Remove</button>
                </div>

                <button class="btn btn-outline-secondary w-100 mb-3">
                  ➕ Add New Payment Method
                </button>

                <div class="border rounded-3 p-3">
                  <div class="d-flex justify-content-between align-items-center">
                    <div>
                      <h4 class="fw-semibold mb-1">Enable Auto-Billing</h4>
                      <p class="small text-secondary mb-0">Automatically pay for appointments and services</p>
                    </div>
                    <div class="form-check form-switch mb-0">
                      <input class="form-check-input" type="checkbox" id="autoBillingSwitch">
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import Sidebar from './sidebar.vue'
import api from '../services/api'
import { toast } from 'vue3-toastify'
import 'vue3-toastify/dist/index.css'

export default {
  name: 'Settings',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      activeTab: 'personal',
      patientData: {},
      patientForm: {
        name: '',
        age: null,
        gender: '',
        contact: '',
        address: '',
        blood_group: '',
        allergies: ''
      },
      userEmail: '',
      isSaving: false,
      isLoading: true,
      notifications: {
        appointments: true,
        labResults: true,
        payments: false,
        prescriptions: true,
        healthReports: true,
      },
      security: {
        twoFactor: true,
        loginAlerts: true,
      }
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'patient'
    }
  },
  async mounted() {
    await this.fetchPatientProfile()
  },
  methods: {
    async fetchPatientProfile() {
      this.isLoading = true
      try {
        // Fetch patient profile
        const profileResponse = await api.get('/patient/profile')
        this.patientData = profileResponse.data
        
        // Populate form with patient data
        this.patientForm = {
          name: profileResponse.data.name || '',
          age: profileResponse.data.age || null,
          gender: profileResponse.data.gender || '',
          contact: profileResponse.data.contact || '',
          address: profileResponse.data.address || '',
          blood_group: profileResponse.data.blood_group || '',
          allergies: profileResponse.data.allergies || ''
        }
        
        // Get user email from API response or fallback to localStorage
        this.userEmail = profileResponse.data.email || (() => {
          const user = JSON.parse(localStorage.getItem('user') || '{}')
          return user.email || 'N/A'
        })()
      } catch (error) {
        console.error('Error fetching patient profile:', error)
        toast.error('Failed to load patient profile')
      } finally {
        this.isLoading = false
      }
    },
    async handleSave() {
      this.isSaving = true
      try {
        await api.put('/patient/profile', this.patientForm)
        toast.success('Profile updated successfully!')
        // Refresh patient data
        await this.fetchPatientProfile()
      } catch (error) {
        console.error('Error updating profile:', error)
        toast.error(error.response?.data?.error || 'Failed to update profile')
      } finally {
        this.isSaving = false
      }
    },
    getInitials(name) {
      if (!name) return 'U'
      const parts = name.trim().split(' ')
      if (parts.length >= 2) {
        return (parts[0][0] + parts[parts.length - 1][0]).toUpperCase()
      }
      return name.charAt(0).toUpperCase()
    },
    handleImageError(event) {
      event.target.style.display = 'none'
    },
    getNotificationLabel(key) {
      const labels = {
        appointments: 'Appointment Reminders',
        labResults: 'Lab Test Results',
        payments: 'Payment Confirmations',
        prescriptions: 'Prescription Updates',
        healthReports: 'Health Reports'
      }
      return labels[key] || key
    },
    getNotificationDescription(key) {
      const descriptions = {
        appointments: 'Get notified about upcoming appointments',
        labResults: 'Receive alerts when results are ready',
        payments: 'Get notified about successful payments',
        prescriptions: 'Alerts about new prescriptions',
        healthReports: 'Receive health tips and reports'
      }
      return descriptions[key] || ''
    },
    closeSidebar() {
      this.sidebarOpen = false
    }
  }
}
</script>

<style scoped>
/* Main content margin for desktop sidebar */
@media (min-width: 768px) {
  main {
    margin-left: 16rem !important;
  }
}
</style>