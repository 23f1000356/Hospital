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
      <div class="d-flex align-items-center justify-content-between mb-4">
        <div>
          <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Appointment History</h1>
          <p class="text-secondary mt-1 mb-0">View your completed appointments with diagnosis and prescriptions</p>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="isLoading" class="text-center py-5">
        <p class="text-secondary mb-0">Loading appointment history...</p>
      </div>

      <!-- Empty State -->
      <div v-else-if="appointmentHistory.length === 0" class="text-center py-5">
        <div class="fs-1 mb-3">📋</div>
        <p class="fs-5 text-secondary mb-2">No appointment history found</p>
        <p class="small text-secondary mb-0">Completed appointments will appear here</p>
      </div>

      <!-- Appointment History List -->
      <div v-else>
        <div
          v-for="appointment in appointmentHistory"
          :key="appointment.id"
          class="border-0 shadow-sm rounded-3 bg-white mb-4"
        >
          <div class="border-bottom p-4">
            <div class="d-flex align-items-start justify-content-between">
              <div class="d-flex align-items-center gap-3">
                <div class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center" style="width: 4rem; height: 4rem;">
                  <span class="fs-3 text-primary fw-semibold">{{ appointment.doctor_name?.charAt(0) || 'D' }}</span>
                </div>
                <div>
                  <h3 class="fs-5 fw-bold text-dark mb-0">{{ appointment.doctor_name || 'Doctor' }}</h3>
                  <p v-if="appointment.doctor_specialization" class="small text-secondary mb-0">
                    {{ appointment.doctor_specialization }}
                  </p>
                  <p class="small text-secondary mt-1 mb-0">
                    {{ formatDate(appointment.date || appointment.appointment_date) }} at {{ formatTime(appointment.time || appointment.appointment_time) }}
                  </p>
                </div>
              </div>
              <span class="px-3 py-1 small rounded-2 bg-success bg-opacity-10 text-success border border-success">
                Completed
              </span>
            </div>
          </div>

          <div class="p-4">
            <!-- Appointment Details -->
            <div class="row g-3 pb-3 border-bottom mb-3">
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Appointment Date</p>
                <p class="fw-medium mb-0">{{ formatDate(appointment.date || appointment.appointment_date) }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Appointment Time</p>
                <p class="fw-medium mb-0">{{ formatTime(appointment.time || appointment.appointment_time) }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Doctor</p>
                <p class="fw-medium mb-0">{{ appointment.doctor_name || 'Not specified' }}</p>
                <p v-if="appointment.doctor_specialization" class="small text-secondary mt-1 mb-0">
                  {{ appointment.doctor_specialization }}
                </p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Appointment ID</p>
                <p class="fw-medium mb-0">#{{ appointment.appointment_id || appointment.id }}</p>
              </div>
            </div>

            <!-- Diagnosis -->
            <div v-if="appointment.diagnosis" class="pb-3 border-bottom mb-3">
              <h4 class="small fw-semibold text-dark mb-2">Diagnosis</h4>
              <p class="small text-secondary mb-0" style="white-space: pre-wrap;">{{ appointment.diagnosis }}</p>
            </div>

            <!-- Prescription -->
            <div v-if="appointment.prescription" class="pb-3 border-bottom mb-3">
              <h4 class="small fw-semibold text-dark mb-3">Prescription</h4>
              <div>
                <div
                  v-for="(medicine, index) in parsePrescription(appointment.prescription)"
                  :key="index"
                  class="p-3 rounded-2 bg-light border mb-2"
                >
                  <p class="small fw-medium text-dark mb-0">{{ medicine.name }}</p>
                  <p v-if="medicine.quantity" class="small text-secondary mt-1 mb-0">
                    Quantity: {{ medicine.quantity }}
                  </p>
                  <p v-if="medicine.instructions" class="small text-secondary mt-1 mb-0">
                    Instructions: {{ medicine.instructions }}
                  </p>
                </div>
              </div>
            </div>

            <!-- Treatment Notes -->
            <div v-if="appointment.notes" class="pb-3 border-bottom mb-3">
              <h4 class="small fw-semibold text-dark mb-2">Treatment Notes</h4>
              <p class="small text-secondary mb-0" style="white-space: pre-wrap;">{{ appointment.notes }}</p>
            </div>

            <!-- Next Visit Date -->
            <div v-if="appointment.next_visit_date" class="pt-3">
              <h4 class="small fw-semibold text-dark mb-2">Next Visit</h4>
              <p class="small text-secondary mb-0">{{ formatDate(appointment.next_visit_date) }}</p>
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
  name: 'PatientHistory',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      isLoading: false,
      appointmentHistory: []
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'patient'
    }
  },
  methods: {
    async fetchAppointmentHistory() {
      this.isLoading = true
      try {
        const response = await api.get('/patient/treatment-history')
        if (response.data && Array.isArray(response.data)) {
          this.appointmentHistory = response.data.map(apt => ({
            id: apt.id || apt.appointment_id,
            appointment_id: apt.appointment_id || apt.id,
            doctor_name: apt.doctor_name || 'Doctor',
            doctor_specialization: apt.doctor_specialization,
            date: apt.date || apt.appointment_date,
            appointment_date: apt.appointment_date || apt.date,
            time: apt.time || apt.appointment_time,
            appointment_time: apt.appointment_time || apt.time,
            diagnosis: apt.diagnosis,
            prescription: apt.prescription,
            notes: apt.notes,
            next_visit_date: apt.next_visit_date
          }))
        } else {
          this.appointmentHistory = []
        }
      } catch (error) {
        console.error('Failed to load appointment history:', error)
        this.appointmentHistory = []
      } finally {
        this.isLoading = false
      }
    },
    parsePrescription(prescriptionText) {
      if (!prescriptionText) return []
      
      const medicines = []
      const lines = prescriptionText.split('\n')
      
      lines.forEach(line => {
        if (line.trim()) {
          // Parse format: "Medicine Name - Quantity (Instructions)"
          const parts = line.split(' - ')
          if (parts.length >= 2) {
            const medName = parts[0].trim()
            const rest = parts[1].trim()
            
            // Extract quantity and instructions
            if (rest.includes('(') && rest.includes(')')) {
              const quantity = rest.split('(')[0].trim()
              const instructions = rest.split('(')[1].replace(')', '').trim()
              medicines.push({
                name: medName,
                quantity: quantity,
                instructions: instructions
              })
            } else {
              medicines.push({
                name: medName,
                quantity: rest,
                instructions: ''
              })
            }
          } else {
            // If format doesn't match, just show the line as medicine name
            medicines.push({
              name: line.trim(),
              quantity: '',
              instructions: ''
            })
          }
        }
      })
      
      return medicines
    },
    formatDate(dateString) {
      if (!dateString) return 'N/A'
      try {
        const date = new Date(dateString)
        return date.toLocaleDateString('en-US', { 
          year: 'numeric', 
          month: 'long', 
          day: 'numeric',
          weekday: 'long'
        })
      } catch (error) {
        return dateString
      }
    },
    formatTime(timeString) {
      if (!timeString) return 'N/A'
      try {
        // Handle time string in format "HH:MM:SS" or "HH:MM"
        if (typeof timeString === 'string') {
          const parts = timeString.split(':')
          if (parts.length >= 2) {
            const hours = parseInt(parts[0], 10)
            const minutes = parts[1]
            const ampm = hours >= 12 ? 'PM' : 'AM'
            const displayHours = hours % 12 || 12
            return `${displayHours}:${minutes} ${ampm}`
          }
        }
        // If it's a date string, try to parse it
        const date = new Date(timeString)
        if (!isNaN(date.getTime())) {
          return date.toLocaleTimeString('en-US', { 
            hour: '2-digit', 
            minute: '2-digit',
            hour12: true
          })
        }
        return timeString
      } catch (error) {
        return timeString
      }
    },
    closeSidebar() {
      this.sidebarOpen = false
    }
  },
  async mounted() {
    await this.fetchAppointmentHistory()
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

