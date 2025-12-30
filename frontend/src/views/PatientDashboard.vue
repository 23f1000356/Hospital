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
        <div class="d-flex align-items-center justify-content-between mb-2">
          <div class="d-flex align-items-center gap-3">
            <div class="fs-1">👋</div>
            <div>
              <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Welcome, {{ userName }}!</h1>
              <p class="text-secondary mt-1 mb-0">Take control of your health journey</p>
            </div>
          </div>
          <div class="d-flex align-items-center gap-2">
            <button
              @click="exportTreatmentHistory"
              :disabled="isExporting"
              class="d-flex align-items-center gap-2 px-3 py-2 bg-success text-white border-0 rounded-2 shadow-sm btn-export-hover"
              :class="{ 'opacity-50': isExporting }"
              :style="{ cursor: isExporting ? 'not-allowed' : 'pointer' }"
            >
              <span>{{ isExporting ? '⏳' : '📥' }}</span>
              <span class="d-none d-sm-inline">{{ isExporting ? 'Exporting...' : 'Export History' }}</span>
            </button>
            <button
              @click="openAppointmentModal"
              class="d-flex align-items-center gap-2 px-3 py-2 bg-primary text-white border-0 rounded-2 shadow-sm btn-primary-hover"
            >
              <span>📅</span>
              <span class="d-none d-sm-inline">Book Appointment</span>
            </button>
            <button
              @click="handleLogout"
              class="d-flex align-items-center gap-2 px-3 py-2 bg-primary text-white border-0 rounded-2 shadow-sm btn-primary-hover"
            >
              <span>🚪</span>
              <span class="d-none d-sm-inline">Logout</span>
            </button>
            </div>
          </div>
        </div>

      <!-- Stats Grid -->
      <div class="row g-3 mb-4">
          <div class="col-md-6 col-lg-3">
            <StatsCard 
              title="Total Appointments"
              :value="dashboardStats.total_appointments || 0"
              icon="📅"
              variant="primary"
            />
          </div>
          <div class="col-md-6 col-lg-3">
            <StatsCard 
              title="Upcoming"
              :value="dashboardStats.upcoming_appointments || 0"
              icon="🕐"
              variant="accent"
            />
          </div>
          <div class="col-md-6 col-lg-3">
            <StatsCard 
              title="Completed"
              :value="dashboardStats.completed_appointments || 0"
              icon="📊"
              variant="success"
            />
          </div>
          <div class="col-md-6 col-lg-3">
            <StatsCard 
              title="Medicines in Inventory"
              :value="dashboardStats.medicines_count || 0"
              icon="💊"
              variant="default"
            />
          </div>
        </div>

      <!-- Search Bar -->
      <div class="mb-4">
        <div class="position-relative" style="max-width: 42rem;">
          <span class="position-absolute start-0 top-50 translate-middle-y ms-3 text-secondary">🔍</span>
          <input
            type="text"
            placeholder="Search for doctors, specializations, or departments..."
            class="form-control ps-5 pe-3"
            style="height: 3.5rem;"
            v-model="searchQuery"
            @input="handleSearch"
          />
        </div>

        <!-- Search Results -->
        <div v-if="searchQuery && searchResults.length > 0" class="mt-3" style="max-width: 42rem;">
          <div class="bg-white border rounded-3 shadow-lg overflow-hidden">
            <div class="p-3 border-bottom">
              <h3 class="fw-semibold text-dark mb-0">Search Results ({{ searchResults.length }})</h3>
            </div>
            <div style="max-height: 24rem; overflow-y: auto;">
              <div 
                v-for="result in searchResults" 
                :key="result.id"
                class="p-3 border-bottom search-result-hover"
                @click="handleSearchResultClick(result)"
              >
                <div v-if="result.type === 'doctor'" class="d-flex align-items-start justify-content-between gap-3">
                  <div class="d-flex align-items-start gap-3 flex-fill">
                    <div class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center flex-shrink-0" style="width: 3rem; height: 3rem;">
                      <img 
                        :src="`https://i.pravatar.cc/150?img=${result.id + 10}`" 
                        :alt="result.name"
                        @error="handleImageError"
                        class="w-100 h-100 object-fit-cover"
                      />
                    </div>
                    <div class="flex-fill">
                      <h4 class="fw-bold text-dark mb-0">{{ result.name }}</h4>
                      <p class="small text-secondary mt-1 mb-0">{{ result.specialty }}</p>
                      <div class="d-flex align-items-center gap-3 mt-2 small">
                        <div class="d-flex align-items-center gap-1">
                          <span class="text-warning">⭐</span>
                          <span class="fw-medium">{{ result.rating }}</span>
                        </div>
                        <span class="px-2 py-1 small border rounded-2">{{ result.experience }}</span>
                        <span :class="['px-2 py-1 small rounded-2', result.available ? 'bg-success bg-opacity-10 text-success border border-success' : 'bg-danger bg-opacity-10 text-danger border border-danger']">
                          {{ result.available ? 'Available' : 'Not Available' }}
                        </span>
                      </div>
                      <p class="small text-secondary mt-2 mb-0 d-flex align-items-center gap-1">
                        <span>📅</span>
                        <span>Available: {{ result.availableDays }}</span>
                      </p>
                    </div>
                  </div>
                  <button
                    class="px-3 py-2 rounded-2 bg-primary text-white small fw-medium shadow-sm btn-primary-hover border-0"
                    @click.stop="handleBookAppointment(result.name)"
                  >
                    Book
                  </button>
                </div>
                <div v-else-if="result.type === 'department'" class="d-flex align-items-center justify-content-between gap-3">
                  <div class="d-flex align-items-center gap-3">
                    <div class="fs-3">{{ result.icon }}</div>
                    <div>
                      <h4 class="fw-bold text-dark mb-0">{{ result.name }}</h4>
                      <p class="small text-secondary mt-1 mb-0">{{ result.doctors }} Doctors Available</p>
                    </div>
                  </div>
                  <button
                    class="px-3 py-2 rounded-2 bg-primary text-white small fw-medium shadow-sm btn-primary-hover border-0"
                    @click.stop="openDepartment(result)"
                  >
                    View Doctors
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div v-else-if="searchQuery && searchResults.length === 0" class="mt-3" style="max-width: 42rem;">
          <div class="bg-white border rounded-3 shadow-lg p-4 text-center">
            <p class="text-secondary mb-0">No results found for "{{ searchQuery }}"</p>
          </div>
          </div>
        </div>

      <!-- Departments Section -->
      <div class="mb-4">
        <h2 class="fs-2 fw-bold text-dark mb-4">Available Departments</h2>
        <div class="row g-3">
          <div 
            v-for="dept in departments" 
            :key="dept.id"
            class="col-md-6 col-lg-4"
          >
            <div class="border-0 shadow-sm department-card-hover rounded-3 overflow-hidden bg-white" @click="openDepartment(dept)">
              <div :class="['p-4', dept.color]">
                <div class="d-flex align-items-center gap-3">
                  <div class="fs-2">{{ dept.icon }}</div>
                  <div class="flex-fill">
                    <h3 class="fw-bold fs-5 text-dark mb-0">{{ dept.name }}</h3>
                    <p class="small text-secondary mt-1 mb-0">{{ dept.doctors }} Doctors Available</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
                      
      <div class="row g-3">
        <!-- Available Doctors -->
        <div class="col-lg-8">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">Available Doctors (Next 7 Days)</h2>
            </div>
            <div class="p-4" style="max-height: 500px; overflow-y: auto;">
              <div v-if="filteredDoctors.length === 0" class="text-center text-secondary py-5">
                <p class="mb-0">No doctors available at the moment.</p>
              </div>
              <div v-else>
                <div 
                  v-for="doctor in filteredDoctors" 
                  :key="doctor.id"
                  class="d-flex align-items-center justify-content-between p-3 rounded-3 bg-light border mb-3 doctor-card-hover"
                >
                  <div class="d-flex align-items-center gap-3 flex-fill">
                    <div class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center" style="width: 4rem; height: 4rem;">
                      <img 
                        :src="`https://i.pravatar.cc/150?img=${doctor.id + 10}`" 
                        :alt="doctor.name"
                        @error="handleImageError"
                        class="w-100 h-100 object-fit-cover"
                      />
                    </div>
                    <div class="flex-fill">
                      <h4 
                        class="fw-bold text-dark mb-0 doctor-name-hover"
                        @click.stop="viewDoctorProfile(doctor.id)"
                      >
                        {{ doctor.name }}
                      </h4>
                      <p class="small text-secondary mt-1 mb-0">{{ doctor.specialty }}</p>
                      <div class="d-flex align-items-center gap-3 mt-2">
                        <div class="d-flex align-items-center gap-1 small">
                          <span class="text-warning">⭐</span>
                          <span class="fw-medium">{{ doctor.rating }}</span>
                        </div>
                        <span class="px-2 py-1 small border rounded-2">{{ doctor.experience }}</span>
                      </div>
                      <p class="small text-secondary mt-2 mb-0 d-flex align-items-center gap-1">
                        <span>📅</span>
                        Available: {{ doctor.available }}
                      </p>
                    </div>
                  </div>
                  
                  <button
                    class="bg-primary text-white border-0 px-3 py-2 rounded-2"
                    @click="handleBookAppointment(doctor.name)"
                  >
                    Book Appointment
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Upcoming Appointments -->
        <div class="col-lg-4">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-6 fw-bold mb-0">Upcoming Appointments</h2>
            </div>
            <div class="p-4">
              <div v-if="upcomingAppointments.length === 0" class="text-center text-secondary py-5">
                <p class="mb-0">No upcoming appointments scheduled.</p>
              </div>
              <div v-else>
                <div 
                  v-for="apt in upcomingAppointments" 
                  :key="apt.id"
                  class="p-3 rounded-2 bg-light border mb-3"
                >
                  <div class="d-flex align-items-start justify-content-between mb-2">
                    <div>
                      <h4 class="fw-semibold small text-dark mb-0">{{ apt.doctor }}</h4>
                      <p class="small text-secondary mt-1 mb-0">{{ apt.type }}</p>
                      <p v-if="apt.disease" class="small text-secondary mt-1 mb-0">Disease: {{ apt.disease }}</p>
                    </div>
                    <span :class="['px-2 py-1 small rounded-2 border-0', apt.status === 'Confirmed' ? 'bg-success bg-opacity-10 text-success border border-success' : 'bg-warning bg-opacity-10 text-warning border border-warning']">
                      {{ apt.status }}
                    </span>
                  </div>
                  <div class="d-flex align-items-center gap-2 small text-secondary mb-2">
                    <span>📅</span>
                    <span>{{ formatDate(apt.date) }}</span>
                    <span v-if="apt.day" class="ms-2">📆</span>
                    <span v-if="apt.day">{{ apt.day }}</span>
                  </div>
                  <div class="d-flex align-items-center gap-2 small text-secondary mb-3">
                    <span>🕐</span>
                    <span>{{ formatTime(apt.time) }}</span>
                  </div>
                  <button 
                    class="w-100 small text-danger border border-danger btn-cancel-hover px-3 py-2 rounded-2"
                    @click="handleCancelAppointment(apt.id)"
                  >
                    Cancel Appointment
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
      </main>
  </div>

  <!-- Department Doctors Modal -->
  <div
    v-if="showDepartmentModal"
    class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center bg-dark bg-opacity-50 px-3"
    style="z-index: 1060;"
    @click.self="closeDepartmentModal"
  >
    <div class="w-100 rounded-3 bg-white shadow-lg overflow-hidden" style="max-width: 48rem;">
      <div class="d-flex align-items-center justify-content-between border-bottom px-4 py-3">
        <div>
          <h2 class="fs-4 fs-md-5 fw-bold text-dark mb-0">
            {{ selectedDepartment?.name }} Doctors
          </h2>
          <p class="small text-secondary mb-0">
            {{ selectedDepartmentDoctors.length }} doctor(s) available
          </p>
        </div>
        <button
          class="d-flex align-items-center justify-content-center rounded-circle bg-light close-btn-hover border-0"
          style="width: 2.25rem; height: 2.25rem;"
          @click="closeDepartmentModal"
          aria-label="Close department doctors"
        >
          ✕
        </button>
      </div>

      <div class="p-4" style="max-height: 420px; overflow-y: auto;">
        <div v-if="selectedDepartmentDoctors.length">
          <div
            v-for="(doctor, index) in selectedDepartmentDoctors"
            :key="index"
            class="p-3 rounded-3 bg-light border mb-3 dept-doctor-card-hover"
          >
            <div class="d-flex align-items-start justify-content-between gap-3">
              <div>
                <h3 class="fs-5 fw-semibold text-dark mb-0">{{ doctor.name }}</h3>
                <p class="small text-secondary mt-1 mb-0">{{ doctor.experience }} experience</p>
                <div class="d-flex align-items-center gap-3 mt-2 small text-secondary">
                  <span class="d-flex align-items-center gap-1">
                    ⭐ <span class="fw-medium">{{ doctor.rating }}</span>
                  </span>
                  <span class="d-flex align-items-center gap-1">
                    📅 <span>{{ doctor.availability }}</span>
                  </span>
                </div>
              </div>
              <button
                class="px-3 py-2 rounded-2 bg-primary text-white small fw-medium shadow-sm btn-primary-hover border-0"
                @click="handleBookAppointment(doctor.name)"
              >
                Book
              </button>
            </div>
          </div>
        </div>
        <div v-else class="text-center text-secondary py-5">
          No doctors found for this department.
        </div>
      </div>
    </div>
  </div>

  <div
    v-if="showAppointmentModal"
    class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center bg-dark bg-opacity-50 px-3 py-5"
    style="z-index: 1060;"
    @click.self="closeAppointmentModal"
  >
    <div class="w-100 rounded-3 bg-white shadow-lg overflow-hidden d-flex flex-column" style="max-width: 42rem; max-height: 90vh;">
      <div class="flex-shrink-0 d-flex align-items-center justify-content-between border-bottom px-4 py-3">
        <h2 class="fs-4 fs-md-5 fw-bold text-dark mb-0">Book Appointment</h2>
        <button
          class="d-flex align-items-center justify-content-center rounded-circle bg-light close-btn-hover border-0"
          style="width: 2.25rem; height: 2.25rem;"
          @click="closeAppointmentModal"
          aria-label="Close appointment form">
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>

      <div class="overflow-y-auto flex-fill">
        <form @submit.prevent="submitAppointment" class="px-4 py-4">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="mb-2 d-block small fw-medium text-secondary">Age</label>
              <input
                type="number"
                min="0"
                v-model.number="appointmentForm.patientAge"
                placeholder="Your age"
                class="form-control"
                required
            />
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Doctor</label>
            <select
              v-model="appointmentForm.doctor"
              @change="handleDoctorSelect"
              class="form-select"
              required
            >
              <option value="" disabled>Select doctor</option>
              <option v-for="doctor in doctors" :key="doctor.id" :value="doctor.name">
                {{ doctor.name }} — {{ doctor.specialty }}
              </option>
            </select>
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Appointment Type</label>
            <select
              v-model="appointmentForm.type"
              class="form-select"
              required
            >
              <option value="" disabled>Select type</option>
              <option value="Checkup">Checkup</option>
              <option value="Follow-up">Follow-up</option>
            </select>
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Disease Category</label>
            <select
              v-model="appointmentForm.disease"
              class="form-select"
              required
            >
              <option value="" disabled>Select disease category</option>
              <option v-for="disease in diseaseCategories" :key="disease" :value="disease">
                {{ disease }}
              </option>
            </select>
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Appointment Date</label>
            <input
              type="date"
              v-model="appointmentForm.date"
              @change="handleDateChange"
              :min="new Date().toISOString().split('T')[0]"
              class="form-control"
              required
            />
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Day</label>
            <select
              v-model="appointmentForm.day"
              class="form-select"
              required
            >
              <option value="" disabled>Select day</option>
              <option v-for="day in daysOfWeek" :key="day" :value="day">
                {{ day }}
              </option>
            </select>
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Time Slot</label>
            <select
              v-model="appointmentForm.time"
              @change="handleTimeSlotChange"
              class="form-select"
              required
            >
              <option value="" disabled>Select time slot</option>
              <option v-for="slot in timeSlots" :key="slot.value" :value="slot.value">
                {{ slot.label }}
              </option>
            </select>
          </div>
          <div class="col-md-6">
            <label class="mb-2 d-block small fw-medium text-secondary">Preferred Mode</label>
            <select
              v-model="appointmentForm.mode"
              class="form-select"
            >
              <option value="in-person">In-person</option>
              <option value="online">Online Consultation</option>
              <option value="home-visit">Home Visit</option>
            </select>
          </div>
          <div class="col-12">
            <label class="mb-2 d-block small fw-medium text-secondary">Reason / Symptoms (Optional)</label>
            <textarea
              v-model="appointmentForm.reason"
              rows="3"
              placeholder="Describe your concern..."
              class="form-control"
            ></textarea>
          </div>
        </div>
        
        <div class="d-flex justify-content-end gap-3 pt-3">
          <button
            type="button"
            @click="closeAppointmentModal"
            class="px-4 py-2 rounded-3 small fw-medium text-dark bg-light btn-secondary-hover border-0"
          >
            Cancel
          </button>
          <button
            type="submit"
            class="px-4 py-2 rounded-3 small fw-medium text-white bg-primary btn-primary-hover border-0"
          >
            Book Appointment
          </button>
        </div>
      </form>
    </div>
  </div>
  </div>

  <!-- Doctor Profile Modal -->
  <div 
    v-if="showDoctorProfileModal" 
    class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center bg-dark bg-opacity-50 p-3"
    style="z-index: 1050;"
    @click.self="closeDoctorProfileModal"
  >
    <div class="bg-white border-0 shadow-lg rounded-3 w-100 overflow-y-auto" style="max-width: 56rem; max-height: 90vh;" @click.stop>
      <div class="sticky-top bg-white border-bottom p-4 d-flex align-items-center justify-content-between">
        <h2 class="fs-3 fw-bold text-dark mb-0">Doctor Profile</h2>
        <button
          type="button"
          class="d-flex align-items-center justify-content-center rounded-circle bg-light close-btn-hover border-0"
          style="width: 2.25rem; height: 2.25rem;"
          @click.stop="closeDoctorProfileModal"
        >
          <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="18" y1="6" x2="6" y2="18"></line>
            <line x1="6" y1="6" x2="18" y2="18"></line>
          </svg>
        </button>
      </div>

      <div v-if="isLoadingDoctor" class="p-5 text-center">
        <div class="spinner-border text-primary mx-auto" role="status">
          <span class="visually-hidden">Loading...</span>
        </div>
        <p class="mt-3 text-secondary mb-0">Loading doctor profile...</p>
      </div>

      <div v-else-if="selectedDoctor" class="p-4">
        <!-- Doctor Header -->
        <div class="d-flex align-items-start gap-4 pb-4 border-bottom mb-4">
          <div class="rounded-circle border border-primary overflow-hidden bg-light d-flex align-items-center justify-content-center flex-shrink-0" style="width: 6rem; height: 6rem;">
            <img 
              :src="`https://i.pravatar.cc/150?img=${selectedDoctor.id + 10}`" 
              :alt="selectedDoctor.name"
              @error="handleImageError"
              class="w-100 h-100 object-fit-cover"
            />
          </div>
          <div class="flex-fill">
            <div class="d-flex align-items-start justify-content-between">
              <div>
                <h3 class="fs-2 fw-bold text-dark mb-0">{{ selectedDoctor.name }}</h3>
                <p class="fs-5 text-primary mt-1 mb-0">{{ selectedDoctor.specialization }}</p>
                <div class="d-flex align-items-center gap-3 mt-3">
                  <span 
                    v-if="selectedDoctor.is_active !== false && selectedDoctor.is_active !== 'false'"
                    class="px-3 py-1 bg-success bg-opacity-10 text-success rounded-pill small fw-semibold"
                  >
                    Available
                  </span>
                  <span 
                    v-else
                    class="px-3 py-1 bg-danger bg-opacity-10 text-danger rounded-pill small fw-semibold"
                  >
                    Unavailable
                  </span>
                  <span v-if="selectedDoctor.availability_schedule" class="text-secondary">
                    {{ selectedDoctor.availability_schedule }}
                  </span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Statistics Cards -->
        <div class="row g-3 mb-4">
          <div class="col-md-4">
            <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
              <p class="small text-info mb-2">Annual Income</p>
              <p class="fs-2 fw-bold text-info mb-0">${{ formatNumber(selectedDoctor.statistics?.annual_income || 0) }}</p>
            </div>
          </div>
          <div class="col-md-4">
            <div class="bg-primary bg-opacity-10 rounded-3 p-4 border border-primary">
              <p class="small text-primary mb-2">Total Patients</p>
              <p class="fs-2 fw-bold text-primary mb-0">{{ selectedDoctor.statistics?.total_patients || 0 }}</p>
            </div>
          </div>
          <div class="col-md-4">
            <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
              <p class="small text-info mb-2">This Month</p>
              <p class="fs-2 fw-bold text-info mb-0">{{ selectedDoctor.statistics?.appointments_this_month || 0 }} appointments</p>
            </div>
          </div>
        </div>

        <!-- Contact Information & Fees -->
        <div class="row g-3 mb-4">
          <div class="col-md-6">
            <div class="p-3 rounded-2 border bg-light">
              <div class="d-flex align-items-center gap-3">
                <span class="fs-4">📧</span>
                <div>
                  <p class="small text-secondary mb-0">Email</p>
                  <p class="fw-medium text-dark mb-0">{{ selectedDoctor.email || 'N/A' }}</p>
                </div>
              </div>
            </div>
          </div>
          <div class="col-md-6">
            <div class="p-3 rounded-2 border bg-light">
              <div class="d-flex align-items-center gap-3">
                <span class="fs-4">📞</span>
                <div>
                  <p class="small text-secondary mb-0">Contact</p>
                  <p class="fw-medium text-dark mb-0">{{ selectedDoctor.contact || 'N/A' }}</p>
                </div>
              </div>
            </div>
          </div>
          <div v-if="selectedDoctor.location" class="col-md-6">
            <div class="p-3 rounded-2 border bg-light">
              <div class="d-flex align-items-center gap-3">
                <span class="fs-4">📍</span>
                <div>
                  <p class="small text-secondary mb-0">Location</p>
                  <p class="fw-medium text-dark mb-0">{{ selectedDoctor.location }}</p>
                </div>
              </div>
            </div>
          </div>
          <div class="col-md-6">
            <div class="p-3 rounded-2 border bg-light">
              <div class="d-flex align-items-center gap-3">
                <span class="fs-4">💰</span>
                <div>
                  <p class="small text-secondary mb-0">Consultation Fee</p>
                  <p class="fw-medium text-dark mb-0">${{ formatNumber(selectedDoctor.consultation_fee || 0) }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Statistics and Availability Grid -->
        <div class="row g-3 mb-4">
          <!-- Appointment Statistics -->
          <div class="col-md-6">
            <div class="border rounded-2 p-4 bg-light">
              <h4 class="fs-5 fw-semibold text-dark mb-3">Appointment Statistics</h4>
              <div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="text-secondary">This Week</span>
                  <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.appointments_this_week || 0 }} appointments</span>
                </div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="text-secondary">This Month</span>
                  <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.appointments_this_month || 0 }} appointments</span>
                </div>
                <div class="d-flex justify-content-between align-items-center">
                  <span class="text-secondary">Average per Day</span>
                  <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.average_per_day || 0 }}</span>
                </div>
              </div>
            </div>
          </div>

          <!-- Availability Schedule -->
          <div class="col-md-6">
            <div class="border rounded-2 p-4 bg-light">
              <h4 class="fs-5 fw-semibold text-dark mb-3">Availability Schedule</h4>
              <div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="text-secondary">Working Hours</span>
                  <span class="fw-semibold text-dark">{{ selectedDoctor.availability_schedule || 'Not specified' }}</span>
                </div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="text-secondary">Status</span>
                  <span 
                    v-if="selectedDoctor.is_active === false || selectedDoctor.is_active === 'false'"
                    class="px-3 py-1 bg-danger bg-opacity-10 text-danger rounded-pill small fw-medium"
                  >
                    Unavailable
                  </span>
                  <span 
                    v-else
                    class="px-3 py-1 bg-success bg-opacity-10 text-success rounded-pill small fw-medium"
                  >
                    Available
                  </span>
                </div>
                <div class="d-flex justify-content-between align-items-center">
                  <span class="text-secondary">Total Patients Treated</span>
                  <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.total_patients || 0 }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Detailed Availability -->
        <div class="border rounded-2 p-4 mb-4">
          <h4 class="fs-5 fw-bold text-dark mb-3 d-flex align-items-center gap-2">
            <span>🕐</span>
            Detailed Availability
          </h4>
          <div v-if="selectedDoctor.availability && selectedDoctor.availability.length > 0">
            <div 
              v-for="(avail, index) in selectedDoctor.availability" 
              :key="index"
              class="d-flex align-items-center justify-content-between p-3 rounded-2 bg-light mb-2"
            >
              <div>
                <p class="fw-medium text-dark mb-0">{{ avail.day || (avail.date ? formatDateForModal(avail.date) : 'N/A') }}</p>
                <p v-if="avail.time_from && avail.time_to" class="small text-secondary mb-0">
                  {{ avail.time_from }} - {{ avail.time_to }}
                </p>
              </div>
              <span :class="[
                'px-3 py-1 rounded-2 small fw-medium',
                avail.is_available ? 'bg-success bg-opacity-10 text-success' : 'bg-danger bg-opacity-10 text-danger'
              ]">
                {{ avail.is_available ? 'Available' : 'Not Available' }}
              </span>
            </div>
          </div>
          <div v-else class="text-secondary small">
            No specific availability schedule set.
          </div>
        </div>

        <!-- Department/Specialization -->
        <div class="border rounded-2 p-4 mb-4">
          <h4 class="fs-5 fw-bold text-dark mb-3 d-flex align-items-center gap-2">
            <span>🏥</span>
            Department
          </h4>
          <p class="text-dark mb-0">{{ selectedDoctor.specialization }}</p>
        </div>

        <!-- Action Buttons -->
        <div class="d-flex gap-3 pt-3 border-top">
          <button
            class="flex-fill bg-primary text-white border-0 px-4 py-2 rounded-2 fw-medium btn-primary-hover"
            @click="bookDoctorAppointment"
          >
            Book Appointment
          </button>
          <button
            class="px-4 py-2 border rounded-2 btn-secondary-hover"
            @click="closeDoctorProfileModal"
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
import { appointmentService } from '../services/appointmentService'
import api from '../services/api'
import { toast } from 'vue3-toastify'
import 'vue3-toastify/dist/index.css'

