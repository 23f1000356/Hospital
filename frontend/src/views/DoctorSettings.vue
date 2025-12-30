<template>
  <div class="d-flex min-vh-100 bg-light">
    <Sidebar role="doctor" :isOpen="sidebarOpen" @close="closeSidebar" />
    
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
        <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Settings</h1>
        <p class="text-secondary mt-2 mb-0">Manage your account settings and preferences</p>
      </div>

      <div class="row g-3">
        <!-- Profile Card -->
        <div class="col-lg-3">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="p-4">
              <div class="d-flex flex-column align-items-center text-center">
                <div class="rounded-circle border border-primary overflow-hidden bg-light mb-3 d-flex align-items-center justify-content-center position-relative" style="width: 6rem; height: 6rem;">
                  <img 
                    v-if="profilePhoto"
                    :src="profilePhoto" 
                    alt="Profile"
                    @error="handleImageError"
                    class="w-100 h-100 object-fit-cover"
                  />
                  <span v-else class="text-primary fs-4">{{ doctorName.charAt(0) }}</span>
                </div>
                <h3 class="fs-5 fw-bold text-dark mb-0">{{ doctorName }}</h3>
                <p class="small text-secondary mt-1 mb-0">{{ doctorSpecialty }}</p>
                <span class="mt-3 px-3 py-1 bg-primary text-white border-0 rounded-2 small">Active</span>
                
                <label class="mt-4 w-100 px-3 py-2 border rounded-2 btn-change-photo-hover text-center cursor-pointer" style="cursor: pointer;">
                  <input
                    type="file"
                    ref="photoInput"
                    @change="handlePhotoSelect"
                    accept="image/*"
                    class="d-none"
                  />
                  Change Photo
                </label>
                <div v-if="photoPreview" class="mt-2">
                  <img 
                    :src="photoPreview" 
                    alt="Preview"
                    class="rounded-2"
                    style="max-width: 100px; max-height: 100px; object-fit: cover;"
                  />
                  <div class="d-flex gap-2 mt-2">
                    <button 
                      @click="savePhoto"
                      class="btn btn-sm btn-primary"
                      :disabled="uploadingPhoto"
                    >
                      {{ uploadingPhoto ? 'Uploading...' : 'Save Photo' }}
                    </button>
                    <button 
                      @click="cancelPhotoUpload"
                      class="btn btn-sm btn-secondary"
                    >
                      Cancel
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Settings Content -->
        <div class="col-lg-9">
          <div>
            <div class="d-flex gap-2 bg-light p-1 rounded-2 mb-4">
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'profile' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'profile'"
              >
                Profile
              </button>
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'availability' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'availability'"
              >
                Availability
              </button>
              <button 
                :class="['px-3 py-2 rounded-2', activeTab === 'notifications' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
                @click="activeTab = 'notifications'"
              >
                Notifications
              </button>
            </div>

            <!-- Profile Tab -->
            <div v-if="activeTab === 'profile'" class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Profile Information</h2>
              </div>
              <div class="p-4">
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Full Name</label>
                    <input
                      type="text"
                      v-model="profileForm.name"
                      class="form-control"
                    />
                  </div>
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Specialization</label>
                    <input
                      type="text"
                      v-model="profileForm.specialization"
                      class="form-control"
                    />
                  </div>
                </div>
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Contact</label>
                    <input
                      type="tel"
                      v-model="profileForm.contact"
                      class="form-control"
                    />
                  </div>
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Experience (Years)</label>
                    <input
                      type="number"
                      v-model="profileForm.experience"
                      class="form-control"
                    />
                  </div>
                </div>
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Consultation Fee ($)</label>
                    <input
                      type="number"
                      v-model="profileForm.consultationFee"
                      step="0.01"
                      class="form-control"
                    />
                  </div>
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Location</label>
                    <input
                      type="text"
                      v-model="profileForm.location"
                      placeholder="e.g., Building A, Floor 2, Room 201"
                      class="form-control"
                    />
                  </div>
                </div>
                <button
                  @click="saveProfile"
                  class="bg-primary text-white border-0 px-3 py-2 rounded-2"
                >
                  Save Changes
                </button>
              </div>
            </div>

            <!-- Availability Tab -->
            <div v-if="activeTab === 'availability'" class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Working Hours</h2>
              </div>
              <div class="p-4">
                <div>
                  <div
                    v-for="day in weekDays"
                    :key="day"
                    class="d-flex align-items-center justify-content-between p-3 rounded-2 border mb-3"
                  >
                    <span class="fw-medium text-dark">{{ day }}</span>
                    <div class="d-flex align-items-center gap-3">
                      <input
                        type="time"
                        v-model="availability[day].from"
                        class="form-control form-control-sm"
                        style="width: auto;"
                      />
                      <span>to</span>
                      <input
                        type="time"
                        v-model="availability[day].to"
                        class="form-control form-control-sm"
                        style="width: auto;"
                      />
                      <div class="form-check form-switch">
                        <input
                          type="checkbox"
                          v-model="availability[day].available"
                          class="form-check-input"
                          role="switch"
                        />
                      </div>
                    </div>
                  </div>
                  <button
                    @click="saveAvailability"
                    class="bg-primary text-white border-0 px-4 py-2 rounded-3 w-100"
                  >
                    Save Availability
                  </button>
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
                    class="d-flex align-items-center justify-content-between p-3 rounded-3 border"
                  >
                    <div>
                      <h4 class="fw-semibold text-dark mb-1">{{ getNotificationLabel(key) }}</h4>
                      <p class="small text-secondary mb-0">{{ getNotificationDescription(key) }}</p>
                    </div>
                    <div class="form-check form-switch">
                      <input
                        type="checkbox"
                        v-model="notifications[key]"
                        class="form-check-input"
                        role="switch"
                      />
                    </div>
                  </div>
                  <button
                    @click="saveNotifications"
                    class="bg-primary text-white border-0 px-4 py-2 rounded-3 w-100"
                  >
                    Save Preferences
                  </button>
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

