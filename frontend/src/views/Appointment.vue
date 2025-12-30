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
          <h1 class="fs-2 fw-bold text-dark mb-0">Appointment Management</h1>
          <p class="text-secondary mt-1 mb-0">Manage all appointments and schedules</p>
        </div>
        
        <button 
          class="bg-primary text-white border-0 shadow-sm px-3 py-2 rounded-2 d-flex align-items-center gap-2"
          @click="openNewAppointmentDialog"
        >
          <span>➕</span>
          New Appointment
        </button>
      </div>

      <!-- Stats Grid -->
      <div class="row g-3 mb-4">
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Total Appointments"
            :value="totalAppointmentsCount"
            icon="📅"
            variant="primary"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Upcoming"
            :value="upcomingCount"
            icon="🕐"
            variant="accent"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Completed"
            :value="completedCount"
            icon="✅"
            variant="success"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Cancelled"
            :value="cancelledCount"
            icon="❌"
            variant="default"
          />
        </div>
      </div>

      <!-- Filters & Search -->
      <div class="d-flex flex-column flex-md-row gap-3 mb-4">
        <div class="position-relative flex-fill">
          <span class="position-absolute start-0 top-50 translate-middle-y ms-3 text-secondary">🔍</span>
          <input
            type="text"
            v-model="searchQuery"
            placeholder="Search by patient, doctor, or appointment ID..."
            class="form-control ps-5 pe-3"
          />
        </div>
        <select v-model="statusFilter" class="form-select" style="width: 12rem;">
          <option value="all">All Status</option>
          <option value="booked">Booked</option>
          <option value="upcoming">Upcoming</option>
          <option value="completed">Completed</option>
          <option value="cancelled">Cancelled</option>
        </select>
        <select v-model="departmentFilter" class="form-select" style="width: 12rem;">
          <option value="all-dept">All Departments</option>
          <option value="cardiology">Cardiology</option>
          <option value="dermatology">Dermatology</option>
          <option value="orthopedics">Orthopedics</option>
          <option value="neurology">Neurology</option>
          <option value="pediatrics">Pediatrics</option>
          <option value="ophthalmology">Ophthalmology</option>
        </select>
      </div>

      <!-- Appointments View -->
      <div>
        <div class="d-flex justify-content-between align-items-center mb-4">
          <div class="d-flex gap-2 bg-light p-1 rounded-2">
            <button 
              :class="['px-3 py-2 rounded-2', selectedView === 'list' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
              @click="selectedView = 'list'"
            >
              List View
            </button>
            <button 
              :class="['px-3 py-2 rounded-2', selectedView === 'calendar' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
              @click="selectedView = 'calendar'"
            >
              Calendar View
            </button>
          </div>
          
          <div class="d-flex align-items-center gap-2">
            <div class="d-flex align-items-center gap-2">
              <div class="w-3 h-3 rounded-circle bg-primary"></div>
              <span class="small text-secondary">Booked</span>
            </div>
            <div class="d-flex align-items-center gap-2">
              <div class="w-3 h-3 rounded-circle bg-success"></div>
              <span class="small text-secondary">Completed</span>
            </div>
            <div class="d-flex align-items-center gap-2">
              <div class="w-3 h-3 rounded-circle bg-danger"></div>
              <span class="small text-secondary">Cancelled</span>
            </div>
          </div>
        </div>

        <!-- List View -->
        <div v-if="selectedView === 'list'" class="border-0 shadow-sm rounded-3 overflow-hidden bg-white">
          <div class="table-responsive">
            <table class="table">
              <thead class="border-bottom bg-light">
                <tr>
                  <th class="text-start small fw-semibold text-dark">Patient</th>
                  <th class="text-start small fw-semibold text-dark">Doctor</th>
                  <th class="text-start small fw-semibold text-dark">Department</th>
                  <th class="text-start small fw-semibold text-dark">Date & Time</th>
                  <th class="text-start small fw-semibold text-dark">Type</th>
                  <th class="text-start small fw-semibold text-dark">Status</th>
                  <th class="text-start small fw-semibold text-dark">Payment</th>
                  <th class="text-start small fw-semibold text-dark">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-if="filteredAppointments.length === 0">
                  <td colspan="8" class="text-center text-secondary py-5">
                    No appointments found matching your filters.
                  </td>
                </tr>
                <tr 
                  v-for="apt in filteredAppointments" 
                  :key="apt.id"
                  class="table-row-hover"
                >
                  <td>
                    <div class="fw-medium text-dark">{{ apt.patient }}</div>
                  </td>
                  <td class="small text-secondary">{{ apt.doctor }}</td>
                  <td class="small text-secondary">{{ apt.department }}</td>
                  <td>
                    <div class="small text-dark">{{ apt.date }}</div>
                    <div class="small text-secondary">{{ apt.time }}</div>
                  </td>
                  <td>
                    <span class="px-2 py-1 small border rounded-2">{{ apt.type }}</span>
                  </td>
                  <td>
                    <span 
                      :class="['px-2 py-1 small rounded-2 border-0 text-capitalize fw-semibold', getStatusColor(apt.status)]"
                      :style="apt.status === 'booked' ? 'color: white;' : ''"
                    >
                      {{ apt.status || 'N/A' }}
                    </span>
                  </td>
                  <td>
                    <button
                      v-if="apt.payment !== 'paid'"
                      @click="handlePayNow(apt.id)"
                      class="px-3 py-1 small fw-medium text-white bg-primary btn-primary-hover border-0 rounded-2"
                    >
                      Pay Now
                    </button>
                    <span 
                      v-else
                      :class="['px-2 py-1 small rounded-2 border-0 text-capitalize', getPaymentColor(apt.payment)]"
                    >
                      {{ apt.payment }}
                    </span>
                  </td>
                  <td>
                    <div class="d-flex align-items-center gap-2">
                      <button 
                        v-if="apt.status === 'booked'"
                        @click="cancelAppointment(apt.id)"
                        class="text-danger small text-decoration-none border-0 bg-transparent p-0"
                      >
                        Cancel
                      </button>
                      <button 
                        @click="viewAppointment(apt.id)"
                        class="text-primary small text-decoration-none border-0 bg-transparent p-0"
                      >
                        View
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <!-- Calendar View -->
        <div v-if="selectedView === 'calendar'" class="row g-3">
          <div class="col-lg-4">
            <div class="border-0 shadow-sm rounded-3 bg-white p-4">
              <div class="text-center mb-3">
                <h3 class="fw-bold fs-5 mb-0">{{ formatDate(date) }}</h3>
              </div>
              <input 
                type="date" 
                v-model="dateString"
                class="form-control"
              />
            </div>
          </div>
          
          <div class="col-lg-8">
            <div class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Appointments for {{ formatDate(date) }}</h2>
              </div>
              <div class="p-4" style="max-height: 400px; overflow-y: auto;">
                <div v-if="dateAppointments.length === 0" class="text-center text-secondary py-5">
                  <p class="mb-0">No appointments found for this date.</p>
                </div>
                <div v-else>
                  <div 
                    v-for="apt in dateAppointments" 
                    :key="apt.id"
                    class="p-3 rounded-2 border bg-light mb-3 card-hover"
                  >
                    <div class="d-flex align-items-start justify-content-between">
                      <div class="flex-fill">
                        <div class="d-flex align-items-center gap-3 mb-2">
                          <h4 class="fw-semibold text-dark mb-0">{{ apt.patient }}</h4>
                          <span class="px-2 py-1 small border rounded-2">{{ apt.type }}</span>
                        </div>
                        <p class="small text-secondary mb-0">with {{ apt.doctor }}</p>
                        <p class="small text-secondary mt-1 mb-0">{{ apt.department }}</p>
                        <div class="d-flex align-items-center gap-2 mt-2 small text-secondary">
                          <span>🕐</span>
                          <span>{{ apt.time }}</span>
                        </div>
                      </div>
                      <span 
                        :class="['px-2 py-1 small rounded-2 border-0 text-capitalize fw-semibold', getStatusColor(apt.status)]"
                        :style="apt.status === 'booked' ? 'color: white;' : ''"
                      >
                        {{ apt.status || 'N/A' }}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- New Appointment Dialog -->
    <div v-if="isDialogOpen" class="position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3" style="z-index: 1050;" @click.self="isDialogOpen = false">
      <div class="bg-white rounded-3 shadow-lg w-100 d-flex flex-column" style="max-width: 42rem; max-height: 90vh;">
        <div class="p-4 border-bottom">
          <h2 class="fs-5 fw-bold mb-0">Book New Appointment</h2>
        </div>
        
        <div class="overflow-y-auto flex-fill p-4">
          <form @submit.prevent="handleSubmit">
            <!-- Doctor Selection -->
            <div class="mb-3">
              <label class="d-block small fw-medium text-dark mb-2">Select Doctor</label>
              <select 
                v-model="appointmentForm.doctorId"
                @change="handleDoctorOrDateChange"
                class="form-select"
                required
              >
                <option value="" disabled>Select a doctor</option>
                <option v-for="doctor in availableDoctors" :key="doctor.id" :value="doctor.id">
                  Dr. {{ doctor.name }} - {{ doctor.specialization }}
                </option>
              </select>
            </div>

            <!-- Date Picker -->
            <div class="mb-3">
              <label class="d-block small fw-medium text-dark mb-2">Appointment Date</label>
              <input 
                type="date" 
                v-model="appointmentForm.date"
                @change="handleDoctorOrDateChange"
                :min="new Date().toISOString().split('T')[0]"
                class="form-control"
                required
              >
            </div>

            <!-- Time Slot -->
            <div class="mb-3">
              <label class="d-block small fw-medium text-dark mb-2">Select Time Slot</label>
              <div class="row g-2">
                <div class="col-4" v-for="slot in availableTimeSlots" :key="slot">
                  <button
                    type="button"
                    @click="appointmentForm.time = slot"
                    class="w-100 px-3 py-2 border rounded-2 small text-center"
                    :class="{
                      'border-primary bg-primary bg-opacity-10 text-primary': appointmentForm.time === slot,
                      'border-secondary time-slot-hover': appointmentForm.time !== slot
                    }"
                  >
                    {{ slot }}
                  </button>
                </div>
              </div>
            </div>

            <!-- Reason for Visit -->
            <div class="mb-3">
              <label class="d-block small fw-medium text-dark mb-2">Reason for Visit</label>
              <textarea
                v-model="appointmentForm.reason"
                placeholder="Briefly describe the reason for your visit"
                class="form-control"
                style="min-height: 100px;"
              ></textarea>
            </div>
          </form>
        </div>
        
        <!-- Dialog Footer -->
        <div class="p-3 border-top d-flex justify-content-end gap-2">
          <button
            @click="isDialogOpen = false"
            class="px-3 py-2 border rounded-2 time-slot-hover"
          >
            Cancel
          </button>
          <button
            @click="handleSubmit"
            :disabled="isSubmitting"
            class="px-3 py-2 bg-primary text-white rounded-2 btn-primary-hover border-0 d-flex align-items-center gap-2"
          >
            <span v-if="isSubmitting" class="spinner-border spinner-border-sm" role="status"></span>
            {{ isSubmitting ? 'Booking...' : 'Book Appointment' }}
          </button>
        </div>
      </div>
    </div>

    <!-- View Appointment Details Modal -->
    <div 
      v-if="showViewModal" 
      class="position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3" 
      style="z-index: 1050;"
      @click.self="closeViewModal"
    >
      <div class="bg-white rounded-3 shadow-lg w-100 d-flex flex-column" style="max-width: 48rem; max-height: 90vh;">
        <div class="p-4 border-bottom d-flex align-items-center justify-content-between">
          <h2 class="fs-5 fw-bold text-dark mb-0">Appointment Details</h2>
          <button
            @click="closeViewModal"
            class="d-flex align-items-center justify-content-center rounded-circle bg-light close-btn-hover border-0" style="width: 2.25rem; height: 2.25rem;"
            aria-label="Close appointment details"
          >
            <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="18" y1="6" x2="6" y2="18"></line>
              <line x1="6" y1="6" x2="18" y2="18"></line>
            </svg>
          </button>
        </div>
        
        <div class="overflow-y-auto flex-fill p-4">
          <div v-if="isLoadingAppointment" class="text-center py-5">
            <div class="spinner-border text-primary" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <p class="text-secondary mt-2 mb-0">Loading appointment details...</p>
          </div>
          
          <div v-else-if="selectedAppointment">
            <!-- Patient Information -->
            <div class="border-bottom pb-3 mb-3">
              <h3 class="fs-5 fw-semibold text-dark mb-3">Patient Information</h3>
              <div class="row g-3">
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Patient Name</label>
                  <p class="text-dark fw-medium mt-1 mb-0">{{ selectedAppointment.patient_name || 'N/A' }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Age</label>
                  <p class="text-dark fw-medium mt-1 mb-0">{{ selectedAppointment.patient_age || 'N/A' }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Gender</label>
                  <p class="text-dark fw-medium mt-1 mb-0">{{ selectedAppointment.patient_gender || 'N/A' }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Contact</label>
                  <p class="text-dark fw-medium mt-1 mb-0">{{ selectedAppointment.patient_contact || 'N/A' }}</p>
                </div>
                <div v-if="selectedAppointment.patient_address" class="col-12">
                  <label class="small fw-medium text-secondary">Address</label>
                  <p class="text-dark fw-medium mt-1 mb-0">{{ selectedAppointment.patient_address }}</p>
                </div>
              </div>
            </div>

            <!-- Doctor Information -->
            <div class="border-bottom pb-3 mb-3">
              <h3 class="fs-5 fw-semibold text-dark mb-3">Doctor Information</h3>
              <div class="row g-3">
                <div>
                  <label class="small fw-medium text-secondary">Doctor Name</label>
                  <p class="text-dark fw-medium mt-1">{{ selectedAppointment.doctor_name || 'N/A' }}</p>
                </div>
                <div>
                  <label class="small fw-medium text-secondary">Specialization</label>
                  <p class="text-dark fw-medium mt-1">{{ selectedAppointment.doctor_specialization || 'N/A' }}</p>
                </div>
                <div v-if="selectedAppointment.doctor_contact">
                  <label class="small fw-medium text-secondary">Contact</label>
                  <p class="text-dark fw-medium mt-1">{{ selectedAppointment.doctor_contact }}</p>
                </div>
              </div>
            </div>

            <!-- Appointment Details -->
            <div class="border-bottom pb-4">
              <h3 class="fs-5 fw-semibold text-dark mb-4">Appointment Details</h3>
              <div class="row g-4">
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Appointment Date</label>
                  <p class="text-dark fw-medium mt-1">{{ formatAppointmentDate(selectedAppointment.appointment_date) }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Appointment Time</label>
                  <p class="text-dark fw-medium mt-1">{{ formatAppointmentTime(selectedAppointment.appointment_time) }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Status</label>
                  <p class="mt-1">
                    <span :class="['px-2 py-1 small rounded-2 border-0 text-capitalize', getStatusColor(selectedAppointment.status)]">
                      {{ selectedAppointment.status || 'N/A' }}
                    </span>
                  </p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Disease Category</label>
                  <p class="text-dark fw-medium mt-1">{{ selectedAppointment.disease_category || selectedAppointment.disease || selectedAppointment.doctor_specialization || 'Not specified' }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Appointment Type</label>
                  <p class="text-dark fw-medium mt-1">{{ selectedAppointment.appointment_type || 'Checkup' }}</p>
                </div>
                <div class="col-md-6">
                  <label class="small fw-medium text-secondary">Preferred Mode</label>
                  <p class="text-dark fw-medium mt-1">{{ selectedAppointment.preferred_mode || 'In-person' }}</p>
                </div>
              </div>
            </div>

            <!-- Reason/Symptoms -->
            <div>
              <h3 class="fs-5 fw-semibold text-dark mb-4">Reason / Symptoms</h3>
              <div class="bg-light rounded-3 p-4">
                <p class="text-dark">{{ selectedAppointment.reason || 'No reason provided' }}</p>
              </div>
            </div>
          </div>
        </div>
        
        <div class="p-4 border-top d-flex justify-content-end">
          <button
            @click="closeViewModal"
            class="px-4 py-2 bg-primary text-white rounded-3 btn-primary-hover border-0"
          >
            Close
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import Sidebar from './sidebar.vue'
import StatsCard from './statscard.vue'
import { ref, onMounted } from 'vue'
import { appointmentService } from '../services/appointmentService'
import api from '../services/api'
import { toast } from 'vue3-toastify'
import 'vue3-toastify/dist/index.css'

export default {
  name: 'Appointment',
  components: {
    Sidebar,
    StatsCard
  },
  data() {
    return {
      sidebarOpen: false,
      isDialogOpen: false,
      isSubmitting: false,
      selectedView: 'list',
      date: new Date(),
      appointments: [],
      availableDoctors: [],
      availableTimeSlots: [
        '09:00', '10:00', '11:00', '12:00', '14:00', '15:00', '16:00', '17:00'
      ],
      appointmentForm: {
        doctorId: '',
        date: '',
        time: '',
        reason: ''
      },
      showViewModal: false,
      selectedAppointment: null,
      isLoadingAppointment: false,
      searchQuery: '',
      statusFilter: 'all',
      departmentFilter: 'all-dept'
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'patient'
    },
    dateString: {
      get() {
        return this.date.toISOString().split('T')[0]
      },
      set(value) {
        this.date = new Date(value)
      }
    },
    upcomingAppointments() {
      // For calendar view - show booked appointments
      const today = new Date()
      today.setHours(0, 0, 0, 0)
      return this.appointments.filter(a => {
        if (a.status !== 'booked') return false
        const aptDate = new Date(a.appointment_date || a.date)
        aptDate.setHours(0, 0, 0, 0)
        return aptDate >= today
      })
    },
    totalAppointmentsCount() {
      // Return total count of all appointments
      return this.appointments.length
    },
    upcomingCount() {
      const today = new Date()
      today.setHours(0, 0, 0, 0)
      return this.appointments.filter(apt => {
        if (apt.status !== 'booked') return false
        const aptDate = new Date(apt.appointment_date || apt.date)
        aptDate.setHours(0, 0, 0, 0)
        return aptDate >= today
      }).length
    },
    completedCount() {
      return this.appointments.filter(apt => apt.status === 'completed').length
    },
    cancelledCount() {
      return this.appointments.filter(apt => apt.status === 'cancelled').length
    },
    dateAppointments() {
      // For calendar view - show appointments for selected date
      const selectedDate = new Date(this.date)
      selectedDate.setHours(0, 0, 0, 0)
      return this.appointments.filter(apt => {
        const aptDate = new Date(apt.appointment_date || apt.date)
        aptDate.setHours(0, 0, 0, 0)
        return aptDate.getTime() === selectedDate.getTime()
      })
    },
    filteredAppointments() {
      let filtered = [...this.appointments]
      
      // Filter by status
      if (this.statusFilter !== 'all') {
        if (this.statusFilter === 'upcoming') {
          // Show booked appointments that are in the future
          const today = new Date()
          today.setHours(0, 0, 0, 0)
          filtered = filtered.filter(apt => {
            if (apt.status !== 'booked') return false
            const aptDate = new Date(apt.appointment_date || apt.date)
            aptDate.setHours(0, 0, 0, 0)
            return aptDate >= today
          })
        } else {
          filtered = filtered.filter(apt => apt.status === this.statusFilter)
        }
      }
      
      // Filter by department
      if (this.departmentFilter !== 'all-dept') {
        filtered = filtered.filter(apt => {
          const dept = (apt.department || apt.doctor_specialization || '').toLowerCase()
          return dept.includes(this.departmentFilter.toLowerCase())
        })
      }
      
      // Filter by search query
      if (this.searchQuery.trim()) {
        const query = this.searchQuery.toLowerCase().trim()
        filtered = filtered.filter(apt => {
          const patientMatch = (apt.patient || '').toLowerCase().includes(query)
          const doctorMatch = (apt.doctor || '').toLowerCase().includes(query)
          const deptMatch = (apt.department || '').toLowerCase().includes(query)
          const idMatch = String(apt.id || '').includes(query)
          return patientMatch || doctorMatch || deptMatch || idMatch
        })
      }
      
      // Sort by date (most recent first)
      return filtered.sort((a, b) => {
        const dateA = new Date(a.appointment_date || a.date)
        const dateB = new Date(b.appointment_date || b.date)
        return dateB - dateA
      })
    }
  },
  methods: {
    async fetchAppointments() {
      try {
        // Fetch appointments for the current user (patient)
        const data = await appointmentService.getPatientAppointments();
        
        // Parse time from ISO format if needed
        this.appointments = data.map(apt => {
          let appointmentTime = apt.appointment_time;
          if (appointmentTime && appointmentTime.includes('T')) {
            // If it's in ISO format, extract just the time part
            const timeMatch = appointmentTime.match(/T(\d{2}):(\d{2})/);
            if (timeMatch) {
              appointmentTime = `${timeMatch[1]}:${timeMatch[2]}`;
            }
          }
          
          // Format date
          const appointmentDate = new Date(apt.appointment_date);
          const formattedDate = appointmentDate.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'short',
            day: 'numeric'
          });
          
          return {
            id: apt.id,
            patient: apt.patient_name || 'Unknown Patient',
            doctor: apt.doctor_name || 'Unknown Doctor',
            department: apt.doctor_specialization || 'General',
            date: formattedDate,
            time: appointmentTime || 'N/A',
            type: apt.appointment_type || 'Checkup',
            status: apt.status || 'booked',
            payment: apt.payment_status || 'pending', // Default to pending if not paid
            // Keep original data for compatibility
            appointment_date: apt.appointment_date,
            appointment_time: appointmentTime,
            doctor_name: apt.doctor_name,
            doctor_specialization: apt.doctor_specialization,
            patient_name: apt.patient_name
          };
        });
      } catch (error) {
        console.error('Error fetching appointments:', error);
        toast.error('Failed to load appointments');
        this.appointments = [];
      }
    },
    
    async fetchDoctors() {
      try {
        const response = await api.get('/patient/doctors');
        this.availableDoctors = response.data.map(doc => ({
          id: doc.id,
          name: doc.name,
          specialization: doc.specialization
        }));
      } catch (error) {
        console.error('Error fetching doctors:', error);
        toast.error('Failed to load doctors');
        this.availableDoctors = [];
      }
    },
    
    openNewAppointmentDialog() {
      this.appointmentForm = {
        doctorId: '',
        date: '',
        time: '',
        reason: ''
      };
      // Reset to default time slots
      this.availableTimeSlots = ['09:00', '10:00', '11:00', '12:00', '14:00', '15:00', '16:00', '17:00'];
      this.isDialogOpen = true;
      if (this.availableDoctors.length === 0) {
        this.fetchDoctors();
      }
    },
    
    async handleDoctorOrDateChange() {
      // Reset selected time when doctor or date changes
      this.appointmentForm.time = '';
      
      // Fetch available time slots if both doctor and date are selected
      if (this.appointmentForm.doctorId && this.appointmentForm.date) {
        await this.fetchAvailableTimeSlots();
      } else {
        // Reset to default time slots
        this.availableTimeSlots = ['09:00', '10:00', '11:00', '12:00', '14:00', '15:00', '16:00', '17:00'];
      }
    },
    
    async fetchAvailableTimeSlots() {
      if (!this.appointmentForm.doctorId || !this.appointmentForm.date) {
        return;
      }
      
      try {
        const data = await appointmentService.getAvailableTimeSlots(
          this.appointmentForm.doctorId,
          this.appointmentForm.date
        );
        this.availableTimeSlots = data.available_slots || [];
      } catch (error) {
        console.error('Error fetching available time slots:', error);
        // Keep default time slots on error
        this.availableTimeSlots = ['09:00', '10:00', '11:00', '12:00', '14:00', '15:00', '16:00', '17:00'];
      }
    },
    
    async handleSubmit() {
      if (!this.appointmentForm.doctorId || !this.appointmentForm.date || !this.appointmentForm.time) {
        toast.warning('Please fill in all required fields');
        return;
      }
      
      this.isSubmitting = true;
      
      try {
        await appointmentService.bookAppointment(
          this.appointmentForm.doctorId,
          {
            date: this.appointmentForm.date,
            time: this.appointmentForm.time,
            reason: this.appointmentForm.reason || 'General Consultation'
          }
        );
        
        toast.success('Appointment booked successfully!');
        this.isDialogOpen = false;
        // Refresh the appointments list
        await this.fetchAppointments();
        
        // Notify Patient Dashboard to refresh by setting a flag in localStorage
        localStorage.setItem('appointment_updated', Date.now().toString());
        // Dispatch a custom event for real-time updates
        window.dispatchEvent(new Event('appointmentUpdated'));
      } catch (error) {
        console.error('Error booking appointment:', error);
        const errorMessage = typeof error === 'string' ? error : (error.response?.data?.error || error.message || 'Failed to book appointment');
        toast.error(errorMessage);
      } finally {
        this.isSubmitting = false;
      }
    },
    
    handlePayNow(appointmentId) {
      // Redirect to payment page with appointment ID
      this.$router.push({
        name: 'Payment',
        query: { appointmentId: appointmentId }
      });
    },
    
    async cancelAppointment(appointmentId) {
      if (!confirm('Are you sure you want to cancel this appointment?')) {
        return;
      }
      
      try {
        await appointmentService.cancelAppointment(appointmentId);
        toast.success('Appointment cancelled successfully');
        this.fetchAppointments(); // Refresh the appointments list
      } catch (error) {
        console.error('Error cancelling appointment:', error);
        toast.error(error || 'Failed to cancel appointment');
      }
    },
    
    getStatusColor(status) {
      const colors = {
        booked: 'bg-primary fw-semibold',
        completed: 'bg-success bg-opacity-10 text-success fw-semibold',
        cancelled: 'bg-danger bg-opacity-10 text-danger fw-semibold',
        upcoming: 'bg-warning bg-opacity-10 text-warning fw-semibold'
      };
      return colors[status] || 'bg-secondary bg-opacity-10 text-secondary fw-semibold';
    },
    
    getPaymentColor(payment) {
      const colors = {
        paid: 'bg-success bg-opacity-10 text-success',
        pending: 'bg-warning bg-opacity-10 text-warning',
        refunded: 'bg-primary bg-opacity-10 text-primary'
      };
      return colors[payment] || 'bg-secondary bg-opacity-10 text-secondary';
    },
    
    formatDate(date) {
      if (!date) return '';
      const d = new Date(date);
      return d.toLocaleDateString('en-US', { 
        weekday: 'long', 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
      });
    },
    
    formatAppointmentDate(dateString) {
      if (!dateString) return 'N/A';
      try {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
          year: 'numeric',
          month: 'long',
          day: 'numeric',
          weekday: 'long'
        });
      } catch (error) {
        return dateString;
      }
    },
    
    formatAppointmentTime(timeString) {
      if (!timeString) return 'N/A';
      try {
        // Handle both HH:MM and ISO format
        let time = timeString;
        if (time.includes('T')) {
          const timeMatch = time.match(/T(\d{2}):(\d{2})/);
          if (timeMatch) {
            time = `${timeMatch[1]}:${timeMatch[2]}`;
          }
        }
        
        // Convert to 12-hour format
        const [hours, minutes] = time.split(':');
        const hour = parseInt(hours, 10);
        const ampm = hour >= 12 ? 'PM' : 'AM';
        const displayHour = hour % 12 || 12;
        return `${displayHour}:${minutes} ${ampm}`;
      } catch (error) {
        return timeString;
      }
    },
    
    async viewAppointment(appointmentId) {
      this.isLoadingAppointment = true;
      this.showViewModal = true;
      this.selectedAppointment = null;
      
      try {
        const response = await api.get(`/appointments/${appointmentId}`);
        this.selectedAppointment = {
          ...response.data,
          appointment_type: 'Checkup', // Default since not stored
          preferred_mode: 'In-person' // Default since not stored
        };
      } catch (error) {
        console.error('Error fetching appointment details:', error);
        toast.error('Failed to load appointment details');
        this.closeViewModal();
      } finally {
        this.isLoadingAppointment = false;
      }
    },
    
    closeViewModal() {
      this.showViewModal = false;
      this.selectedAppointment = null;
      this.isLoadingAppointment = false;
    },
    closeSidebar() {
      this.sidebarOpen = false;
    }
  },
  
  created() {
    this.fetchAppointments();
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

/* Custom scrollbar for the dialog */
::-webkit-scrollbar {
  width: 8px;
}

::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb {
  background: #888;
  border-radius: 4px;
}

::-webkit-scrollbar-thumb:hover {
  background: #555;
}

/* Animation for the dialog */
.dialog-enter-active,
.dialog-leave-active {
  transition: opacity 0.3s, transform 0.3s;
}

.dialog-enter-from,
.dialog-leave-to {
  opacity: 0;
  transform: scale(0.95);
}

/* Hover effects for Bootstrap replacement */
.table-row-hover:hover {
  background-color: #f8f9fa !important;
}

.btn-primary-hover:hover {
  background-color: #0a58ca !important;
}

.card-hover:hover {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}

.time-slot-hover:hover {
  background-color: #f8f9fa !important;
}

.close-btn-hover:hover {
  background-color: #6c757d !important;
}
</style>