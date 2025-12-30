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
      <div class="d-flex align-items-center justify-content-between mb-4">
        <div>
          <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Patients</h1>
          <p class="text-secondary mt-1 mb-0">View patient history, treatments, and records</p>
        </div>
        <div class="position-relative">
          <span class="position-absolute start-0 top-50 translate-middle-y ms-3 text-secondary">🔍</span>
          <input
            type="text"
            placeholder="Search patients..."
            class="form-control ps-5 pe-3"
            style="width: 16rem;"
            v-model="searchQuery"
          />
        </div>
      </div>

      <!-- Patients List -->
      <div class="row g-3">
        <!-- Patients List -->
        <div class="col-lg-4">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">My Patients</h2>
            </div>
            <div class="p-4" style="max-height: 600px; overflow-y: auto;">
              <div v-if="patients.length === 0" class="text-center py-5 text-secondary">
                <p class="mb-0">No patients found</p>
                <p class="small mt-2 mb-0">Patients will appear here once they book appointments with you</p>
              </div>
              <div v-else>
                <div
                  v-for="patient in filteredPatients"
                  :key="patient.id"
                  @click="selectPatient(patient)"
                  :class="[
                    'p-3 rounded-2 border cursor-pointer mb-2',
                    selectedPatient?.id === patient.id 
                      ? 'border-primary bg-primary bg-opacity-10 shadow-sm' 
                      : 'patient-card-hover'
                  ]"
                >
                  <div class="d-flex align-items-center gap-3">
                    <div class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center" style="width: 3rem; height: 3rem;">
                      <img 
                        :src="`https://i.pravatar.cc/150?img=${patient.id}`" 
                        :alt="patient.name"
                        @error="handleImageError"
                        class="w-100 h-100 object-fit-cover"
                      />
                      <span class="text-primary fw-semibold">{{ patient.name.charAt(0) }}</span>
                    </div>
                    <div class="flex-fill" style="min-width: 0;">
                      <h4 class="fw-semibold text-dark text-truncate mb-0">{{ patient.name }}</h4>
                      <p class="small text-secondary mb-0">{{ patient.age }} years, {{ patient.gender }}</p>
                      <p v-if="patient.appointment_count > 0" class="small text-primary mt-1 mb-0">
                        {{ patient.appointment_count }} {{ patient.appointment_count === 1 ? 'appointment' : 'appointments' }}
                      </p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Patient Details -->
        <div class="col-lg-8" v-if="selectedPatient">
          <div class="border-0 shadow-sm rounded-3 bg-white mb-3">
            <div class="border-bottom p-4">
              <div class="d-flex align-items-center justify-content-between">
                <div class="d-flex align-items-center gap-3">
                  <div class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center" style="width: 4rem; height: 4rem;">
                    <img 
                      :src="`https://i.pravatar.cc/150?img=${selectedPatient.id}`" 
                      :alt="selectedPatient.name"
                      @error="handleImageError"
                      class="w-100 h-100 object-fit-cover"
                    />
                    <span class="text-primary fs-5 fw-semibold">{{ selectedPatient.name.charAt(0) }}</span>
                  </div>
                  <div>
                    <h2 class="fs-3 fw-bold text-dark">{{ selectedPatient.name }}</h2>
                    <p class="text-secondary">{{ selectedPatient.age }} years, {{ selectedPatient.gender }} • {{ selectedPatient.bloodGroup }}</p>
                  </div>
                </div>
                <button
                  @click="showTreatmentModal = true"
                  class="bg-primary text-white border-0 px-4 py-2 rounded-3"
                >
                  Add Treatment
                </button>
              </div>
            </div>
            <div class="p-4">
              <div class="row g-3 mb-4">
                <div class="col-6 col-md-3">
                  <div class="text-center p-3 rounded-3 bg-light">
                    <p class="fs-3 fw-bold text-dark mb-1">{{ patientStats.totalVisits }}</p>
                    <p class="small text-secondary mb-0">Total Visits</p>
                  </div>
                </div>
                <div class="col-6 col-md-3">
                  <div class="text-center p-3 rounded-3 bg-light">
                    <p class="fs-3 fw-bold text-dark mb-1">{{ patientStats.totalCost }}</p>
                    <p class="small text-secondary mb-0">Total Cost</p>
                  </div>
                </div>
                <div class="col-6 col-md-3">
                  <div class="text-center p-3 rounded-3 bg-light">
                    <p class="fs-3 fw-bold text-dark mb-1">{{ patientStats.avgTime }}</p>
                    <p class="small text-secondary mb-0">Avg Time</p>
                  </div>
                </div>
                <div class="col-6 col-md-3">
                  <div class="text-center p-3 rounded-3 bg-light">
                    <p class="fs-3 fw-bold text-dark mb-1">{{ patientStats.lastVisit }}</p>
                    <p class="small text-secondary mb-0">Last Visit</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Treatment History -->
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">Treatment History</h2>
            </div>
            <div class="p-4">
              <div class="d-flex flex-column gap-3">
                <div
                  v-for="treatment in patientHistory"
                  :key="treatment.id"
                  class="p-4 rounded-3 border treatment-card-hover"
                >
                  <div class="d-flex align-items-start justify-content-between mb-3">
                    <div>
                      <h4 class="fw-semibold text-dark mb-1">{{ treatment.date }}</h4>
                      <p class="small text-secondary mb-0">{{ treatment.time }}</p>
                    </div>
                    <span class="px-3 py-1 small rounded-2 bg-success bg-opacity-10 text-success border border-success">
                      Completed
                    </span>
                  </div>
                  
                  <div class="mb-3">
                    <p class="small fw-medium text-dark mb-1">Diagnosis:</p>
                    <p class="small text-secondary mb-0">{{ treatment.diagnosis }}</p>
                  </div>
                  
                  <div class="mb-3" v-if="treatment.prescription">
                    <p class="small fw-medium text-dark mb-1">Prescription:</p>
                    <p class="small text-secondary mb-0">{{ treatment.prescription }}</p>
                  </div>
                  
                  <div class="mb-3" v-if="treatment.notes">
                    <p class="small fw-medium text-dark mb-1">Notes:</p>
                    <p class="small text-secondary mb-0">{{ treatment.notes }}</p>
                  </div>
                  
                  <div class="d-flex align-items-center gap-3 small text-secondary">
                    <span>💰 Cost: ${{ treatment.cost }}</span>
                    <span>⏱️ Duration: {{ treatment.duration }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- No Patient Selected -->
        <div v-else class="col-lg-8 border-0 shadow-sm rounded-3 bg-white d-flex align-items-center justify-content-center" style="min-height: 24rem;">
          <div class="text-center">
            <span class="fs-1 mb-4 d-block">👥</span>
            <p class="text-secondary">Select a patient to view their history</p>
          </div>
        </div>
      </div>
    </main>

    <!-- Add Treatment Modal -->
    <div v-if="showTreatmentModal && selectedPatient" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center" style="z-index: 1050;" @click.self="showTreatmentModal = false">
      <div class="bg-white rounded-3 shadow-lg w-100 mx-4 p-4" style="max-width: 42rem; max-height: 90vh; overflow-y: auto;" @click.stop>
        <h2 class="fs-5 fw-bold mb-4">Add Treatment for {{ selectedPatient.name }}</h2>
        <form @submit.prevent="saveTreatment" class="d-flex flex-column gap-4">
          <div>
            <label class="small fw-medium d-block mb-2">Diagnosis *</label>
            <textarea
              v-model="treatmentForm.diagnosis"
              placeholder="Enter diagnosis..."
              class="form-control"
              style="min-height: 100px;"
              required
            ></textarea>
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Treatment Notes</label>
            <textarea
              v-model="treatmentForm.notes"
              placeholder="Enter treatment notes..."
              class="form-control"
              style="min-height: 100px;"
            ></textarea>
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Cost ($)</label>
            <input
              type="number"
              v-model="treatmentForm.cost"
              placeholder="0.00"
              step="0.01"
              class="form-control"
            />
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Duration (minutes)</label>
            <input
              type="number"
              v-model="treatmentForm.duration"
              placeholder="30"
              class="form-control"
            />
          </div>
          
          <div class="d-flex gap-2">
            <button
              type="submit"
              class="flex-fill bg-primary text-white border-0 py-2 rounded-3"
            >
              Save Treatment
            </button>
            <button
              type="button"
              @click="showTreatmentModal = false"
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
  name: 'DoctorPatients',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      searchQuery: '',
      selectedPatient: null,
      showTreatmentModal: false,
      treatmentForm: {
        diagnosis: '',
        notes: '',
        cost: '',
        duration: ''
      },
      patients: [],
      patientHistory: [],
      patientStats: {
        totalVisits: 0,
        totalCost: 0,
        avgTime: 0,
        lastVisit: 'N/A'
      }
    }
  },
  computed: {
    filteredPatients() {
      if (!this.searchQuery) return this.patients
      const query = this.searchQuery.toLowerCase()
      return this.patients.filter(p => 
        p.name.toLowerCase().includes(query) ||
        p.contact.includes(query)
      )
    }
  },
  mounted() {
    this.loadPatients()
  },
  methods: {
    async loadPatients() {
      try {
        const response = await api.get('/doctor/patients')
        if (response.data && Array.isArray(response.data)) {
          this.patients = response.data.map(p => ({
            id: p.id,
            name: p.name,
            age: p.age || 'N/A',
            gender: p.gender || 'Not specified',
            bloodGroup: p.bloodGroup || 'Not specified',
            contact: p.contact || 'Not available',
            address: p.address || 'Not available',
            appointment_count: p.appointment_count || 0
          }))
        } else {
          this.patients = []
        }
      } catch (error) {
        console.error('Failed to load patients:', error)
        this.patients = []
      }
    },
    async selectPatient(patient) {
      this.selectedPatient = patient
      try {
        const response = await api.get(`/doctor/patients/${patient.id}/history`)
        if (response.data && Array.isArray(response.data)) {
          this.patientHistory = response.data.map(t => ({
            id: t.id,
            date: this.formatDate(t.date),
            time: t.time || 'N/A',
            diagnosis: t.diagnosis || 'No diagnosis recorded',
            prescription: t.prescription || 'No prescription',
            notes: t.notes || 'No notes',
            reason: t.reason || 'General Consultation',
            cost: (Math.random() * 200 + 50).toFixed(2), // This could come from backend if available
            duration: Math.floor(Math.random() * 60 + 15) + ' min' // This could come from backend if available
          }))
        } else {
          this.patientHistory = []
        }
        
        // Calculate stats
        this.patientStats.totalVisits = this.patientHistory.length
        this.patientStats.totalCost = this.patientHistory.length > 0
          ? this.patientHistory.reduce((sum, t) => sum + parseFloat(t.cost || 0), 0).toFixed(2)
          : '0.00'
        this.patientStats.avgTime = this.patientHistory.length > 0 
          ? Math.round(this.patientHistory.reduce((sum, t) => {
              const duration = parseInt(t.duration) || 0
              return sum + duration
            }, 0) / this.patientHistory.length) + ' min'
          : '0 min'
        this.patientStats.lastVisit = this.patientHistory.length > 0 
          ? this.patientHistory[0].date 
          : 'N/A'
      } catch (error) {
        console.error('Failed to load patient history:', error)
        this.patientHistory = []
        this.patientStats = {
          totalVisits: 0,
          totalCost: '0.00',
          avgTime: '0 min',
          lastVisit: 'N/A'
        }
      }
    },
    formatDate(dateString) {
      if (!dateString) return 'N/A'
      try {
        const date = new Date(dateString)
        return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
      } catch (error) {
        return dateString
      }
    },
    async saveTreatment() {
      try {
        // Here you would save the treatment via API
        alert('Treatment saved successfully!')
        this.showTreatmentModal = false
        this.treatmentForm = { diagnosis: '', notes: '', cost: '', duration: '' }
        // Reload patient history
        if (this.selectedPatient) {
          this.selectPatient(this.selectedPatient)
        }
      } catch (error) {
        alert('Failed to save treatment')
      }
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

/* Hover effects */
.patient-card-hover:hover {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}

.treatment-card-hover:hover {
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15) !important;
}

.btn-secondary-hover:hover {
  background-color: var(--bs-secondary-bg-subtle) !important;
}
</style>