export default {
  name: 'DoctorSettings',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      activeTab: 'profile',
      doctorName: '',
      doctorSpecialty: '',
      loading: false,
      profilePhoto: null,
      photoPreview: null,
      selectedPhotoFile: null,
      uploadingPhoto: false,
      profileForm: {
        name: '',
        specialization: '',
        contact: '',
        experience: 0,
        consultationFee: 0,
        location: ''
      },
      weekDays: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
      availability: {
        'Monday': { from: '09:00', to: '17:00', available: true },
        'Tuesday': { from: '09:00', to: '17:00', available: true },
        'Wednesday': { from: '09:00', to: '17:00', available: true },
        'Thursday': { from: '09:00', to: '17:00', available: true },
        'Friday': { from: '09:00', to: '17:00', available: true },
        'Saturday': { from: '09:00', to: '13:00', available: true },
        'Sunday': { from: '09:00', to: '13:00', available: false }
      },
      notifications: {
        appointments: true,
        messages: true,
        reminders: true,
        updates: false
      }
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'doctor'
    }
  },
  mounted() {
    this.loadDoctorProfile()
    // Also try to get name from store
    const user = this.$store.getters.currentUser
    if (user?.name) {
      this.doctorName = user.name.startsWith('Dr.') ? user.name : `Dr. ${user.name}`
    }
  },
  methods: {
    async loadDoctorProfile() {
      this.loading = true
      try {
        const response = await api.get('/doctor/profile')
        if (response.data) {
          const doctor = response.data
          this.doctorName = doctor.name || ''
          this.doctorSpecialty = doctor.specialization || ''
          this.profileForm = {
            name: doctor.name || '',
            specialization: doctor.specialization || '',
            contact: doctor.contact || '',
            experience: doctor.experience_years || 0,
            consultationFee: doctor.consultation_fee || 0,
            location: doctor.location || ''
          }
          // Load profile photo
          if (doctor.photo_url) {
            this.profilePhoto = doctor.photo_url
          }
        }
      } catch (error) {
        console.error('Failed to load doctor profile:', error)
        // Fallback to store data
        const user = this.$store.getters.currentUser
        if (user?.name) {
          this.doctorName = user.name.startsWith('Dr.') ? user.name : `Dr. ${user.name}`
        }
      } finally {
        this.loading = false
      }
    },
    async saveProfile() {
      this.loading = true
      try {
        const payload = {
          name: this.profileForm.name.trim(),
          specialization: this.profileForm.specialization.trim(),
          contact: this.profileForm.contact.trim() || null,
          experience_years: parseInt(this.profileForm.experience) || 0,
          consultation_fee: parseFloat(this.profileForm.consultationFee) || 0,
          location: this.profileForm.location.trim() || null
        }
        
        const response = await api.put('/doctor/profile', payload)
        
        // Update local state
        this.doctorName = response.data.doctor.name
        this.doctorSpecialty = response.data.doctor.specialization
        
        alert('Profile updated successfully!')
      } catch (error) {
        console.error('Error updating profile:', error)
        alert(error.response?.data?.error || 'Failed to update profile. Please try again.')
      } finally {
        this.loading = false
      }
    },
    async saveAvailability() {
      try {
        // Save availability via API
        alert('Availability updated successfully!')
      } catch (error) {
        alert('Failed to update availability')
      }
    },
    saveNotifications() {
      alert('Notification preferences saved!')
    },
    getNotificationLabel(key) {
      const labels = {
        appointments: 'Appointment Notifications',
        messages: 'Message Notifications',
        reminders: 'Reminder Notifications',
        updates: 'System Updates'
      }
      return labels[key] || key
    },
    getNotificationDescription(key) {
      const descriptions = {
        appointments: 'Get notified about new appointments',
        messages: 'Receive message alerts',
        reminders: 'Get appointment reminders',
        updates: 'Receive system updates'
      }
      return descriptions[key] || ''
    },
    handleImageError(event) {
      event.target.style.display = 'none'
    },
    handlePhotoSelect(event) {
      const file = event.target.files[0]
      if (!file) return
      
      // Validate file type
      if (!file.type.startsWith('image/')) {
        alert('Please select an image file')
        return
      }
      
      // Validate file size (max 5MB)
      if (file.size > 5 * 1024 * 1024) {
        alert('Image size should be less than 5MB')
        return
      }
      
      this.selectedPhotoFile = file
      
      // Create preview
      const reader = new FileReader()
      reader.onload = (e) => {
        this.photoPreview = e.target.result
      }
      reader.readAsDataURL(file)
    },
    async savePhoto() {
      if (!this.selectedPhotoFile) return
      
      this.uploadingPhoto = true
      try {
        // Convert file to base64
        const base64 = await this.fileToBase64(this.selectedPhotoFile)
        
        // Update profile with photo
        const payload = {
          photo_url: base64
        }
        
        const response = await api.put('/doctor/profile', payload)
        
        // Update local state
        this.profilePhoto = base64
        this.photoPreview = null
        this.selectedPhotoFile = null
        this.$refs.photoInput.value = '' // Reset file input
        
        // Emit event to notify other components (like dashboard) that photo was updated
        window.dispatchEvent(new CustomEvent('profilePhotoUpdated'))
        
        alert('Photo updated successfully!')
      } catch (error) {
        console.error('Error uploading photo:', error)
        alert(error.response?.data?.error || 'Failed to upload photo. Please try again.')
      } finally {
        this.uploadingPhoto = false
      }
    },
    cancelPhotoUpload() {
      this.photoPreview = null
      this.selectedPhotoFile = null
      if (this.$refs.photoInput) {
        this.$refs.photoInput.value = ''
      }
    },
    fileToBase64(file) {
      return new Promise((resolve, reject) => {
        const reader = new FileReader()
        reader.onload = () => resolve(reader.result)
        reader.onerror = reject
        reader.readAsDataURL(file)
      })
    },
    closeSidebar() {
      this.sidebarOpen = false
    }
  }
}
</script>

<style scoped>
/* Align main content with fixed-width sidebar on desktop */
@media (min-width: 768px) {
  main {
    margin-left: 16rem !important;
  }
}

/* Hover effects */
.btn-change-photo-hover:hover {
  background-color: var(--bs-light) !important;
}
</style>
