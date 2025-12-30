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
    
    <main class="flex-fill ms-md-64 p-3 p-md-4 pt-5 pt-md-3">
      <!-- Header -->
      <div class="d-flex align-items-center justify-content-between mb-4">
        <div>
          <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Hello {{ doctorName }}!</h1>
          <p class="text-secondary mt-1 mb-0">Here's what's happening with your patients today</p>
        </div>
        <div class="d-flex align-items-center gap-3">
          <!-- Search Bar -->
          <div class="d-none d-md-flex position-relative">
            <span class="position-absolute start-0 top-50 translate-middle-y ms-3 text-secondary">🔍</span>
            <input
              type="text"
              placeholder="Search anything..."
              class="form-control ps-5 pe-3"
              style="width: 16rem;"
              v-model="searchQuery"
            />
          </div>
          <button
            @click="handleLogout"
            class="d-flex align-items-center gap-2 px-3 py-2 bg-primary text-white border-0 rounded-2 shadow-sm"
          >
            <span>🚪</span>
            <span class="d-none d-sm-inline">Logout</span>
          </button>
        </div>
      </div>

      <!-- Stats Grid -->
    
      <div class="row g-3 mb-4 align-items-stretch">
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Total Consultations"
            :value="formatNumber(stats.totalConsultations)"
            icon="📊"
            variant="primary"
            :trend="stats.consultationChangePercent >= 0 ? 'up' : 'down'"
            :trendValue="`${Math.abs(stats.consultationChangePercent)}% from last month`"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Upcoming Patients"
            :value="stats.upcomingPatients"
            icon="👥"
            variant="primary"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Completed Today"
            :value="stats.completedToday"
            icon="✅"
            variant="primary"
            :trend="stats.completedChange >= 0 ? 'up' : 'down'"
            :trendValue="stats.completedChange >= 0 ? `${stats.completedChange} more than yesterday` : `${Math.abs(stats.completedChange)} less than yesterday`"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Average Rating"
            value="4.8"
            icon="⭐"
            variant="primary"
          />
        </div>
      </div>

      <!-- Profile & Activity -->
      <div class="row g-3 mb-4 align-items-stretch">
        <!-- Doctor Profile Card -->
        <div class="col-lg-6">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100">
            <div class="p-4">
              <div class="text-center">
                <div
                  class="rounded-circle border border-primary overflow-hidden bg-light mx-auto mb-3 d-flex align-items-center justify-content-center"
                  style="width: 6rem; height: 6rem;"
                >
                  <img 
                    v-if="profilePhoto"
                    :src="profilePhoto" 
                    :alt="doctorName"
                    @error="handleImageError"
                    class="w-100 h-100 object-fit-cover"
                  />
                  <span v-else class="text-primary fs-4">{{ doctorName.charAt(0) }}</span>
                </div>
                <h3 class="fs-5 fw-bold text-dark mb-0">{{ doctorName }}</h3>
                <p class="small text-secondary mt-1 mb-0">{{ doctorSpecialty }} - {{ hospitalName }}</p>
                
                <!-- Appointments Limit -->
                <div class="mt-4 text-start">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <span class="small fw-medium text-dark">150 People Appointments Limit</span>
                    <span class="small fw-bold text-primary">{{ appointmentLimit.current }}/{{ appointmentLimit.max }}</span>
                  </div>
                  <div class="w-100 bg-light rounded-pill" style="height: 0.5rem;">
                    <div 
                      class="bg-primary rounded-pill"
                      style="height: 0.5rem;"
                      :style="{ width: `${(appointmentLimit.current / appointmentLimit.max) * 100}%` }"
                    ></div>
                  </div>
                </div>

                <!-- Stats -->
                <div class="row g-3 mt-4 text-start">
                  <div class="col-6">
                    <p class="fs-3 fw-bold text-dark mb-0">{{ stats.totalConsultations }}</p>
                    <p class="small text-secondary mb-0">Appointments</p>
                  </div>
                  <div class="col-6">
                    <p class="fs-3 fw-bold text-dark mb-0">{{ stats.totalPatients }}</p>
                    <p class="small text-secondary mb-0">Total Patients</p>
                  </div>
                  <div class="col-6">
                    <p class="fs-3 fw-bold text-dark mb-0">{{ stats.totalConsultations }}</p>
                    <p class="small text-secondary mb-0">Consultations</p>
                  </div>
                  <div class="col-6">
                    <p class="fs-3 fw-bold text-dark mb-0">{{ stats.returnPatients }}</p>
                    <p class="small text-secondary mb-0">Return Patients</p>
                  </div>
                </div>

                <!-- Action Buttons -->
                <div class="d-flex gap-2 mt-4">
                  <button class="flex-fill bg-primary text-white border-0 px-3 py-2 rounded-2 small d-flex align-items-center justify-content-center gap-2">
                    <span>📞</span>
                    <span>{{ missedCalls }} Missed Call</span>
                  </button>
                  <button class="flex-fill bg-info bg-opacity-10 text-info border border-info px-3 py-2 rounded-2 small d-flex align-items-center justify-content-center gap-2">
                    <span>✉️</span>
                    <span>{{ newMessages }} New Message</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Activity Graph -->
        <div class="col-lg-6">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100">
            <div class="border-bottom p-4 d-flex align-items-center justify-content-between">
              <h2 class="fs-5 fw-bold mb-0">Activity</h2>
              <select class="form-select form-select-sm" style="width: auto;">
                <option>This Year</option>
                <option>Last Year</option>
                <option>Last 6 Months</option>
              </select>
            </div>
            <div class="p-4">
              <div v-if="activityData.length === 0" class="d-flex align-items-center justify-content-center text-secondary" style="height: 16rem;">
                <p class="mb-0">No activity data available</p>
              </div>
              <div v-else class="d-flex align-items-end justify-content-between gap-2" style="height: 16rem;">
                <div 
                  v-for="(month, index) in activityData" 
                  :key="index"
                  class="flex-fill d-flex flex-column align-items-center gap-2"
                >
                  <div class="w-100 d-flex flex-column align-items-center gap-1" style="height: 200px;">
                    <div 
                      class="w-100 rounded-top bg-primary"
                      :style="{ height: `${getBarHeight(month.consultations, 'consultations')}%`, minHeight: '4px' }"
                      :title="`Consultations: ${month.consultations}`"
                    ></div>
                    <div 
                      class="w-100 rounded-top bg-primary opacity-60"
                      :style="{ height: `${getBarHeight(month.patients, 'patients')}%`, minHeight: '4px' }"
                      :title="`Patients: ${month.patients}`"
                    ></div>
                  </div>
                  <span class="small text-secondary">{{ month.month }}</span>
                </div>
              </div>
              <div class="d-flex align-items-center justify-content-center gap-4 mt-3">
                <div class="d-flex align-items-center gap-2">
                  <div class="rounded bg-primary" style="width: 0.75rem; height: 0.75rem;"></div>
                  <span class="small text-secondary">Consultations</span>
                </div>
                <div class="d-flex align-items-center gap-2">
                  <div class="rounded bg-primary opacity-60" style="width: 0.75rem; height: 0.75rem;"></div>
                  <span class="small text-secondary">Patients</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="row g-3 mb-4 align-items-stretch">
        <!-- Appointment Request -->
        <div class="col-lg-4">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4 d-flex align-items-center justify-content-between">
              <h2 class="fs-5 fw-bold mb-0">Appointment Request</h2>
              <a href="/doctor/appointments" class="small text-primary text-decoration-none">See All</a>
            </div>
            <div class="p-4" style="max-height: 400px; overflow-y: auto;">
              <div v-if="appointmentRequests.length === 0" class="text-center py-5 text-secondary">
                <p class="mb-0">No appointment requests</p>
              </div>
              <div v-else>
                <div 
                  v-for="request in appointmentRequests" 
                  :key="request.id"
                  class="d-flex align-items-center justify-content-between p-3 rounded-2 border mb-3"
                >
                  <div class="d-flex align-items-center gap-3 flex-fill">
                    <div
                      class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center"
                      style="width: 3rem; height: 3rem;"
                    >
                      <img 
                        :src="`https://i.pravatar.cc/150?img=${request.id}`" 
                        :alt="request.patient"
                        @error="handleImageError"
                        class="w-100 h-100 object-fit-cover"
                      />
                      <span class="text-primary fw-semibold">{{ request.patient.charAt(0) }}</span>
                    </div>
                    <div class="flex-fill" style="min-width: 0;">
                      <h4 class="fw-semibold small text-dark text-truncate mb-0">{{ request.patient }}</h4>
                      <p class="small text-secondary mb-0">{{ request.date }} at {{ request.time }}</p>
                      <p v-if="getPatientAppointmentCount(request.patient) > 1" class="small text-primary mt-1 mb-0">
                        {{ getPatientAppointmentCount(request.patient) }} appointments
                      </p>
                    </div>
                  </div>
                  <div class="d-flex gap-2 align-items-center">
                    <span v-if="request.status === 'rejected'" class="px-3 py-1 rounded-2 small bg-danger bg-opacity-10 text-danger border border-danger fw-semibold">
                      Rejected
                    </span>
                    <template v-else>
                      <button
                        @click="acceptAppointment(request.id)"
                        class="bg-primary text-white border-0 px-3 py-1 rounded-2 small"
                      >
                        Accept
                      </button>
                      <button
                        @click="rejectAppointment(request.id)"
                        class="bg-danger bg-opacity-10 text-danger border border-danger px-3 py-1 rounded-2 small"
                      >
                        ✕
                      </button>
                    </template>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Upcoming Appointments -->
        <div class="col-lg-3">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100">
            <div class="border-bottom p-4 d-flex align-items-center justify-content-between">
              <h2 class="fs-5 fw-bold mb-0">Appointment</h2>
              <select 
                v-model="selectedPeriod" 
                @change="filterAppointments"
                class="form-select form-select-sm"
                style="width: auto;"
              >
                <option value="today">Today</option>
                <option value="tomorrow">Tomorrow</option>
                <option value="this_week">This Week</option>
                <option value="completed">Completed</option>
              </select>
            </div>
            <div class="p-4" style="max-height: 400px; overflow-y: auto;">
              <div v-if="filteredAppointments.length === 0" class="text-center py-5 text-secondary">
                <p class="mb-0">No appointments for {{ getPeriodLabel(selectedPeriod) }}</p>
              </div>
              <div v-else>
                <div 
                  v-for="apt in filteredAppointments" 
                  :key="apt.id"
                  class="d-flex align-items-center gap-3 p-3 rounded-2 border mb-3"
                >
                  <div
                    class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center flex-shrink-0"
                    style="width: 2.5rem; height: 2.5rem;"
                  >
                    <img 
                      :src="`https://i.pravatar.cc/150?img=${apt.id}`" 
                      :alt="apt.patient_name"
                      @error="handleImageError"
                      class="w-100 h-100 object-fit-cover"
                    />
                    <span class="text-primary fw-semibold small">{{ apt.patient_name?.charAt(0) || 'P' }}</span>
                  </div>
                  <div class="flex-fill" style="min-width: 0;">
                    <h4 class="fw-semibold small text-dark text-truncate mb-0">{{ apt.patient_name }}</h4>
                    <p class="small text-secondary mb-0">{{ apt.reason || 'Consultation' }}</p>
                    <p class="small text-secondary mt-1 mb-0">{{ formatDate(apt.appointment_date) }}</p>
                  </div>
                  <div class="text-end flex-shrink-0">
                    <p class="small fw-bold text-dark mb-0">{{ formatTime(apt.appointment_time) }}</p>
                    <span v-if="apt.status === 'completed'" class="small text-success">Finished</span>
                    <span v-else-if="apt.status === 'booked' || apt.status === 'scheduled'" class="small text-primary">Scheduled</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <!-- Recent Patients -->
        <div class="col-lg-5">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">Recent Patients</h2>
            </div>
            <div class="p-4">
              <div v-if="recentPatients.length === 0" class="text-center py-5 text-secondary">
                <p class="mb-0">No patients yet</p>
              </div>
              <div v-else>
                <table class="table table-sm mb-0">
                  <thead>
                    <tr>
                      <th class="text-start">Name</th>
                      <th class="text-start">Gender</th>
                      <th class="text-start">Disease</th>
                      <th class="text-start">Appointments</th>
                      <th class="text-start">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr 
                      v-for="patient in recentPatients" 
                      :key="patient.id"
                      class="table-row-hover"
                    >
                      <td class="fw-medium text-dark">{{ patient.name }}</td>
                      <td class="text-secondary">{{ patient.gender }}</td>
                      <td class="text-secondary">{{ patient.disease }}</td>
                  <td class="small text-secondary">
                    {{ patient.appointment_count || 1 }}
                    {{ patient.appointment_count === 1 ? 'appointment' : 'appointments' }}
                  </td>
                      <td>
                        <span class="px-2 py-1 small rounded-2 bg-success bg-opacity-10 text-success border border-success">
                          {{ patient.status }}
                        </span>
                      </td>
                    </tr>
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Availability Section -->
      <div class="border-0 shadow-sm rounded-3 bg-white mb-4">
        <div class="border-bottom p-4 d-flex align-items-center justify-content-between">
          <div>
            <h2 class="fs-5 fw-bold mb-0">My Availability (Next 7 Days)</h2>
            <p class="small text-secondary mt-1 mb-0">Set your availability for the upcoming week</p>
          </div>
          <button
            @click="showAvailabilityModal = true"
            class="px-3 py-2 bg-primary text-white border-0 rounded-2 small btn-primary-hover"
          >
            + Set Availability
          </button>
        </div>
        <div class="p-4">
          <div class="d-flex flex-nowrap gap-2 overflow-auto pb-1">
            <div 
              v-for="(day, index) in availability" 
              :key="index"
              class="flex-shrink-0"
              style="width: 140px;"
            >
              <div 
                class="border rounded-2 p-2 availability-card-hover h-100"
                :class="day.is_available ? 'bg-success bg-opacity-10 border-success' : 'bg-light'"
              >
                <div class="text-center">
                  <p class="small fw-semibold text-dark mb-1">{{ formatDayName(day.day_of_week) }}</p>
                  <p class="small text-secondary mb-3">{{ formatDateShort(day.date) }}</p>

                  <div v-if="day.is_available && day.time_from && day.time_to">
                    <p class="small fw-medium text-success mb-1">
                      {{ formatTime(day.time_from) }} - {{ formatTime(day.time_to) }}
                    </p>
                    <span class="d-inline-block px-2 py-1 small bg-success bg-opacity-10 text-success rounded-pill">
                      Available
                    </span>
                  </div>
                  <div v-else>
                    <p class="small text-secondary mb-1">Not Available</p>
                    <span class="d-inline-block px-2 py-1 small bg-light text-secondary rounded-pill">
                      Unavailable
                    </span>
                  </div>

                  <button
                    @click="editAvailability(day)"
                    class="mt-2 small text-primary border-0 bg-transparent"
                  >
                    Edit
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Incomes Section -->
      <div class="border-0 shadow-sm rounded-3 bg-white">
        <div class="border-bottom p-4 d-flex align-items-center justify-content-between">
          <div>
            <h2 class="fs-5 fw-bold">Incomes</h2>
            <p class="fs-3 fw-bold text-primary mt-2 mb-0">${{ totalIncome.toLocaleString() }} Total Incomes</p>
          </div>
          <div class="d-flex align-items-center gap-3">
            <span class="text-success fw-semibold">+$80k</span>
            <select class="form-select" style="width: auto;">
              <option>February</option>
              <option>January</option>
              <option>December</option>
            </select>
          </div>
        </div>
      </div>
    </main>

    <!-- Availability Modal -->
    <div v-if="showAvailabilityModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-4" style="z-index: 1050;" @click.self="closeAvailabilityModal">
      <div class="bg-white rounded-3 shadow-lg w-100 border" style="max-width: 28rem;">
        <div class="p-4 border-bottom">
          <div class="d-flex align-items-center justify-content-between">
            <h3 class="fs-5 fw-bold">Set Availability</h3>
            <button @click="closeAvailabilityModal" class="text-secondary close-btn-hover border-0 bg-transparent">
              ✕
            </button>
          </div>
        </div>
        <form @submit.prevent="saveAvailability" class="p-4 d-flex flex-column gap-4">
          <div>
            <label class="d-block small fw-medium mb-2">Date</label>
            <input
              v-model="availabilityForm.date"
              type="date"
              required
              :min="minDate"
              class="form-control"
            />
          </div>
          <div class="row g-3">
            <div class="col-6">
              <label class="d-block small fw-medium mb-2">From</label>
              <input
                v-model="availabilityForm.time_from"
                type="time"
                required
                class="form-control"
              />
            </div>
            <div class="col-6">
              <label class="d-block small fw-medium mb-2">To</label>
              <input
                v-model="availabilityForm.time_to"
                type="time"
                required
                class="form-control"
              />
            </div>
          </div>
          <div class="d-flex align-items-center gap-2">
            <input
              v-model="availabilityForm.is_available"
              type="checkbox"
              id="is_available"
              class="form-check-input"
            />
            <label for="is_available" class="small">Available on this day</label>
          </div>
          <div v-if="availabilityError" class="bg-danger bg-opacity-10 border border-danger text-danger px-3 py-2 rounded-2 small">
            {{ availabilityError }}
          </div>
          <div v-if="availabilitySuccess" class="bg-success bg-opacity-10 border border-success text-success px-3 py-2 rounded-2 small">
            {{ availabilitySuccess }}
          </div>
          <div class="d-flex gap-3 pt-2">
            <button
              type="button"
              @click="closeAvailabilityModal"
              class="flex-fill px-4 py-2 border border-secondary rounded-3 btn-secondary-hover"
            >
              Cancel
            </button>
            <button
              type="submit"
              :disabled="isSavingAvailability"
              class="flex-fill px-4 py-2 bg-primary text-white border-0 rounded-3 btn-primary-hover"
              :style="{ opacity: isSavingAvailability ? 0.5 : 1 }"
            >
              {{ isSavingAvailability ? 'Saving...' : 'Save Availability' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Patient Profile Modal -->
    <div v-if="showPatientProfileModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center" style="z-index: 1050;" @click.self="closePatientProfileModal">
      <div class="bg-white rounded-3 shadow-lg w-100 mx-4 p-4" style="max-width: 42rem; max-height: 90vh; overflow-y: auto;" @click.stop>
        <div class="d-flex align-items-center justify-content-between mb-4">
          <h2 class="fs-3 fw-bold">Patient Profile</h2>
          <button
            @click="closePatientProfileModal"
            class="text-secondary close-btn-hover fs-3 border-0 bg-transparent"
          >
            ✕
          </button>
        </div>
        
        <div v-if="selectedPatientProfile" class="d-flex flex-column gap-4">
          <!-- Patient Info -->
          <div class="border-bottom pb-4">
            <div class="d-flex align-items-center gap-4 mb-4">
              <div class="rounded-circle border border-primary border-opacity-20 overflow-hidden bg-light d-flex align-items-center justify-content-center" style="width: 4rem; height: 4rem;">
                <span class="fs-3 text-primary fw-semibold">{{ selectedPatientProfile.patient_name?.charAt(0) || 'P' }}</span>
              </div>
              <div>
                <h3 class="fs-4 fw-bold">{{ selectedPatientProfile.patient_name }}</h3>
                <p class="small text-secondary">Patient ID: {{ selectedPatientProfile.patient_id }}</p>
              </div>
            </div>
            
            <div class="row g-3 mt-3">
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Gender</p>
                <p class="fw-medium mb-0">{{ selectedPatientProfile.patient_gender || 'Not specified' }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Phone</p>
                <p class="fw-medium mb-0">{{ selectedPatientProfile.patient_phone || 'Not available' }}</p>
              </div>
              <div v-if="selectedPatientProfile.patient_email" class="col-12">
                <p class="small text-secondary mb-1">Email</p>
                <p class="fw-medium mb-0">{{ selectedPatientProfile.patient_email }}</p>
              </div>
            </div>
          </div>
          
          <!-- Appointment Details -->
          <div class="border-bottom pb-4">
            <h4 class="fs-5 fw-bold mb-4">Appointment Details</h4>
            <div class="row g-3">
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Date</p>
                <p class="fw-medium mb-0">{{ formatDate(selectedPatientProfile.appointment_date) }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Time</p>
                <p class="fw-medium mb-0">{{ formatTime(selectedPatientProfile.appointment_time) }}</p>
              </div>
              <div class="col-12">
                <p class="small text-secondary mb-1">Reason / Disease</p>
                <p class="fw-medium mb-0">{{ selectedPatientProfile.reason || 'General Consultation' }}</p>
              </div>
              <div class="col-md-6">
                <p class="small text-secondary mb-1">Status</p>
                <span class="d-inline-block px-3 py-1 rounded-2 small fw-medium bg-success bg-opacity-10 text-success border border-success">
                  {{ selectedPatientProfile.status || 'Accepted' }}
                </span>
              </div>
            </div>
          </div>
          
          <!-- Action Buttons -->
          <div class="d-flex gap-3">
            <button
              @click="closePatientProfileModal"
              class="flex-fill bg-primary text-white border-0 py-2 rounded-3 btn-primary-hover"
            >
              Close
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import Sidebar from './sidebar.vue'
import StatsCard from './statscard.vue'
import api from '../services/api'

export default {
  name: 'DoctorDashboard',
  components: {
    Sidebar,
    StatsCard
  },
  data() {
    return {
      sidebarOpen: false,
      searchQuery: '',
      selectedPeriod: 'today',
      allAppointments: [],
      completedAppointments: [],
      availability: [],
      showAvailabilityModal: false,
      isSavingAvailability: false,
      availabilityError: '',
      availabilitySuccess: '',
      availabilityForm: {
        date: '',
        time_from: '',
        time_to: '',
        is_available: true
      },
      stats: {
        totalConsultations: 0,
        consultationChangePercent: 0,
        upcomingPatients: 0,
        completedToday: 0,
        completedChange: 0,
        totalPatients: 0,
        returnPatients: 0
      },
      appointmentLimit: {
        current: 190,
        max: 300
      },
      missedCalls: 18,
      newMessages: 9,
      doctorName: 'Dr. Sarah Smith',
      doctorSpecialty: 'Cardiologist',
      hospitalName: 'Texas Hospital',
      profilePhoto: null,
      totalIncome: 2857.15,
      activityData: [],
      appointmentRequests: [],
      recentPatients: [],
      patientAppointmentCounts: [],
      showPatientProfileModal: false,
      selectedPatientProfile: null,
      showPatientProfileModal: false,
      selectedPatientProfile: null,
      isLoadingAction: false,
      appointmentCheckInterval: null,
      lastAppointmentCheck: null,
      appointmentCheckInterval: null,
      lastAppointmentCheck: null
    }
  },
  computed: {
    filteredAppointments() {
      // If "Completed" is selected, return completed appointments
      if (this.selectedPeriod === 'completed') {
        return this.completedAppointments.sort((a, b) => {
          // Sort by date descending (most recent first), then by time
          const dateA = new Date(a.appointment_date)
          const dateB = new Date(b.appointment_date)
          if (dateA.getTime() !== dateB.getTime()) {
            return dateB - dateA  // Descending order for completed
          }
          const timeA = a.appointment_time || '00:00:00'
          const timeB = b.appointment_time || '00:00:00'
          return timeB.localeCompare(timeA)  // Descending order for time
        })
      }
      
      // Combine allAppointments with upcoming appointments from dashboard
      const allUpcoming = [...this.allAppointments]
      
      // Add upcoming appointments from dashboard data if not already in allAppointments
      if (this.appointmentRequests && this.appointmentRequests.length > 0) {
        this.appointmentRequests.forEach(req => {
          // Check if this appointment is already in allAppointments
          const exists = allUpcoming.some(apt => apt.id === req.id)
          if (!exists && req.date_iso) {
            // Use the original ISO date and time
            allUpcoming.push({
              id: req.id,
              patient_name: req.patient,
              appointment_date: req.date_iso,
              appointment_time: req.time_iso || req.time,
              status: req.status || 'booked',
              reason: req.reason || 'Consultation'
            })
          }
        })
      }

      if (allUpcoming.length === 0) {
        return []
      }

      const today = new Date()
      today.setHours(0, 0, 0, 0)
      
      const tomorrow = new Date(today)
      tomorrow.setDate(tomorrow.getDate() + 1)
      
      const weekStart = new Date(today)
      weekStart.setDate(today.getDate() - today.getDay()) // Start of week (Sunday)
      
      const weekEnd = new Date(weekStart)
      weekEnd.setDate(weekStart.getDate() + 6) // End of week (Saturday)
      weekEnd.setHours(23, 59, 59, 999)

      return allUpcoming.filter(apt => {
        if (!apt.appointment_date) return false
        
        const aptDate = new Date(apt.appointment_date)
        aptDate.setHours(0, 0, 0, 0)
        
        // Only show upcoming appointments (not completed or cancelled)
        if (apt.status === 'completed' || apt.status === 'cancelled') {
          return false
        }

        switch (this.selectedPeriod) {
          case 'today':
            return aptDate.getTime() === today.getTime()
          case 'tomorrow':
            return aptDate.getTime() === tomorrow.getTime()
          case 'this_week':
            return aptDate >= weekStart && aptDate <= weekEnd
          default:
            return true
        }
      }).sort((a, b) => {
        // Sort by date first, then by time
        const dateA = new Date(a.appointment_date)
        const dateB = new Date(b.appointment_date)
        if (dateA.getTime() !== dateB.getTime()) {
          return dateA - dateB
        }
        const timeA = a.appointment_time || '00:00:00'
        const timeB = b.appointment_time || '00:00:00'
        return timeA.localeCompare(timeB)
      })
    },
    userRole() {
      return this.$store.getters.userRole || 'doctor'
    },
    userName() {
      return this.$store.getters.currentUser?.name || 'Dr. Sarah Smith'
    },
    minDate() {
      const today = new Date()
      return today.toISOString().split('T')[0]
    }
  },
  mounted() {
    this.loadDashboardData()
    this.loadAppointments()
    this.loadCompletedAppointments()
    this.loadAvailability()
    this.loadDoctorProfile()
    // Set doctor name from store
    const user = this.$store.getters.currentUser
    if (user?.name) {
      this.doctorName = user.name.startsWith('Dr.') ? user.name : `Dr. ${user.name}`
    }
    
    // Listen for appointment completion events
    window.addEventListener('appointmentCompleted', this.handleAppointmentCompleted)
    
    // Listen for profile photo updates
    window.addEventListener('profilePhotoUpdated', this.handleProfilePhotoUpdate)
    
    // Check for appointment completion in localStorage (from appointments page)
    this.checkForAppointmentCompletion()
    
    // Set up interval to check for appointment completions
    this.appointmentCheckInterval = setInterval(() => {
      this.checkForAppointmentCompletion()
    }, 2000) // Check every 2 seconds
  },
  beforeDestroy() {
    // Clean up event listeners and intervals
    window.removeEventListener('appointmentCompleted', this.handleAppointmentCompleted)
    window.removeEventListener('profilePhotoUpdated', this.handleProfilePhotoUpdate)
    if (this.appointmentCheckInterval) {
      clearInterval(this.appointmentCheckInterval)
    }
  },
  methods: {
    async loadDashboardData() {
      try {
        const response = await api.get('/doctor/dashboard')
        if (response.data) {
          // Update statistics
          this.stats.totalConsultations = response.data.total_consultations || 0
          this.stats.consultationChangePercent = response.data.consultation_change_percent || 0
          this.stats.upcomingPatients = response.data.upcoming_patients || 0
          this.stats.completedToday = response.data.completed_today || 0
          this.stats.completedChange = response.data.completed_change || 0
          this.stats.totalPatients = response.data.total_patients || 0
          this.stats.returnPatients = response.data.return_patients || 0
          
          // Update doctor info
          this.doctorName = response.data.doctor_name || this.userName
          if (response.data.doctor_specialization) {
            this.doctorSpecialty = response.data.doctor_specialization
          }
          
          // Update activity graph data
          if (response.data.activity_data && response.data.activity_data.length > 0) {
            this.activityData = response.data.activity_data
          }
          
          // Update appointment requests (all booked/pending appointments)
          if (response.data.appointment_requests) {
            this.appointmentRequests = response.data.appointment_requests
              .filter(apt => apt.status === 'booked' || apt.status === 'pending' || apt.status === 'scheduled')
              .map(apt => ({
                id: apt.id,
                patient: apt.patient_name,
                patient_id: apt.patient_id,
                date: this.formatDateShort(apt.appointment_date),
                date_iso: apt.appointment_date, // Keep original ISO date for filtering
                time: this.formatTime(apt.appointment_time),
                time_iso: apt.appointment_time, // Keep original time for filtering
                status: apt.status,
                reason: apt.reason
              }))
          } else if (response.data.upcoming_appointments) {
            // Fallback to upcoming_appointments if appointment_requests not available
            this.appointmentRequests = response.data.upcoming_appointments
              .filter(apt => apt.status === 'booked' || apt.status === 'pending')
              .map(apt => ({
                id: apt.id,
                patient: apt.patient_name,
                patient_id: apt.patient_id,
                date: this.formatDateShort(apt.appointment_date),
                date_iso: apt.appointment_date,
                time: this.formatTime(apt.appointment_time),
                time_iso: apt.appointment_time,
                status: apt.status,
                reason: apt.reason
              }))
          }
          
          // Update recent patients
          if (response.data.recent_patients) {
            this.recentPatients = response.data.recent_patients
          }
          
          // Update patient appointment counts
          if (response.data.patient_appointment_counts) {
            this.patientAppointmentCounts = response.data.patient_appointment_counts
          }
        }
      } catch (error) {
        console.error('Failed to load dashboard data:', error)
      }
    },
    formatNumber(num) {
      return new Intl.NumberFormat('en-US').format(num)
    },
    async loadAppointments() {
      try {
        const response = await api.get('/doctor/appointments')
        if (response.data && Array.isArray(response.data)) {
          // Map the response to include all necessary fields
          this.allAppointments = response.data.map(apt => ({
            id: apt.id,
            patient_id: apt.patient_id,
            patient_name: apt.patient_name,
            appointment_date: apt.appointment_date,
            appointment_time: apt.appointment_time,
            status: apt.status,
            reason: apt.reason || 'Consultation'
          }))
        } else {
          this.allAppointments = []
        }
      } catch (error) {
        console.error('Failed to load appointments:', error)
        // Set empty array to prevent errors, but allow page to render
        this.allAppointments = []
      }
    },
    async loadCompletedAppointments() {
      try {
        const response = await api.get('/doctor/documents')
        if (response.data && Array.isArray(response.data)) {
          // Map the response to include all necessary fields
          // The documents endpoint returns 'date' and 'time' fields
          this.completedAppointments = response.data.map(apt => {
            // Convert time from "HH:MM AM/PM" to "HH:MM" format if needed
            let timeStr = apt.time
            if (timeStr && timeStr.includes(' ')) {
              // Convert "2:30 PM" to "14:30" format
              const [timePart, period] = timeStr.split(' ')
              const [hours, minutes] = timePart.split(':')
              let hour24 = parseInt(hours)
              if (period === 'PM' && hour24 !== 12) hour24 += 12
              if (period === 'AM' && hour24 === 12) hour24 = 0
              timeStr = `${hour24.toString().padStart(2, '0')}:${minutes}`
            }
            
            return {
              id: apt.id || apt.appointment_id,
              patient_id: apt.patient_id,
              patient_name: apt.patient_name,
              appointment_date: apt.date || apt.appointment_date,
              appointment_time: timeStr || apt.time || apt.appointment_time,
              status: 'completed',
              reason: apt.reason || 'Consultation'
            }
          })
        } else {
          this.completedAppointments = []
        }
      } catch (error) {
        console.error('Failed to load completed appointments:', error)
        // Set empty array to prevent errors, but allow page to render
        this.completedAppointments = []
      }
    },
    formatDate(dateString) {
      if (!dateString) return ''
      try {
        const date = new Date(dateString)
        return date.toLocaleDateString('en-US', { 
          year: 'numeric', 
          month: 'short', 
          day: 'numeric' 
        })
      } catch (error) {
        return dateString
      }
    },
    filterAppointments() {
      // This is handled by the computed property filteredAppointments
      // The @change event triggers reactivity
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
        console.error('Error formatting time:', error)
        return timeString
      }
    },
    getPeriodLabel(period) {
      const labels = {
        'today': 'Today',
        'tomorrow': 'Tomorrow',
        'this_week': 'This Week',
        'completed': 'Completed'
      }
      return labels[period] || period
    },
    async loadAvailability() {
      try {
        const response = await api.get('/doctor/availability')
        if (response.data && Array.isArray(response.data)) {
          this.availability = response.data
        } else {
          this.availability = []
        }
      } catch (error) {
        console.error('Failed to load availability:', error)
        this.availability = []
      }
    },
    editAvailability(day) {
      this.availabilityForm = {
        date: day.date,
        time_from: day.time_from ? day.time_from.substring(0, 5) : '09:00',
        time_to: day.time_to ? day.time_to.substring(0, 5) : '17:00',
        is_available: day.is_available
      }
      this.showAvailabilityModal = true
      this.availabilityError = ''
      this.availabilitySuccess = ''
    },
    closeAvailabilityModal() {
      this.showAvailabilityModal = false
      this.availabilityForm = {
        date: '',
        time_from: '',
        time_to: '',
        is_available: true
      }
      this.availabilityError = ''
      this.availabilitySuccess = ''
    },
    async saveAvailability() {
      this.isSavingAvailability = true
      this.availabilityError = ''
      this.availabilitySuccess = ''
      
      try {
        // Get day of week from date
        const dateObj = new Date(this.availabilityForm.date)
        const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        const dayOfWeek = days[dateObj.getDay()]
        
        const payload = {
          date: this.availabilityForm.date,
          day_of_week: dayOfWeek,
          time_from: this.availabilityForm.time_from,
          time_to: this.availabilityForm.time_to,
          is_available: this.availabilityForm.is_available
        }
        
        const response = await api.post('/doctor/availability', payload)
        this.availabilitySuccess = 'Availability saved successfully!'
        
        // Reload availability
        await this.loadAvailability()
        
        // Close modal after a short delay
        setTimeout(() => {
          this.closeAvailabilityModal()
        }, 1500)
      } catch (error) {
        console.error('Error saving availability:', error)
        this.availabilityError = error.response?.data?.error || 'Failed to save availability. Please try again.'
      } finally {
        this.isSavingAvailability = false
      }
    },
    formatDayName(dayName) {
      if (!dayName) return ''
      // Return short day name (e.g., "Mon" instead of "Monday")
      const dayMap = {
        'Monday': 'Mon',
        'Tuesday': 'Tue',
        'Wednesday': 'Wed',
        'Thursday': 'Thu',
        'Friday': 'Fri',
        'Saturday': 'Sat',
        'Sunday': 'Sun'
      }
      return dayMap[dayName] || dayName.substring(0, 3)
    },
    formatDateShort(dateString) {
      if (!dateString) return ''
      try {
        const date = new Date(dateString)
        const month = date.toLocaleDateString('en-US', { month: 'short' })
        const day = date.getDate()
        return `${month} ${day}`
      } catch (error) {
        return dateString
      }
    },
    async acceptAppointment(id) {
      if (this.isLoadingAction) return
      this.isLoadingAction = true
      try {
        const response = await api.put(`/doctor/appointments/${id}/accept`)
        if (response.data && response.data.appointment) {
          // Show patient profile modal with appointment details
          this.selectedPatientProfile = response.data.appointment
          this.showPatientProfileModal = true
          
          // Update the appointment request status
          const request = this.appointmentRequests.find(r => r.id === id)
          if (request) {
            request.status = 'booked'
          }
          
          // Refresh dashboard data
          this.loadDashboardData()
        }
      } catch (error) {
        console.error('Failed to accept appointment:', error)
        alert('Failed to accept appointment. Please try again.')
      } finally {
        this.isLoadingAction = false
      }
    },
    async rejectAppointment(id) {
      if (this.isLoadingAction) return
      if (!confirm('Are you sure you want to reject this appointment?')) {
        return
      }
      this.isLoadingAction = true
      try {
        const response = await api.put(`/doctor/appointments/${id}/reject`)
        if (response.data) {
          // Update the appointment request status
          const request = this.appointmentRequests.find(r => r.id === id)
          if (request) {
            request.status = 'rejected'
          }
          
          // Refresh dashboard data
          this.loadDashboardData()
        }
      } catch (error) {
        console.error('Failed to reject appointment:', error)
        alert('Failed to reject appointment. Please try again.')
      } finally {
        this.isLoadingAction = false
      }
    },
    closePatientProfileModal() {
      this.showPatientProfileModal = false
      this.selectedPatientProfile = null
    },
    handleImageError(event) {
      // Hide the broken image and clear profilePhoto to show fallback
      event.target.style.display = 'none'
      this.profilePhoto = null
    },
    handleLogout() {
      if (confirm('Are you sure you want to logout?')) {
        this.$store.dispatch('logout')
      }
    },
    closeSidebar() {
      this.sidebarOpen = false
    },
    getPatientAppointmentCount(patientName) {
      const patient = this.patientAppointmentCounts.find(p => p.patient_name === patientName)
      return patient ? patient.appointment_count : 1
    },
    getBarHeight(value, type) {
      if (!this.activityData || this.activityData.length === 0) return 4
      const maxValue = Math.max(...this.activityData.map(m => m[type] || 0), 1)
      if (maxValue === 0) return 4
      return Math.max((value / maxValue) * 100, 4)
    },
    handleAppointmentCompleted() {
      // Reload dashboard data when appointment is completed
      this.loadDashboardData()
    },
    checkForAppointmentCompletion() {
      try {
        const completedTime = localStorage.getItem('appointment_completed')
        if (completedTime) {
          const time = parseInt(completedTime)
          // Only refresh if this is a new completion (not the last one we checked)
          if (!this.lastAppointmentCheck || time > this.lastAppointmentCheck) {
            this.lastAppointmentCheck = time
            // Reload dashboard to update consultation count
            this.loadDashboardData()
            // Clear the flag after a delay
            setTimeout(() => {
              localStorage.removeItem('appointment_completed')
              localStorage.removeItem('appointment_completed_id')
            }, 1000)
          }
        }
      } catch (e) {
        console.log('Error checking appointment completion:', e)
      }
    },
    async loadDoctorProfile() {
      try {
        const response = await api.get('/doctor/profile')
        if (response.data && response.data.photo_url) {
          this.profilePhoto = response.data.photo_url
        }
      } catch (error) {
        console.error('Failed to load doctor profile photo:', error)
        // Don't show error to user, just use fallback
      }
    },
    handleProfilePhotoUpdate() {
      // Reload profile photo when updated in settings
      this.loadDoctorProfile()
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

/* Hover effects */
.table-row-hover:hover {
  background-color: var(--bs-light) !important;
}

.btn-primary-hover:hover {
  opacity: 0.9;
}

.btn-secondary-hover:hover {
  background-color: var(--bs-secondary-bg-subtle) !important;
}

.close-btn-hover:hover {
  color: var(--bs-dark) !important;
}

.availability-card-hover:hover {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}
</style>