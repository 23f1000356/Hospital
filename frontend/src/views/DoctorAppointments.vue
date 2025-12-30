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
   
    <!--Mobile Overlay -->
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
          <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Appointments</h1>
          <p class="text-secondary mt-1 mb-0">View and manage all your appointments</p>
        </div>
        <div class="d-flex align-items-center gap-3">
          <input
            type="date"
            v-model="selectedDateInput"
            @change="onDateChange"
            :min="minDate"
            class="form-control"
            style="width: auto;"
          />
          <select 
            v-model="selectedDate"
            @change="onDateTypeChange"
            class="form-select"
            style="width: auto;"
          >
            <option value="today">Today</option>
            <option value="tomorrow">Tomorrow</option>
            <option value="week">This Week</option>
            <option value="month">This Month</option>
            <option value="custom">Custom Date</option>
          </select>
        </div>
      </div>

      <!-- Time Slots View -->
      <div class="row g-3">
        <!-- Time Slots -->
        <div class="col-lg-9">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">Appointment Schedule - {{ formatDate(selectedDate) }}</h2>
            </div>
            <div class="p-4">
              <!-- Time Slots Grid -->
              <div>
                <div
                  v-for="timeSlot in timeSlots"
                  :key="timeSlot.time"
                  class="border rounded-2 p-3 mb-3"
                  :class="timeSlot.appointment ? 'bg-success bg-opacity-10 border-success shadow-sm' : 'bg-light'"
                >
                  <div class="d-flex align-items-center justify-content-between">
                    <div class="d-flex align-items-center gap-3 flex-fill">
                      <div class="fs-5 fw-bold text-dark" style="width: 6rem;">{{ timeSlot.timeRange }}</div>
                      <div v-if="timeSlot.appointment" class="flex-fill">
                        <div class="d-flex align-items-center gap-3">
                      <div
                        class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center"
                        style="width: 3rem; height: 3rem;"
                      >
                            <img 
                              :src="`https://i.pravatar.cc/150?img=${timeSlot.appointment.id}`" 
                              :alt="timeSlot.appointment.patient"
                              @error="handleImageError"
                              class="w-100 h-100 object-fit-cover"
                            />
                            <span class="text-primary fw-semibold">{{ timeSlot.appointment.patient.charAt(0) }}</span>
                          </div>
                          <div class="flex-fill">
                            <h4 class="fw-semibold text-dark mb-0">{{ timeSlot.appointment.patient }}</h4>
                            <p class="small text-secondary mb-0">{{ timeSlot.appointment.reason || 'Regular checkup' }}</p>
                            <div class="d-flex align-items-center gap-2 mt-1">
                              <span class="small text-secondary">📞 {{ timeSlot.appointment.contact }}</span>
                              <span class="px-2 py-1 small rounded-2 border">{{ timeSlot.appointment.type }}</span>
                            </div>
                          </div>
                        </div>
                      </div>
                      <div v-else class="flex-fill text-secondary small">
                        No appointment scheduled
                      </div>
                    </div>
                    <div v-if="timeSlot.appointment" class="d-flex gap-2">
                      <button
                        v-if="timeSlot.appointment.status === 'booked'"
                        @click.stop="completeAppointment(timeSlot.appointment)"
                        class="bg-primary text-white border-0 px-4 py-2 rounded-2 small"
                      >
                        Complete
                      </button>
                      <button
                        @click.stop="viewAppointmentDetails(timeSlot.appointment)"
                        class="btn btn-outline-secondary btn-sm px-4"
                      >
                        View
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Quick Stats -->
        <div class="col-lg-3">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100">
            <div class="border-bottom p-4">
              <h2 class="fs-6 fw-bold mb-0">Today's Summary</h2>
            </div>
            <div class="p-4 d-flex flex-column gap-3">
              <div class="text-center p-3 rounded-3 bg-info bg-opacity-10">
                <p class="h3 fw-bold text-info mb-1">{{ todayStats.total }}</p>
                <p class="small text-secondary mb-0">Total Appointments</p>
              </div>
              <div class="text-center p-3 rounded-3 bg-success bg-opacity-10">
                <p class="h3 fw-bold text-success mb-1">{{ todayStats.completed }}</p>
                <p class="small text-secondary mb-0">Completed</p>
              </div>
              <div class="text-center p-3 rounded-3 bg-warning bg-opacity-10">
                <p class="h3 fw-bold text-warning mb-1">{{ todayStats.pending }}</p>
                <p class="small text-secondary mb-0">Pending</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- View Appointment Modal -->
    <div
      v-if="showViewModal"
      class="position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3"
      style="z-index: 1050;"
      @click.self="closeViewModal"
    >
      <div
        class="bg-white rounded-3 shadow-lg w-100"
        style="max-width: 42rem; max-height: 90vh; overflow-y: auto;"
        @click.stop
      >
        <div class="d-flex align-items-center justify-content-between mb-3 border-bottom pb-2">
          <h2 class="h5 fw-bold mb-0">Appointment Details</h2>
          <button
            @click="closeViewModal"
            class="text-secondary close-btn-hover fs-3"
          >
            ✕
          </button>
        </div>
        
        <div v-if="currentAppointment" class="d-flex flex-column gap-4">
          <!-- Patient Information -->
          <div class="border-bottom pb-4">
            <div class="d-flex align-items-center gap-4 mb-4">
              <div class="rounded-circle border border-primary border-opacity-20 overflow-hidden bg-light d-flex align-items-center justify-content-center" style="width: 4rem; height: 4rem;">
                <span class="fs-3 text-primary fw-semibold">{{ currentAppointment.patient?.charAt(0) || 'P' }}</span>
              </div>
              <div>
                <h3 class="fs-4 fw-bold">{{ currentAppointment.patient }}</h3>
                <p v-if="currentAppointment.patient_id" class="small text-secondary">Patient ID: {{ currentAppointment.patient_id }}</p>
              </div>
            </div>
          </div>
          
          <!-- Appointment Details -->
          <div class="border-bottom pb-4">
            <h4 class="fs-5 fw-semibold mb-4">Appointment Information</h4>
            <div class="row g-4">
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Appointment Date</p>
                <p class="fw-medium">{{ formatDate(currentAppointment.appointment_date) }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Time Slot</p>
                <p class="fw-medium">{{ formatTime(currentAppointment.appointment_time) }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Contact Number</p>
                <p class="fw-medium">{{ currentAppointment.contact || 'Not available' }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Appointment Type</p>
                <p class="fw-medium">{{ currentAppointment.type || 'Consultation' }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Status</p>
                <span :class="[
                  'd-inline-block px-3 py-1 rounded-2 small fw-medium',
                  currentAppointment.status === 'completed' ? 'bg-success bg-opacity-10 text-success border border-success' :
                  currentAppointment.status === 'booked' ? 'bg-primary bg-opacity-10 text-primary border border-primary' :
                  currentAppointment.status === 'cancelled' ? 'bg-danger bg-opacity-10 text-danger border border-danger' :
                  'bg-secondary bg-opacity-10 text-secondary border border-secondary'
                ]">
                  {{ currentAppointment.status?.toUpperCase() || 'PENDING' }}
                </span>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Appointment ID</p>
                <p class="fw-medium">#{{ currentAppointment.id }}</p>
              </div>
              <div class="col-12">
                <p class="small text-secondary mb-1">Reason / Symptoms</p>
                <p class="fw-medium">{{ currentAppointment.reason || 'General Consultation' }}</p>
              </div>
            </div>
          </div>
          
          <!-- Action Buttons -->
          <div class="d-flex gap-3">
            <button
              v-if="currentAppointment.status === 'booked'"
              @click="closeViewModal(); completeAppointment(currentAppointment)"
              class="flex-fill bg-primary text-white border-0 py-2 rounded-3 btn-primary-hover"
            >
              Complete Appointment
            </button>
            <button
              @click="closeViewModal"
              class="flex-fill border border-secondary py-2 rounded-3 btn-secondary-hover"
            >
              Close
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Complete Appointment Modal -->
    <div v-if="showCompleteModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center" style="z-index: 1050;" @click.self="showCompleteModal = false">
      <div class="bg-white rounded-3 shadow-lg w-100 mx-4 p-4" style="max-width: 48rem; max-height: 90vh; overflow-y: auto;" @click.stop>
        <div class="d-flex align-items-center justify-content-between mb-4">
          <h2 class="fs-3 fw-bold">Complete Appointment - {{ currentAppointment?.patient }}</h2>
          <button
            @click="showCompleteModal = false"
            class="text-secondary close-btn-hover fs-3"
          >
            ✕
          </button>
        </div>
        <form @submit.prevent="saveCompletion" class="d-flex flex-column gap-4">
          <div>
            <label class="small fw-medium d-block mb-2">Diagnosis *</label>
            <textarea
              v-model="completionForm.diagnosis"
              placeholder="Enter diagnosis..."
              class="form-control"
              style="min-height: 100px;"
              required
            ></textarea>
          </div>
          
          <!-- Medicine Selection -->
          <div class="border rounded-3 p-4">
            <h3 class="fs-5 fw-semibold mb-4">Prescription Medicines</h3>
            
            <!-- Add Medicine Form -->
            <div class="row g-3 mb-4">
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-1">Select Medicine</label>
                <select
                  v-model="selectedMedicine"
                  class="form-select"
                >
                  <option value="">-- Select Medicine --</option>
                  <option v-for="med in medicines" :key="med.id" :value="med.id">
                    {{ med.name }} ({{ med.category }}) - Stock: {{ med.stock }}
                  </option>
                </select>
              </div>
              <div class="col-md-3">
                <label class="small fw-medium d-block mb-1">Quantity</label>
                <input
                  type="text"
                  v-model="medicineQuantity"
                  placeholder="e.g., 30 tablets"
                  class="form-control"
                />
              </div>
              <div class="col-md-3 d-flex align-items-end">
                <button
                  type="button"
                  @click="addMedicineToPrescription"
                  class="w-100 bg-primary text-white border-0 px-4 py-2 rounded-3 small"
                >
                  Add
                </button>
              </div>
            </div>
            
            <div class="mb-3">
              <label class="small fw-medium d-block mb-1">Instructions (Optional)</label>
              <input
                type="text"
                v-model="medicineInstructions"
                placeholder="e.g., Take 1 tablet twice daily after meals"
                class="form-control"
              />
            </div>
            
            <!-- Added Medicines List -->
            <div v-if="completionForm.medicines.length > 0" class="d-flex flex-column gap-2">
              <div
                v-for="(med, index) in completionForm.medicines"
                :key="index"
                class="d-flex align-items-center justify-content-between p-3 bg-light rounded-3"
              >
                <div class="flex-fill">
                  <p class="fw-medium mb-0">{{ med.name }}</p>
                  <p class="small text-secondary mb-0">{{ med.quantity }} - {{ med.instructions }}</p>
                </div>
                <button
                  type="button"
                  @click="removeMedicine(index)"
                  class="text-danger remove-btn-hover px-3 py-1 border-0 bg-transparent"
                >
                  ✕
                </button>
              </div>
            </div>
            <div v-else class="small text-secondary text-center py-4">
              No medicines added yet
            </div>
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Treatment Notes</label>
            <textarea
              v-model="completionForm.notes"
              placeholder="Enter treatment notes..."
              class="form-control"
              style="min-height: 100px;"
            ></textarea>
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Next Visit Date (Optional)</label>
            <input
              type="date"
              v-model="completionForm.nextVisitDate"
              :min="minDate"
              class="form-control"
            />
          </div>
          
          <div class="d-flex gap-2">
            <button
              type="submit"
              class="flex-fill bg-primary text-white border-0 py-2 rounded-3"
            >
              Complete Appointment
            </button>
            <button
              type="button"
              @click="showCompleteModal = false"
              class="flex-fill border border-secondary py-2 rounded-3 btn-secondary-hover"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import Sidebar from './sidebar.vue'
import api from '../services/api'

export default {
  name: 'DoctorAppointments',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      selectedDate: 'today',
      selectedDateInput: '',
      showCompleteModal: false,
      showViewModal: false,
      currentAppointment: null,
      completionForm: {
        diagnosis: '',
        notes: '',
        nextVisitDate: '',
        medicines: []
      },
      medicines: [],
      selectedMedicine: null,
      medicineQuantity: '',
      medicineInstructions: '',
      appointments: [],
      timeSlots: [],
      todayStats: {
        total: 0,
        completed: 0,
        pending: 0
      }
    }
  },
  computed: {
    minDate() {
      return new Date().toISOString().split('T')[0]
    },
    currentDate() {
      if (this.selectedDate === 'custom' && this.selectedDateInput) {
        return new Date(this.selectedDateInput)
      }
      const today = new Date()
      switch(this.selectedDate) {
        case 'today':
          return today
        case 'tomorrow':
          const tomorrow = new Date(today)
          tomorrow.setDate(tomorrow.getDate() + 1)
          return tomorrow
        case 'week':
          return today
        case 'month':
          return today
        default:
          return today
      }
    }
  },
  mounted() {
    this.initializeDate()
    this.loadAppointments()
    this.loadMedicines()
  },
  methods: {
    initializeDate() {
      const today = new Date()
      this.selectedDateInput = today.toISOString().split('T')[0]
    },
    onDateChange() {
      if (this.selectedDateInput) {
        this.selectedDate = 'custom'
        this.loadAppointments()
      }
    },
    onDateTypeChange() {
      if (this.selectedDate !== 'custom') {
        this.updateDateInput()
        this.loadAppointments()
      }
    },
    updateDateInput() {
      const date = this.currentDate
      this.selectedDateInput = date.toISOString().split('T')[0]
    },
    async loadAppointments() {
      try {
        const response = await api.get('/doctor/appointments')
        if (response.data && Array.isArray(response.data)) {
          this.appointments = response.data
          this.filterAppointmentsByDate()
        }
      } catch (error) {
        console.error('Failed to load appointments:', error)
      }
    },
    filterAppointmentsByDate() {
      const targetDate = this.currentDate
      targetDate.setHours(0, 0, 0, 0)
      
      // Filter appointments for the selected date
      const dateStr = targetDate.toISOString().split('T')[0]
      const filtered = this.appointments.filter(apt => {
        if (!apt.appointment_date) return false
        const aptDate = new Date(apt.appointment_date)
        aptDate.setHours(0, 0, 0, 0)
        return aptDate.getTime() === targetDate.getTime()
      })
      
      // Generate time slots as ranges (9-10, 10-11, etc. up to 8-9pm)
      const slots = []
      for (let hour = 9; hour < 21; hour++) {
        const nextHour = hour + 1
        const timeRange = `${hour.toString().padStart(2, '0')}:00 - ${nextHour.toString().padStart(2, '0')}:00`
        const startTime = `${hour.toString().padStart(2, '0')}:00`
        const endTime = `${nextHour.toString().padStart(2, '0')}:00`
        
        // Find appointment that falls within this time range
        const appointment = filtered.find(apt => {
          if (!apt.appointment_time) return false
          const aptTime = new Date(`2000-01-01T${apt.appointment_time}`)
          const aptHour = aptTime.getHours()
          const aptMinutes = aptTime.getMinutes()
          const aptTimeInMinutes = aptHour * 60 + aptMinutes
          
          // Check if appointment time falls within the range [hour:00, hour+1:00)
          const rangeStart = hour * 60
          const rangeEnd = nextHour * 60
          return aptTimeInMinutes >= rangeStart && aptTimeInMinutes < rangeEnd
        })
        
        slots.push({
          timeRange: timeRange,
          startTime: startTime,
          endTime: endTime,
          appointment: appointment ? {
            id: appointment.id,
            patient: appointment.patient_name,
            patient_id: appointment.patient_id,
            reason: appointment.reason || 'Consultation',
            type: this.getAppointmentType(appointment.reason),
            contact: appointment.patient_contact || appointment.contact || '+91 XXXXX XXXXX',
            status: appointment.status,
            appointment_date: appointment.appointment_date,
            appointment_time: appointment.appointment_time
          } : null
        })
      }
      
      this.timeSlots = slots
      this.updateStats(filtered)
    },
    getAppointmentType(reason) {
      if (!reason) return 'Consultation'
      const lower = reason.toLowerCase()
      if (lower.includes('checkup') || lower.includes('regular')) return 'Checkup'
      if (lower.includes('follow') || lower.includes('follow-up')) return 'Follow-up'
      if (lower.includes('emergency')) return 'Emergency'
      return 'Consultation'
    },
    async getPatientContact(patientId) {
      // You might want to fetch patient details from an API
      // For now, return a placeholder
      return '+91 XXXXX XXXXX'
    },
    updateStats(filtered) {
      this.todayStats.total = filtered.length
      this.todayStats.completed = filtered.filter(a => a.status === 'completed').length
      this.todayStats.pending = filtered.filter(a => a.status === 'booked').length
    },
    formatDate(dateTypeOrString) {
      // If it's a date type string like 'today', 'tomorrow', etc.
      if (dateTypeOrString === 'today' || dateTypeOrString === 'tomorrow' || dateTypeOrString === 'week' || dateTypeOrString === 'month' || dateTypeOrString === 'custom') {
        const date = this.currentDate
        return date.toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })
      }
      // If it's a date string (ISO format)
      if (dateTypeOrString) {
        try {
          const date = new Date(dateTypeOrString)
          return date.toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })
        } catch (error) {
          return dateTypeOrString
        }
      }
      return ''
    },
    formatTime(timeString) {
      if (!timeString) return ''
      try {
        // Handle both "HH:MM:SS" and "HH:MM" formats
        const time = timeString.split(':')
        if (time.length >= 2) {
          const hours = parseInt(time[0], 10)
          const minutes = time[1]
          if (isNaN(hours)) return timeString
          const period = hours >= 12 ? 'PM' : 'AM'
          const displayHours = hours > 12 ? hours - 12 : (hours === 0 ? 12 : hours)
          return `${displayHours}:${minutes} ${period}`
        }
        return timeString
      } catch (error) {
        return timeString
      }
    },
    async loadMedicines() {
      try {
        const response = await api.get('/medicine/')
        if (response.data && Array.isArray(response.data)) {
          // Filter only available medicines (stock > 0)
          this.medicines = response.data
            .filter(med => med.stock > 0 && med.status !== 'out')
            .map(med => ({
              id: med.id,
              name: med.name,
              category: med.category,
              stock: med.stock,
              price: med.price
            }))
        }
      } catch (error) {
        console.error('Failed to load medicines:', error)
      }
    },
    completeAppointment(appointment) {
      console.log('Complete appointment called with:', appointment)
      if (!appointment) {
        console.error('No appointment provided to completeAppointment')
        return
      }
      this.currentAppointment = appointment
      this.completionForm = {
        diagnosis: '',
        notes: '',
        nextVisitDate: '',
        medicines: []
      }
      this.selectedMedicine = null
      this.medicineQuantity = ''
      this.medicineInstructions = ''
      this.showCompleteModal = true
      console.log('Complete modal should be visible:', this.showCompleteModal)
    },
    viewAppointmentDetails(appointment) {
      console.log('View appointment called with:', appointment)
      if (!appointment) {
        console.error('No appointment provided to viewAppointmentDetails')
        return
      }
      this.currentAppointment = appointment
      this.showViewModal = true
      console.log('View modal should be visible:', this.showViewModal)
    },
    addMedicineToPrescription() {
      if (!this.selectedMedicine || !this.medicineQuantity) {
        alert('Please select a medicine and enter quantity')
        return
      }
      
      const medicine = this.medicines.find(m => m.id === parseInt(this.selectedMedicine))
      if (!medicine) return
      
      this.completionForm.medicines.push({
        medicine_id: medicine.id,
        name: medicine.name,
        quantity: this.medicineQuantity,
        instructions: this.medicineInstructions || 'As directed'
      })
      
      // Reset form
      this.selectedMedicine = null
      this.medicineQuantity = ''
      this.medicineInstructions = ''
    },
    removeMedicine(index) {
      this.completionForm.medicines.splice(index, 1)
    },
    async saveCompletion() {
      if (!this.completionForm.diagnosis) {
        alert('Please enter a diagnosis')
        return
      }
      
      try {
        if (this.currentAppointment) {
          // Format medicines for prescription
          const prescriptionText = this.completionForm.medicines.length > 0
            ? this.completionForm.medicines.map(med => 
                `${med.name} - ${med.quantity}${med.instructions ? ` (${med.instructions})` : ''}`
              ).join('\n')
            : ''
          
          await api.post(`/doctor/appointments/${this.currentAppointment.id}/complete`, {
            diagnosis: this.completionForm.diagnosis,
            prescription: prescriptionText,
            notes: this.completionForm.notes,
            next_visit_date: this.completionForm.nextVisitDate || null,
            medicines: this.completionForm.medicines
          })
          
          alert('Appointment marked as completed!')
          this.showCompleteModal = false
          this.completionForm = { diagnosis: '', notes: '', nextVisitDate: '', medicines: [] }
          this.selectedMedicine = null
          this.medicineQuantity = ''
          this.medicineInstructions = ''
          
          // Reload appointments
          await this.loadAppointments()
          
          // Update stats for current date
          const targetDate = this.currentDate
          targetDate.setHours(0, 0, 0, 0)
          const filtered = this.appointments.filter(apt => {
            if (!apt.appointment_date) return false
            const aptDate = new Date(apt.appointment_date)
            aptDate.setHours(0, 0, 0, 0)
            return aptDate.getTime() === targetDate.getTime()
          })
          this.updateStats(filtered)
          
          // Trigger dashboard refresh to update consultation count
          // Check if we're in an iframe or same window
          if (window.parent && window.parent !== window) {
            window.parent.postMessage({ type: 'appointment_completed' }, '*')
          } else {
            // If on same domain, trigger dashboard refresh via event
            window.dispatchEvent(new CustomEvent('appointmentCompleted'))
          }
          
          // Also try to refresh dashboard data if dashboard is open in another tab
          try {
            // Store completion event in localStorage for dashboard to pick up
            localStorage.setItem('appointment_completed', Date.now().toString())
            localStorage.setItem('appointment_completed_id', this.currentAppointment.id.toString())
          } catch (e) {
            console.log('Could not store completion event:', e)
          }
        }
      } catch (error) {
        alert('Failed to complete appointment')
        console.error(error)
      }
    },
    closeViewModal() {
      this.showViewModal = false
      this.currentAppointment = null
    },
    handleImageError(event) {
      event.target.style.display = 'none'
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

/* Hover effects for buttons */
.btn-primary-hover:hover {
  opacity: 0.9;
}

.btn-secondary-hover:hover {
  background-color: var(--bs-secondary-bg-subtle) !important;
}

.close-btn-hover:hover {
  color: var(--bs-dark) !important;
}

.remove-btn-hover:hover {
  color: var(--bs-danger) !important;
  opacity: 0.8;
}
</style>