export default {
  name: 'PatientDashboard',
  components: {
    Sidebar,
    StatsCard
  },
  data() {
    return {
      sidebarOpen: false,
      showDepartmentModal: false,
      showAppointmentModal: false,
      isSubmitting: false,
      isExporting: false,
      searchQuery: '',
      searchResults: [],
      selectedDepartment: null,
      appointments: [],
      patientProfile: null,
      lastAppointmentUpdate: null,
      appointmentUpdateInterval: null,
      dashboardStats: {
        total_appointments: 0,
        upcoming_appointments: 0,
        completed_appointments: 0,
        medicines_count: 0
      },
      departments: [
        { id: 1, name: 'Cardiology', icon: '❤️', doctors: 12 },
        { id: 2, name: 'Neurology', icon: '🧠', doctors: 8 },
        { id: 3, name: 'Orthopedics', icon: '🦴', doctors: 10 },
        { id: 4, name: 'Pediatrics', icon: '👶', doctors: 7 },
        { id: 5, name: 'Dermatology', icon: '👩‍⚕️', doctors: 6 },
        { id: 6, name: 'Ophthalmology', icon: '👁️', doctors: 5 },
      ],
      departmentDoctors: {
        cardiology: [
          { name: 'Dr. Michael Chen', experience: '15 years', rating: 4.9, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Sophia Patel', experience: '12 years', rating: 4.8, availability: 'Tue, Thu' },
          { name: 'Dr. Liam Smith', experience: '10 years', rating: 4.7, availability: 'Mon-Fri' },
          { name: 'Dr. Olivia Johnson', experience: '8 years', rating: 4.6, availability: 'Tue, Thu, Sat' },
          { name: 'Dr. Ethan Brown', experience: '14 years', rating: 4.9, availability: 'Mon, Wed' },
          { name: 'Dr. Ava Williams', experience: '11 years', rating: 4.8, availability: 'Tue, Fri' },
          { name: 'Dr. Noah Davis', experience: '9 years', rating: 4.7, availability: 'Wed, Thu' },
          { name: 'Dr. Isabella Garcia', experience: '13 years', rating: 4.8, availability: 'Mon, Thu, Sat' },
          { name: 'Dr. William Taylor', experience: '16 years', rating: 4.9, availability: 'Mon, Tue, Wed' },
          { name: 'Dr. Charlotte Moore', experience: '11 years', rating: 4.7, availability: 'Thu, Fri' },
          { name: 'Dr. Lucas Anderson', experience: '9 years', rating: 4.6, availability: 'Mon, Wed, Sat' },
          { name: 'Dr. Zoe Martinez', experience: '7 years', rating: 4.5, availability: 'Tue, Thu, Fri' }
        ],
        dermatology: [
          { name: 'Dr. Emma Wilson', experience: '10 years', rating: 4.8, availability: 'Tue, Thu, Sat' },
          { name: 'Dr. Harper Lee', experience: '9 years', rating: 4.7, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Mason Clark', experience: '7 years', rating: 4.6, availability: 'Tue, Thu' },
          { name: 'Dr. Amelia Lewis', experience: '8 years', rating: 4.7, availability: 'Mon, Wed' },
          { name: 'Dr. Lucas Young', experience: '6 years', rating: 4.5, availability: 'Fri, Sat' },
          { name: 'Dr. Evelyn Hall', experience: '11 years', rating: 4.8, availability: 'Tue, Thu' }
        ],
        orthopedics: [
          { name: 'Dr. James Brown', experience: '12 years', rating: 4.7, availability: 'Mon-Fri' },
          { name: 'Dr. Benjamin Scott', experience: '10 years', rating: 4.6, availability: 'Tue, Thu, Sat' },
          { name: 'Dr. Charlotte Adams', experience: '9 years', rating: 4.7, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Elijah Turner', experience: '8 years', rating: 4.5, availability: 'Tue, Thu' },
          { name: 'Dr. Madison Hill', experience: '11 years', rating: 4.8, availability: 'Mon, Wed' },
          { name: 'Dr. Logan Baker', experience: '13 years', rating: 4.9, availability: 'Tue, Thu, Sat' },
          { name: 'Dr. Abigail Rivera', experience: '7 years', rating: 4.6, availability: 'Mon, Fri' },
          { name: 'Dr. Daniel Perez', experience: '6 years', rating: 4.4, availability: 'Wed, Fri' },
          { name: 'Dr. Chloe Cox', experience: '9 years', rating: 4.7, availability: 'Tue, Thu' },
          { name: 'Dr. Henry Foster', experience: '15 years', rating: 4.9, availability: 'Mon, Wed, Sat' }
        ],
        neurology: [
          { name: 'Dr. Mia Bennett', experience: '10 years', rating: 4.8, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Alexander Ross', experience: '8 years', rating: 4.7, availability: 'Tue, Thu' },
          { name: 'Dr. Grace Barnes', experience: '7 years', rating: 4.6, availability: 'Mon, Wed' },
          { name: 'Dr. Carter Ramirez', experience: '6 years', rating: 4.5, availability: 'Tue, Fri' },
          { name: 'Dr. Layla Butler', experience: '9 years', rating: 4.7, availability: 'Mon, Thu' },
          { name: 'Dr. Samuel Wright', experience: '12 years', rating: 4.8, availability: 'Tue, Thu, Sat' },
          { name: 'Dr. Victoria King', experience: '11 years', rating: 4.7, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Nathan Green', experience: '8 years', rating: 4.6, availability: 'Tue, Fri' }
        ],
        pediatrics: [
          { name: 'Dr. Emily Davis', experience: '12 years', rating: 4.9, availability: 'Mon-Fri' },
          { name: 'Dr. Aria Nguyen', experience: '11 years', rating: 4.8, availability: 'Tue, Thu, Sat' },
          { name: 'Dr. Jackson Hughes', experience: '8 years', rating: 4.6, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Scarlett Ward', experience: '7 years', rating: 4.5, availability: 'Tue, Thu' },
          { name: 'Dr. Wyatt Brooks', experience: '9 years', rating: 4.7, availability: 'Mon, Wed' },
          { name: 'Dr. Lily Sanders', experience: '10 years', rating: 4.8, availability: 'Tue, Fri' },
          { name: 'Dr. Sebastian Price', experience: '6 years', rating: 4.4, availability: 'Wed, Thu' }
        ],
        ophthalmology: [
          { name: 'Dr. Oliver Martinez', experience: '11 years', rating: 4.8, availability: 'Mon, Wed, Fri' },
          { name: 'Dr. Penelope Reed', experience: '10 years', rating: 4.7, availability: 'Tue, Thu' },
          { name: 'Dr. Gabriel Powell', experience: '9 years', rating: 4.6, availability: 'Mon, Wed' },
          { name: 'Dr. Nora Simmons', experience: '8 years', rating: 4.5, availability: 'Tue, Fri' },
          { name: 'Dr. Julian Cooper', experience: '7 years', rating: 4.4, availability: 'Wed, Thu' }
        ]
      },
      doctors: [],
      appointmentTypes: ['Checkup', 'Follow-up', 'Emergency', 'Consultation', 'Routine Screening'],
      diseaseCategories: ['Asthma', 'Diabetes', 'High Blood Pressure', 'Heart Disease', 'Arthritis', 'Migraine', 'Allergies', 'Thyroid', 'Kidney Disease', 'Liver Disease', 'Other'],
      daysOfWeek: ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
      appointmentForm: {
        patientName: '',
        patientAge: null,
        patientGender: '',
        doctor: '',
        doctorId: '',
        type: 'Checkup',
        disease: '',
        date: '',
        day: '',
        time: '',
        mode: 'in-person',
        reason: ''
      },
      showDoctorProfileModal: false,
      isLoadingDoctor: false,
      selectedDoctor: null,
      availableTimeSlots: [] // Will be populated based on doctor availability
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'patient'
    },
    userName() {
      return this.$store.getters.currentUser?.name || 'John Doe'
    },
    timeSlots() {
      // Return dynamic time slots from data, or generate default if not set
      if (this.availableTimeSlots && this.availableTimeSlots.length > 0) {
        return this.availableTimeSlots.map(slot => {
          const hour = parseInt(slot.split(':')[0])
          const nextHour = hour + 1
          const startHour12 = hour === 0 ? 12 : (hour > 12 ? hour - 12 : hour)
          const endHour12 = nextHour === 0 ? 12 : (nextHour > 12 ? nextHour - 12 : nextHour)
          const startPeriod = hour >= 12 ? 'PM' : 'AM'
          const endPeriod = nextHour >= 12 ? 'PM' : 'AM'
          const label = `${startHour12}-${endHour12}${startPeriod}`
          return { label, value: slot }
        })
      }
      // Default time slots if none are set - filter past times for today
      const slots = []
      const today = new Date().toISOString().split('T')[0]
      const now = new Date()
      const isToday = this.appointmentForm.date === today
      
      for (let hour = 9; hour < 21; hour++) {
        const nextHour = hour + 1
        const startTime = `${hour.toString().padStart(2, '0')}:00`
        
        // If today, skip past time slots
        if (isToday) {
          const slotTime = new Date()
          slotTime.setHours(hour, 0, 0, 0)
          if (slotTime < now) {
            continue  // Skip past time slots
          }
        }
        
        const startHour12 = hour === 0 ? 12 : (hour > 12 ? hour - 12 : hour)
        const endHour12 = nextHour === 0 ? 12 : (nextHour > 12 ? nextHour - 12 : nextHour)
        const startPeriod = hour >= 12 ? 'PM' : 'AM'
        const endPeriod = nextHour >= 12 ? 'PM' : 'AM'
        const label = `${startHour12}-${endHour12}${startPeriod}`
        slots.push({ label, value: startTime })
      }
      return slots
    },
    selectedDepartmentDoctors() {
      if (!this.selectedDepartment) return []
      const deptKey = this.selectedDepartment.name.toLowerCase()
      // First try to get from departmentDoctors (which is updated by fetchDoctors)
      if (this.departmentDoctors[deptKey] && this.departmentDoctors[deptKey].length > 0) {
        return this.departmentDoctors[deptKey]
      }
      // Fallback: filter doctors directly by specialization
      return this.doctors
        .filter(doc => doc.specialty.toLowerCase() === deptKey)
        .map(doc => ({
          name: doc.name,
          experience: doc.experience,
          rating: doc.rating,
          availability: doc.available,
          id: doc.id,
          specialty: doc.specialty
        }))
    },
    filteredDoctors() {
      if (!this.searchQuery.trim()) {
        return this.doctors
      }
      const query = this.searchQuery.toLowerCase().trim()
      return this.doctors.filter(doctor => 
        doctor.name.toLowerCase().includes(query) ||
        doctor.specialty.toLowerCase().includes(query)
      )
    },
    upcomingAppointments() {
      // Filter appointments to show only booked/scheduled appointments (not cancelled or completed)
      return this.appointments
        .filter(apt => {
          // Only show booked/scheduled appointments (include past ones that are still booked)
          if (apt.status === 'cancelled' || apt.status === 'completed') {
            return false
          }
          
          // Show all booked/scheduled appointments regardless of date
          return apt.status === 'booked' || apt.status === 'scheduled'
        })
        .sort((a, b) => {
          // Sort by date, then by time
          const dateA = new Date(a.appointment_date || a.date)
          const dateB = new Date(b.appointment_date || b.date)
          if (dateA.getTime() !== dateB.getTime()) {
            return dateA - dateB
          }
          // If same date, sort by time
          const timeA = a.appointment_time || a.time || '00:00'
          const timeB = b.appointment_time || b.time || '00:00'
          return timeA.localeCompare(timeB)
        })
        .map(apt => ({
          id: apt.id,
          doctor: apt.doctor_name || apt.doctor?.name || 'Unknown Doctor',
          date: apt.appointment_date || apt.date,
          time: apt.appointment_time || apt.time,
          type: apt.appointment_type || apt.type || 'Checkup',
          status: apt.status === 'booked' ? 'Confirmed' : (apt.status === 'scheduled' ? 'Pending' : apt.status || 'Pending'),
            disease: apt.disease_category || apt.reason || apt.disease || 'Not specified',
          day: apt.day || this.getDayName(apt.appointment_date || apt.date)
        }))
    }
  },
  methods: {
    formatTimeInput(event) {
      let value = event.target.value;
      
      // Remove any non-digit characters
      value = value.replace(/\D/g, '');
      
      // Add colon after first two digits if needed
      if (value.length > 2) {
        value = value.substring(0, 2) + ':' + value.substring(2, 4);
      }
      
      // Ensure hours are between 00-23 and minutes 00-59
      if (value.length > 0) {
        const [hours, minutes] = value.split(':');
        if (hours) {
          let hh = Math.min(23, parseInt(hours) || 0).toString().padStart(2, '0');
          if (minutes !== undefined) {
            let mm = Math.min(59, parseInt(minutes) || 0).toString().padStart(2, '0');
            value = `${hh}:${mm}`;
          } else if (value.length > 2) {
            value = `${hh}:`;
          } else {
            value = hh;
          }
        }
      }
      
      this.appointmentForm.time = value;
    },
    handleTimeInput(event) {
      // Ensure the time is in the correct format (HH:MM)
      const time = event.target.value;
      if (time) {
        // Format the time to ensure it's in 24-hour format
        const [hours, minutes] = time.split(':');
        const formattedTime = `${hours.padStart(2, '0')}:${minutes || '00'}`;
        this.appointmentForm.time = formattedTime;
      }
    },
    handleTimeSlotChange() {
      // The time value is already set to the start time (HH:MM format) from the dropdown
      // No additional formatting needed as the value is already in correct format
      if (this.appointmentForm.time) {
        // Ensure time is in HH:MM format
        const time = this.appointmentForm.time
        if (!time.includes(':')) {
          // If somehow not formatted, add :00
          this.appointmentForm.time = `${time.padStart(2, '0')}:00`
        }
      }
    },
    async fetchAppointments() {
      try {
        const data = await appointmentService.getPatientAppointments();
        this.appointments = data.map(apt => {
          // Parse time from ISO format if needed
          let appointmentTime = apt.appointment_time
          if (appointmentTime && appointmentTime.includes('T')) {
            // If it's in ISO format, extract just the time part
            const timeMatch = appointmentTime.match(/T(\d{2}):(\d{2})/)
            if (timeMatch) {
              appointmentTime = `${timeMatch[1]}:${timeMatch[2]}`
            }
          }
          
          return {
            id: apt.id,
            doctor_name: apt.doctor_name,
            doctor_specialization: apt.doctor_specialization,
            appointment_date: apt.appointment_date,
            appointment_time: appointmentTime,
            status: apt.status || 'booked',
            reason: apt.reason,
            // Keep original data for compatibility
            doctor: apt.doctor_name,
            date: apt.appointment_date,
            time: appointmentTime,
            type: apt.appointment_type || 'Checkup',
            disease: apt.disease_category || apt.reason || apt.disease || 'Not specified'
          }
        });
      } catch (error) {
        console.error('Error fetching appointments:', error);
        toast.error('Failed to load appointments');
      }
    },
    getDayName(dateString) {
      if (!dateString) return ''
      const date = new Date(dateString)
      const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
      return days[date.getDay()]
    },
    openDepartment(dept) {
      this.selectedDepartment = dept;
      this.showDepartmentModal = true;
    },
    closeDepartmentModal() {
      this.selectedDepartment = null;
      this.showDepartmentModal = false;
    },
    async openAppointmentModal(doctor = null) {
      this.resetAppointmentForm();
      this.availableTimeSlots = []; // Reset time slots
      
      // Fetch patient profile to get name and gender
      try {
        const response = await api.get('/patient/profile');
        this.patientProfile = response.data;
        // Pre-fill age if available
        if (this.patientProfile.age) {
          this.appointmentForm.patientAge = this.patientProfile.age;
        }
      } catch (error) {
        console.error('Error fetching patient profile:', error);
        toast.error('Failed to load patient profile');
      }
      
      if (doctor) {
        // Handle both string (doctor name) and object (doctor object)
        if (typeof doctor === 'string') {
          const doctorObj = this.doctors.find(d => d.name === doctor);
          if (doctorObj) {
            this.appointmentForm.doctor = doctorObj.name;
            this.appointmentForm.doctorId = doctorObj.id;
            // Only set disease as default if form is being reset (disease is empty)
            if (!this.appointmentForm.disease) {
              this.appointmentForm.disease = doctorObj.specialty;
            }
          } else {
            this.appointmentForm.doctor = doctor;
          }
        } else if (doctor && doctor.id) {
          this.appointmentForm.doctor = doctor.name;
          this.appointmentForm.doctorId = doctor.id;
          // Only set disease as default if form is being reset (disease is empty)
          if (!this.appointmentForm.disease) {
            this.appointmentForm.disease = doctor.specialty || doctor.specialization || doctor.disease_category;
          }
        } else if (doctor && doctor.name) {
          // Fallback: if doctor object doesn't have id but has name
          this.appointmentForm.doctor = doctor.name;
          // Only set disease as default if form is being reset (disease is empty)
          if (!this.appointmentForm.disease) {
            this.appointmentForm.disease = doctor.specialty || doctor.specialization || '';
          }
        }
      }
      this.showAppointmentModal = true;
    },
    closeAppointmentModal() {
      this.showAppointmentModal = false;
      this.resetAppointmentForm();
    },
    async submitAppointment() {
      // Check if patient profile is loaded
      if (!this.patientProfile) {
        toast.error('Patient profile not loaded. Please try again.');
        return;
      }
      
      // Check all required fields
      const requiredFields = [
        { field: 'patientAge', label: 'Patient Age' },
        { field: 'doctor', label: 'Doctor' },
        { field: 'type', label: 'Appointment Type' },
        { field: 'disease', label: 'Disease Category' },
        { field: 'date', label: 'Appointment Date' },
        { field: 'day', label: 'Day' },
        { field: 'time', label: 'Time Slot' },
        { field: 'mode', label: 'Preferred Mode' }
      ];

      const missingField = requiredFields.find(field => !this.appointmentForm[field.field]);
      if (missingField) {
        toast.warning(`Please fill in the ${missingField.label} field`);
        return;
      }
      
      // Validate that disease category is selected
      if (!this.appointmentForm.disease || this.appointmentForm.disease.trim() === '') {
        toast.warning('Please select a disease category');
        this.isSubmitting = false;
        return;
      }
      
      this.isSubmitting = true;
      
      try {
        console.log('Submitting appointment with disease:', this.appointmentForm.disease);
        const response = await appointmentService.bookAppointment(
          this.appointmentForm.doctorId,
          {
            patient_name: this.patientProfile.name,
            patient_age: this.appointmentForm.patientAge,
            patient_gender: this.patientProfile.gender || 'Not specified',
            appointment_type: this.appointmentForm.type,
            disease_category: this.appointmentForm.disease,  // Use the selected disease category
            appointment_date: this.appointmentForm.date,
            appointment_time: this.appointmentForm.time,
            preferred_mode: this.appointmentForm.mode,
            reason: this.appointmentForm.reason || this.appointmentForm.disease || 'General Consultation',  // Use disease as reason if reason not provided
            status: 'scheduled'
          }
        );
        
        toast.success('Appointment booked successfully!');
        this.showAppointmentModal = false;
        this.resetAppointmentForm();
        
        // Refresh the appointments list to show the new appointment
        await this.fetchAppointments();
        // Also refresh dashboard stats
        await this.fetchDashboardStats();
      } catch (error) {
        console.error('Error booking appointment:', error);
        const errorMessage = typeof error === 'string' ? error : (error.response?.data?.error || error.message || 'Failed to book appointment');
        toast.error(errorMessage);
      } finally {
        this.isSubmitting = false;
      }
    },
    async handleCancelAppointment(id) {
      if (!confirm('Are you sure you want to cancel this appointment?')) {
        return;
      }
      
      try {
        await appointmentService.cancelAppointment(id);
        toast.success('Appointment cancelled successfully');
        this.fetchAppointments(); // Refresh the appointments list
        await this.fetchDashboardStats(); // Refresh stats after cancellation
      } catch (error) {
        console.error('Error cancelling appointment:', error);
        toast.error(error || 'Failed to cancel appointment');
      }
    },
    resetAppointmentForm() {
      this.availableTimeSlots = []; // Reset time slots
      this.appointmentForm = {
        patientAge: null,
        doctor: '',
        doctorId: '',
        type: 'Checkup',
        disease: '',
        date: '',
        day: '',
        time: '',
        mode: 'in-person',
        reason: ''
      };
      // Reset patient profile age if it was set
      if (this.patientProfile && this.patientProfile.age) {
        this.appointmentForm.patientAge = this.patientProfile.age;
      }
    },
    handleSearch() {
      if (!this.searchQuery.trim()) {
        this.searchResults = []
        return
      }

      const query = this.searchQuery.toLowerCase().trim()
      const results = []

      // Search doctors
      this.doctors.forEach(doctor => {
        if (
          doctor.name.toLowerCase().includes(query) ||
          doctor.specialty.toLowerCase().includes(query)
        ) {
          results.push({
            ...doctor,
            type: 'doctor',
            available: doctor.availableStatus !== false,
            availableDays: doctor.availableDays || doctor.available
          })
        }
      })

      // Search all department doctors
      Object.keys(this.departmentDoctors).forEach(deptKey => {
        this.departmentDoctors[deptKey].forEach(doctor => {
          if (
            doctor.name.toLowerCase().includes(query) &&
            !results.find(r => r.type === 'doctor' && r.name === doctor.name)
          ) {
            const dept = this.departments.find(d => d.key === deptKey)
            results.push({
              ...doctor,
              id: results.length + 1,
              type: 'doctor',
              specialty: dept?.name || 'General',
              available: true,
              availableDays: doctor.availability || 'Check availability',
              rating: doctor.rating || 4.5,
              experience: doctor.experience || 'N/A'
            })
          }
        })
      })

      // Search departments
      this.departments.forEach(dept => {
        if (dept.name.toLowerCase().includes(query)) {
          results.push({
            ...dept,
            type: 'department'
          })
        }
      })

      this.searchResults = results
    },
    handleSearchResultClick(result) {
      if (result.type === 'doctor') {
        this.handleBookAppointment(result.name)
      } else if (result.type === 'department') {
        this.openDepartment(result)
      }
    },
    formatDate(dateString) {
      if (!dateString) return ''
      const date = new Date(dateString)
      return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
    },
    formatTime(timeString) {
      if (!timeString) return ''
      // Handle both HH:mm and HH:mm:ss formats
      const [hours, minutes] = timeString.split(':')
      const hour = parseInt(hours, 10)
      const ampm = hour >= 12 ? 'PM' : 'AM'
      const displayHour = hour % 12 || 12
      return `${displayHour}:${minutes} ${ampm}`
    },
    handleBookAppointment(doctor) {
      this.openAppointmentModal(doctor);
    },
    async handleDoctorSelect(event) {
      const selectedDoctorName = event.target.value;
      const selectedDoctor = this.doctors.find(d => d.name === selectedDoctorName);
      if (selectedDoctor) {
        const currentDisease = this.appointmentForm.disease; // Save current disease selection
        this.appointmentForm.doctorId = selectedDoctor.id;
        // Only set disease as default if it's not already selected by user
        // Don't overwrite user's disease selection with doctor's specialty
        if (!currentDisease || currentDisease.trim() === '') {
          this.appointmentForm.disease = selectedDoctor.specialty;
        } else {
          // Preserve user's disease selection
          this.appointmentForm.disease = currentDisease;
        }
        console.log('Doctor selected - disease preserved as:', this.appointmentForm.disease);
        // Reset time and fetch available slots if date is already selected
        this.appointmentForm.time = '';
        if (this.appointmentForm.date) {
          await this.fetchAvailableTimeSlots();
        } else {
          this.availableTimeSlots = [];
        }
      }
    },
    async handleDateChange(event) {
      if (this.appointmentForm.date) {
        const date = new Date(this.appointmentForm.date);
        const dayIndex = date.getDay();
        const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
        this.appointmentForm.day = days[dayIndex];
        
        // Reset time when date changes
        this.appointmentForm.time = '';
        
        // Fetch available time slots if doctor is selected
        if (this.appointmentForm.doctorId) {
          await this.fetchAvailableTimeSlots();
        } else {
          // Reset to default if no doctor selected
          this.availableTimeSlots = [];
        }
      }
    },
    
    async fetchAvailableTimeSlots() {
      if (!this.appointmentForm.doctorId || !this.appointmentForm.date) {
        this.availableTimeSlots = [];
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
        // Reset to empty on error - will use default computed slots
        this.availableTimeSlots = [];
      }
    },
    handleImageError(event) {
      event.target.style.display = 'none'
    },
    handleAppointmentUpdate() {
      // Refresh appointments when notified of an update
      this.fetchAppointments()
      this.fetchDashboardStats() // Also refresh stats
    },
    async viewDoctorProfile(doctorId) {
      console.log('Opening doctor profile for ID:', doctorId)
      if (!doctorId) {
        console.error('No doctor ID provided')
        toast.error('Doctor ID is missing')
        return
      }
      this.showDoctorProfileModal = true
      this.isLoadingDoctor = true
      this.selectedDoctor = null
      
      try {
        const response = await api.get(`/patient/doctors/${doctorId}`)
        this.selectedDoctor = response.data
        console.log('Doctor profile loaded:', this.selectedDoctor)
      } catch (error) {
        console.error('Error fetching doctor profile:', error)
        toast.error('Failed to load doctor profile')
        this.closeDoctorProfileModal()
      } finally {
        this.isLoadingDoctor = false
      }
    },
    closeDoctorProfileModal() {
      console.log('Closing doctor profile modal')
      this.showDoctorProfileModal = false
      this.selectedDoctor = null
      this.isLoadingDoctor = false
    },
    bookDoctorAppointment() {
      if (this.selectedDoctor) {
        // Close the doctor profile modal
        this.closeDoctorProfileModal()
        
        // Prepare doctor object for appointment form
        const doctorForAppointment = {
          id: this.selectedDoctor.id,
          name: this.selectedDoctor.name,
          specialty: this.selectedDoctor.specialization || this.selectedDoctor.specialty,
          specialization: this.selectedDoctor.specialization || this.selectedDoctor.specialty
        }
        
        // Open appointment modal with the selected doctor
        this.openAppointmentModal(doctorForAppointment)
      } else {
        toast.error('Please select a doctor first')
      }
    },
    calculateRating(experienceYears) {
      // Generate a rating based on experience (4.5 to 4.9)
      const baseRating = 4.5
      const experienceBonus = Math.min(experienceYears / 50, 0.4)
      return (baseRating + experienceBonus).toFixed(1)
    },
    formatDateForModal(dateString) {
      if (!dateString) return 'N/A'
      const date = new Date(dateString)
      return date.toLocaleDateString('en-US', { 
        year: 'numeric', 
        month: 'long', 
        day: 'numeric' 
      })
    },
    formatNumber(num) {
      return new Intl.NumberFormat('en-US').format(num)
    },
    async fetchDashboardStats() {
      try {
        const response = await api.get('/patient/dashboard')
        this.dashboardStats = {
          total_appointments: response.data.total_appointments || 0,
          upcoming_appointments: response.data.upcoming_appointments || 0,
          completed_appointments: response.data.completed_appointments || 0,
          medicines_count: response.data.medicines_count || 0
        }
      } catch (error) {
        console.error('Error fetching dashboard stats:', error)
        // Set defaults on error
        this.dashboardStats = {
          total_appointments: 0,
          upcoming_appointments: 0,
          completed_appointments: 0,
          medicines_count: 0
        }
      }
    },
    async exportTreatmentHistory() {
      if (this.isExporting) return
      
      if (!confirm('This will export your treatment history to CSV format. You will receive an email notification when the export is ready. Continue?')) {
        return
      }
      
      this.isExporting = true
      
      // Safety timeout - always reset after 15 seconds even if request hangs
      const safetyTimeout = setTimeout(() => {
        console.warn('Export request timeout - resetting button state')
        this.isExporting = false
      }, 15000)
      
      try {
        const response = await api.post('/patient/export-treatment-csv')
        clearTimeout(safetyTimeout)
        toast.success(response.data.message || 'CSV export initiated. You will be notified via email when ready.')
        // Reset immediately after success
        this.isExporting = false
      } catch (error) {
        clearTimeout(safetyTimeout)
        console.error('Error initiating CSV export:', error)
        toast.error(error.response?.data?.error || 'Failed to initiate CSV export')
        this.isExporting = false
      }
    },
    handleLogout() {
      if (confirm('Are you sure you want to logout?')) {
        this.$store.dispatch('logout')
      }
    },
    closeSidebar() {
      this.sidebarOpen = false
    },
    async fetchDoctors() {
      try {
        const response = await api.get('/patient/doctors')
        // Map backend data to frontend structure
        this.doctors = response.data.map(doc => {
          // Generate a default rating based on experience (4.5 to 4.9)
          const baseRating = 4.5
          const experienceBonus = Math.min(doc.experience_years / 50, 0.4)
          const rating = (baseRating + experienceBonus).toFixed(1)
          
          // Format experience
          const experience = doc.experience_years 
            ? `${doc.experience_years} ${doc.experience_years === 1 ? 'year' : 'years'}`
            : 'N/A'
          
          // Format availability
          const availability = doc.availability_schedule || 'Not specified'
          
          return {
            id: doc.id,
            name: doc.name,
            specialty: doc.specialization,
            rating: parseFloat(rating),
            experience: experience,
            available: availability,
            availableDays: availability,
            availableStatus: doc.is_active !== false,
            experience_years: doc.experience_years || 0,
            consultation_fee: doc.consultation_fee,
            contact: doc.contact,
            location: doc.location || ''
          }
        })
        
        // Update department doctor counts and lists
        this.updateDepartmentData()
      } catch (error) {
        console.error('Error fetching doctors:', error)
        toast.error('Failed to load doctors. Please refresh the page.')
      }
    },
    updateDepartmentData() {
      // Update department counts based on actual doctors
      this.departments.forEach(dept => {
        const deptKey = dept.name.toLowerCase()
        // Match doctors by exact specialization name or by checking if specialization contains department name
        const deptDoctors = this.doctors.filter(doc => {
          const docSpec = doc.specialty.toLowerCase()
          return docSpec === deptKey || docSpec.includes(deptKey) || deptKey.includes(docSpec)
        })
        dept.doctors = deptDoctors.length
      })
      
      // Update departmentDoctors object with actual doctors grouped by specialization
      const groupedDoctors = {}
      this.doctors.forEach(doc => {
        const specKey = doc.specialty.toLowerCase()
        if (!groupedDoctors[specKey]) {
          groupedDoctors[specKey] = []
        }
        groupedDoctors[specKey].push({
          name: doc.name,
          experience: doc.experience,
          rating: doc.rating,
          availability: doc.available,
          id: doc.id,
          specialty: doc.specialty
        })
      })
      
      // Merge with existing departmentDoctors structure
      Object.keys(this.departmentDoctors).forEach(key => {
        if (groupedDoctors[key]) {
          this.departmentDoctors[key] = groupedDoctors[key]
        }
      })
      
      // Also add any new specializations that aren't in the hardcoded list
      Object.keys(groupedDoctors).forEach(key => {
        if (!this.departmentDoctors[key]) {
          this.departmentDoctors[key] = groupedDoctors[key]
        }
      })
    }
  },
  async mounted() {
    await this.fetchDashboardStats()
    await this.fetchDoctors()
    await this.fetchAppointments()
    
    // Listen for appointment updates from other pages
    window.addEventListener('appointmentUpdated', this.handleAppointmentUpdate)
    
    // Also check localStorage periodically for updates
    this.lastAppointmentUpdate = localStorage.getItem('appointment_updated')
    this.appointmentUpdateInterval = setInterval(() => {
      const lastUpdate = localStorage.getItem('appointment_updated')
      if (lastUpdate && lastUpdate !== this.lastAppointmentUpdate) {
        this.lastAppointmentUpdate = lastUpdate
        this.fetchAppointments()
        this.fetchDashboardStats() // Refresh stats when appointments update
      }
    }, 2000) // Check every 2 seconds
  },
  beforeUnmount() {
    // Clean up event listener and interval
    window.removeEventListener('appointmentUpdated', this.handleAppointmentUpdate)
    if (this.appointmentUpdateInterval) {
      clearInterval(this.appointmentUpdateInterval)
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


/* Sticky footer for the form */
.sticky {
  position: sticky;
  bottom: 0;
  background: white;
  padding-top: 1rem;
  margin-top: -1rem;
  border-top: 1px solid #e2e8f0;
}

/* Ensure the time input shows the clock icon */
input[type="time"]::-webkit-calendar-picker-indicator {
  display: block;
  background: none;
  padding: 0;
  margin: 0;
  width: 100%;
  height: 100%;
  cursor: pointer;
}

/* Hover effects */
.btn-primary-hover:hover {
  opacity: 0.9;
}

.btn-secondary-hover:hover {
  background-color: var(--bs-secondary) !important;
}

.btn-export-hover:hover {
  opacity: 0.9;
}

.btn-cancel-hover:hover {
  background-color: var(--bs-danger) !important;
  color: white !important;
}

.close-btn-hover:hover {
  background-color: var(--bs-secondary) !important;
}

.search-result-hover:hover {
  background-color: var(--bs-light) !important;
  cursor: pointer;
}

.department-card-hover:hover {
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15) !important;
  cursor: pointer;
}

.doctor-card-hover:hover {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}

.doctor-name-hover:hover {
  color: var(--bs-primary) !important;
  cursor: pointer;
}

.dept-doctor-card-hover:hover {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}
</style>