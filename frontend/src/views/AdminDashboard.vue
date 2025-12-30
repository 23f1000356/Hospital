<template>
  <div class="min-vh-100 bg-light">
    <nav class="bg-white border-bottom px-4 py-3 sticky-top shadow-sm" style="z-index: 1040;">
      <div class="d-flex align-items-center justify-content-between">
        <div class="d-flex align-items-center gap-3">
          <!-- MedCare Logo -->
          <div class="d-flex align-items-center gap-3 flex-shrink-0" style="width: 16rem;">
            <div class="d-flex align-items-center justify-content-center rounded-3 flex-shrink-0" style="width: 3rem; height: 3rem; background: linear-gradient(135deg, #06b6d4, #0891b2);">
              <svg width="32" height="32" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
               
                <rect x="10" y="4" width="12" height="16" rx="1" fill="#E5E7EB"/>
                
                <path d="M16 6 L18 8 L16 10 L14 8 Z" fill="#EC4899"/>
                <line x1="16" y1="6" x2="16" y2="10" stroke="#EC4899" stroke-width="1.5"/>
                <line x1="14" y1="8" x2="18" y2="8" stroke="#EC4899" stroke-width="1.5"/>
                <!-- Horizontal cards stack -->
                <rect x="6" y="18" width="8" height="4" rx="0.5" fill="#C4B5FD"/>
                <rect x="6" y="22" width="8" height="4" rx="0.5" fill="#C4B5FD"/>
                <rect x="6" y="26" width="8" height="4" rx="0.5" fill="#C4B5FD"/>
                <!-- Lines on cards -->
                <line x1="7" y1="19.5" x2="13" y2="19.5" stroke="#A855F7" stroke-width="0.5"/>
                <line x1="7" y1="20.5" x2="11" y2="20.5" stroke="#A855F7" stroke-width="0.5"/>
                <line x1="7" y1="23.5" x2="13" y2="23.5" stroke="#A855F7" stroke-width="0.5"/>
                <line x1="7" y1="24.5" x2="11" y2="24.5" stroke="#A855F7" stroke-width="0.5"/>
                <line x1="7" y1="27.5" x2="13" y2="27.5" stroke="#A855F7" stroke-width="0.5"/>
                <line x1="7" y1="28.5" x2="11" y2="28.5" stroke="#A855F7" stroke-width="0.5"/>
                <!-- Dots on cards -->
                <circle cx="12" cy="20" r="0.5" fill="#A855F7"/>
                <circle cx="12" cy="24" r="0.5" fill="#A855F7"/>
                <circle cx="12" cy="28" r="0.5" fill="#A855F7"/>
              </svg>
            </div>
            <div class="flex-fill d-none d-md-block" style="min-width: 0;">
              <h2 class="fs-5 fw-bold text-dark mb-0 text-truncate">MedCare</h2>
              <p class="small mb-0 text-truncate" style="color: #06b6d4;">Health System</p>
            </div>
          </div>
          <!-- Mobile sidebar toggle button-->
          <button @click="sidebarOpen = !sidebarOpen" class="d-lg-none border-0 bg-transparent">
            <Menu class="text-secondary" style="width: 1.5rem; height: 1.5rem;" />
          </button>
        </div>

        <div class="flex-fill mx-4 d-none d-md-block search-container" style="max-width: 36rem;">
          <div class="position-relative">
            <Search class="text-secondary position-absolute start-0 top-50 translate-middle-y ms-3" style="width: 1.25rem; height: 1.25rem;" />
            <input 
              type="text" 
              v-model="searchQuery"
              @input="handleSearch"
              @focus="showSearchResults = true"
              placeholder="Search patients, doctors, appointments..." 
              class="form-control ps-5 pe-3"
            />
           
            <div 
              v-if="showSearchResults && searchQuery && (searchResults.doctors.length > 0 || searchResults.patients.length > 0 || searchResults.appointments.length > 0)"
              class="position-absolute top-100 start-0 end-0 mt-2 bg-white rounded-2 shadow-lg border"
              style="max-height: 24rem; overflow-y: auto; z-index: 1050;"
            >
              <!-- Doctors Results-->
              <div v-if="searchResults.doctors.length > 0" class="p-2">
                <h4 class="small fw-semibold text-secondary text-uppercase px-3 py-2 mb-0">Doctors ({{ searchResults.doctors.length }})</h4>
                <div 
                  v-for="doctor in searchResults.doctors" 
                  :key="'doctor-' + doctor.id"
                  @click="selectDoctorFromSearch(doctor)"
                  class="px-3 py-2 search-result-item rounded-2 cursor-pointer d-flex align-items-center gap-3"
                >
                  <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-semibold" style="width: 2.5rem; height: 2.5rem;">
                    {{ getDoctorInitial(doctor.name) }}
                  </div>
                  <div class="flex-fill">image.png
                    <p class="fw-medium text-dark mb-0">{{ doctor.name }}</p>
                    <p class="small text-secondary mb-0">{{ doctor.specialization }}</p>
                  </div>
                </div>
              </div>
              
              <!-- Patients Results -->
              <div v-if="searchResults.patients.length > 0" class="p-2 border-top">
                <h4 class="small fw-semibold text-secondary text-uppercase px-3 py-2 mb-0">Patients ({{ searchResults.patients.length }})</h4>
                <div 
                  v-for="patient in searchResults.patients" 
                  :key="'patient-' + patient.id"
                  @click="selectPatientFromSearch(patient)"
                  class="px-3 py-2 search-result-item-success rounded-2 cursor-pointer d-flex align-items-center gap-3"
                >
                  <div class="rounded-circle bg-success d-flex align-items-center justify-content-center text-white fw-semibold" style="width: 2.5rem; height: 2.5rem;">
                    {{ patient.name.charAt(0).toUpperCase() }}
                  </div>
                  <div class="flex-fill">
                    <p class="fw-medium text-dark mb-0">{{ patient.name }}</p>
                    <p class="small text-secondary mb-0">{{ patient.contact || patient.email }}</p>
                  </div>
                </div>
              </div>
              
              <!-- Appointments Results -->
              <div v-if="searchResults.appointments.length > 0" class="p-2 border-top">
                <h4 class="small fw-semibold text-secondary text-uppercase px-3 py-2 mb-0">Appointments ({{ searchResults.appointments.length }})</h4>
                <div 
                  v-for="appointment in searchResults.appointments" 
                  :key="'appointment-' + appointment.id"
                  @click="viewAppointmentFromSearch(appointment)"
                  class="px-3 py-2 search-result-item rounded-2 cursor-pointer"
                >
                  <p class="fw-medium text-dark mb-0">{{ appointment.patient_name }} → {{ appointment.doctor_name }}</p>
                  <p class="small text-secondary mb-0">{{ formatDate(appointment.appointment_date) }} at {{ formatAppointmentTime(appointment.appointment_time) }}</p>
                  <span :class="getAppointmentStatusClass(appointment.status)" class="d-inline-block px-2 py-1 rounded-2 small mt-1">
                    {{ appointment.status }}
                  </span>
                </div>
              </div>
            </div>
            <!-- No Results Message -->
            <div 
              v-if="showSearchResults && searchQuery && searchQuery.length >= 2 && searchResults.doctors.length === 0 && searchResults.patients.length === 0 && searchResults.appointments.length === 0 && !isSearching"
              class="position-absolute top-100 start-0 end-0 mt-2 bg-white rounded-2 shadow-lg border p-3"
              style="z-index: 1050;"
            >
              <p class="text-secondary text-center mb-0">No results found for "{{ searchQuery }}"</p>
            </div>
        </div>
        </div>

        <div class="d-flex align-items-center gap-3">
          <button class="p-2 notification-btn rounded-2 border-0 bg-transparent position-relative">
            <Bell class="text-secondary" style="width: 1.5rem; height: 1.5rem;" />
            <span class="position-absolute top-0 end-0 w-2 h-2 bg-danger rounded-circle"></span>
          </button>
          <select class="form-select form-select-sm d-none d-md-block" style="width: auto;">
            <option>English</option>
            <option>Spanish</option>
          </select>
          <div class="d-flex align-items-center gap-3 ps-3 border-start">
            <div class="text-end d-none d-md-block">
              <p class="small fw-semibold text-dark mb-0">Shanto Admin</p>
              <p class="small text-secondary mb-0">Administrator</p>
          </div>
            <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-semibold cursor-pointer" style="width: 2.5rem; height: 2.5rem;">
              SA
        </div>
          </div>
        </div>
      </div>
    </nav>

    <div class="d-flex">
      <!-- Admin Sidebar - styled similar to patient sidebar but uses admin menu items -->
      <aside 
        :class="[
          'position-fixed start-0 border-end bg-white',
          sidebarOpen ? '' : 'd-none d-md-block'
        ]"
        style="width: 16rem; height: calc(100vh - 4.5rem); z-index: 1030; overflow-y: auto; top: 4.5rem;"
      >
        <div class="d-flex flex-column h-100">
          <!-- Navigation -->
          <nav class="flex-fill p-3 overflow-y-auto">
            <button
              v-for="item in menuItems"
              :key="item.id"
              @click="handleMenuClick(item.id)"
              :class="[
                'w-100 d-flex align-items-center gap-3 rounded-2 px-3 py-2 small fw-medium text-start border-0 mb-2',
                activeMenu === item.id || 
                  (activeMenu === 'patient-profile' && item.id === 'patients') || 
                  (activeMenu === 'doctor-profile' && item.id === 'doctors')
                  ? 'bg-primary text-white shadow-sm'
                  : 'text-secondary bg-transparent'
              ]"
            >
              <component :is="item.icon" style="width: 1.25rem; height: 1.25rem;" />
              <span>{{ item.label }}</span>
            </button>
          </nav>

          <!-- Footer / Logout -->
          <div class="border-top p-3 flex-shrink-0 bg-white">
            <button
              @click="handleLogout"
              class="w-100 d-flex align-items-center justify-content-center gap-2 rounded-2 px-3 py-2 small fw-medium text-danger border border-danger bg-transparent"
            >
              <span class="fs-5">🚪</span>
              <span>Logout</span>
          </button>
          </div>
        </div>
      </aside>

      <main class="admin-main flex-fill p-3 p-lg-4 pt-4 pt-lg-4">
        <!-- Dashboard View -->
        <div v-if="activeMenu === 'dashboard'">
          <div class="row g-3 mb-4">
            <div 
              v-for="(item, idx) in summaryData" 
              :key="idx" 
              class="col-md-6 col-lg-3"
            >
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <div class="d-flex align-items-start justify-content-between">
                  <div class="flex-fill">
                    <p class="text-secondary small mb-2">{{ item.title }}</p>
                    <h3 class="fs-2 fw-bold text-dark mb-2">{{ item.value }}</h3>
                    <div class="d-flex align-items-center gap-1 small">
                    <TrendingUp 
                      v-if="item.trend === 'up'" 
                      :class="getTrendColor(item.color)" 
                        style="width: 1rem; height: 1rem;"
                    />
                    <TrendingDown 
                      v-else 
                        style="width: 1rem; height: 1rem;"
                        class="text-danger"
                    />
                      <span :class="item.trend === 'up' ? 'text-success' : 'text-danger'">
                      {{ item.change }}
                    </span>
                  </div>
                </div>
                  <div :class="`p-3 rounded-2 ${getBgColor(item.color)}`">
                    <component :is="item.icon" :class="getTrendColor(item.color)" style="width: 1.5rem; height: 1.5rem;" />
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div class="row g-3 mb-4">
            <div class="col-lg-4">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Appointment Statistics</h3>
                <div>
                <div 
                  v-for="(stat, idx) in appointmentStats" 
                  :key="idx" 
                    class="d-flex align-items-center justify-content-between mb-2"
                >
                    <div class="d-flex align-items-center gap-2">
                      <div class="rounded-circle" style="width: 0.75rem; height: 0.75rem; background-color: #06b6d4;"></div>
                      <span class="small text-secondary">{{ stat.name }}</span>
                  </div>
                    <span class="fw-semibold text-dark">{{ stat.count }}</span>
                  </div>
                </div>
            </div>
          </div>

            <div class="col-lg-4">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Room Availability</h3>
                <div>
                <div 
                  v-for="(room, idx) in roomAvailability" 
                  :key="idx" 
                    class="d-flex align-items-center justify-content-between mb-2"
                >
                    <div class="d-flex align-items-center gap-2">
                      <div class="rounded-circle" style="width: 0.75rem; height: 0.75rem; background-color: #06b6d4;"></div>
                      <span class="small text-secondary">{{ room.name }}</span>
                  </div>
                    <span class="fw-semibold text-dark">{{ room.count }}</span>
                  </div>
                </div>
            </div>
          </div>

            <div class="col-lg-4">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <h3 class="fs-5 fw-semibold text-dark mb-0">Most Visited Dept.</h3>
                  <button class="text-primary small border-0 bg-transparent">Details</button>
              </div>
                <div class="d-flex justify-content-center mb-3">
                  <div class="position-relative" style="width: 8rem; height: 8rem;">
                    <svg v-if="donutChartSegments.length > 0" style="transform: rotate(-90deg);" viewBox="0 0 100 100">
                    <!-- Background circle -->
                    <circle cx="50" cy="50" r="40" fill="none" stroke="#e5e7eb" stroke-width="12"/>
                    <!-- Department segments -->
                    <circle 
                      v-for="(segment, idx) in donutChartSegments" 
                      :key="idx"
                      cx="50" 
                      cy="50" 
                      r="40" 
                      fill="none" 
                      :stroke="segment.strokeColor" 
                      stroke-width="12" 
                      :stroke-dasharray="segment.dashArray"
                      :stroke-dashoffset="segment.dashOffset"
                      stroke-linecap="round"
                    />
                  </svg>
                    <div v-else class="w-100 h-100 d-flex align-items-center justify-content-center text-secondary small">
                    No data
                </div>
              </div>
              </div>
                <div style="max-height: 12rem; overflow-y: auto;">
                <div 
                  v-for="(dept, idx) in departments" 
                  :key="idx" 
                    class="d-flex align-items-center justify-content-between small mb-2"
                >
                    <div class="d-flex align-items-center gap-2">
                      <div class="rounded-circle" style="width: 0.75rem; height: 0.75rem; background-color: #06b6d4;"></div>
                      <span class="text-secondary">{{ dept.name }}</span>
                  </div>
                    <div class="d-flex align-items-center gap-2">
                      <span class="small text-secondary">({{ dept.count }})</span>
                      <span class="fw-semibold text-dark">{{ dept.percentage }}%</span>
                  </div>
                </div>
                  <div v-if="departments.length === 0" class="text-center text-secondary small py-3">
                  No appointment data available
                  </div>
                </div>
            </div>
          </div>
        </div>

          <div class="row g-3 mb-4">
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <h3 class="fs-5 fw-semibold text-dark mb-0">Reported Cases</h3>
                <select 
                  v-model="selectedReportedCasesDept"
                  @change="updateReportedCasesData"
                    class="form-select form-select-sm"
                    style="width: auto;"
                >
                  <option v-for="dept in allDepartmentsList" :key="dept" :value="dept">
                    {{ dept }}
                  </option>
                </select>
              </div>
                <div style="height: 12rem; width: 100%;">
                  <svg viewBox="0 0 400 160" class="w-100 h-100">
                <defs>
                <linearGradient id="casesGradient" x1="0" y1="0" x2="0" y2="1">
                  <stop offset="0%" stop-color="#22d3ee" stop-opacity="0.35" />
                  <stop offset="100%" stop-color="#22d3ee" stop-opacity="0" />
                  </linearGradient>
                </defs>
              <!-- Area under the line -->
              <path
                :d="reportedCasesAreaPath"
                fill="url(#casesGradient)"
                stroke="none"
              />
              <!-- Line -->
              <polyline
                :points="reportedCasesPoints"
                fill="none"
                stroke="#06b6d4"
                stroke-width="3"
                stroke-linejoin="round"
                stroke-linecap="round"
              />
              <!-- Points -->
              <g v-for="(pt, i) in reportedCasesCoords" :key="i">
                <circle :cx="pt.x" :cy="pt.y" r="3" fill="#06b6d4" />
              </g>
              </svg>
          </div>
                <div class="d-flex align-items-center justify-content-center gap-4 mt-3 small">
                  <div class="d-flex align-items-center gap-2">
                    <div class="rounded-circle bg-info" style="width: 0.75rem; height: 0.75rem;"></div>
                    <span class="text-secondary">Positive: {{ reportedCasesStats.positive }}k</span>
                </div>
                  <div class="d-flex align-items-center gap-2">
                    <div class="rounded-circle bg-warning" style="width: 0.75rem; height: 0.75rem;"></div>
                    <span class="text-secondary">Negative: {{ reportedCasesStats.negative }}k</span>
                  </div>
                </div>
            </div>
          </div>

            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Doctors List</h3>
                <div v-if="doctors.length === 0" class="text-center py-4 text-secondary">
                  <p class="small mb-0">Loading doctors...</p>
              </div>
                <div v-else>
                <div 
                  v-for="doc in doctors.slice(0, 4)" 
                  :key="doc.id" 
                    class="d-flex align-items-center gap-3 p-2 rounded-2 doctor-item-hover cursor-pointer mb-2"
                  @click="selectDoctor(doc)"
                >
                    <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-semibold" style="width: 2.5rem; height: 2.5rem;">
                    {{ getDoctorInitial(doc.name) }}
                  </div>
                    <div class="flex-fill">
                      <p class="fw-medium text-dark mb-0">{{ doc.name }}</p>
                      <p class="small text-secondary mb-0">{{ doc.specialty || doc.specialization || 'Not specified' }}</p>
                  </div>
                    <ChevronRight style="width: 1.25rem; height: 1.25rem;" class="text-secondary" />
                  </div>
                </div>
              </div>
            </div>
        </div>

          <!-- New Section: Patient Statistics Bar Chart and Calendar -->
          <div class="row g-3 mb-4">
            <!-- Patient Statistics Bar Chart -->
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4" style="min-height: 22rem;">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <h3 class="fs-5 fw-semibold text-dark mb-0">Patient Statistics by Doctor</h3>
                  <div class="d-flex align-items-center gap-2">
                    <div class="d-flex align-items-center gap-1">
                      <div class="rounded-circle bg-primary" style="width: 0.75rem; height: 0.75rem;"></div>
                      <span class="small text-secondary">Appointments</span>
              </div>
                </div>
              </div>
                <div class="position-relative" style="height: 20rem;">
                  <svg v-if="chartData.length > 0" :viewBox="`0 0 ${chartWidth} ${chartHeight}`" class="w-100 h-100">
                  <!-- Axes -->
                  <line :x1="chartPadding.left" :y1="chartPadding.top + chartAreaHeight" 
                        :x2="chartPadding.left + chartAreaWidth" :y2="chartPadding.top + chartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  <line :x1="chartPadding.left" :y1="chartPadding.top" 
                        :x2="chartPadding.left" :y2="chartPadding.top + chartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  
                  <!-- Y-axis labels -->
                  <text v-for="(label, index) in yAxisLabels" 
                        :key="`y-label-${index}`"
                        :x="chartPadding.left - 10" 
                        :y="chartPadding.top + chartAreaHeight - (index * (chartAreaHeight / (yAxisLabels.length - 1))) + 4" 
                        font-size="11" fill="#6b7280" text-anchor="end">{{ label }}</text>
                  
                  <!-- Y-axis title (Patients) -->
                  <text 
                    :x="15" 
                    :y="chartPadding.top + chartAreaHeight / 2" 
                    font-size="14" 
                    fill="#374151" 
                    font-weight="bold"
                    text-anchor="middle"
                    :transform="`rotate(-90, 15, ${chartPadding.top + chartAreaHeight / 2})`"
                  >Patients</text>
                  
                  <!-- Bars -->
                  <g v-for="(data, index) in chartData" :key="`bar-${index}`">
                    <rect 
                      :x="data.x" 
                      :y="data.y" 
                      :width="data.width" 
                      :height="data.height" 
                      fill="#06b6d4"
                      class="chart-bar-hover cursor-pointer"
                      :data-count="data.count"
                    />
                    <!-- Value label on top of bar -->
                    <text 
                      :x="data.x + data.width / 2" 
                      :y="data.y - 5" 
                      font-size="10" 
                      fill="#374151" 
                      text-anchor="middle"
                      font-weight="600"
                    >{{ data.count }}</text>
                    <!-- Doctor name label below x-axis -->
                    <text 
                      :x="data.x + data.width / 2" 
                      :y="chartPadding.top + chartAreaHeight + 25" 
                      font-size="10" 
                      fill="#374151" 
                      font-weight="700"
                      text-anchor="middle"
                      class="select-none"
                    >{{ data.doctorName.length > 12 ? data.doctorName.substring(0, 12) + '...' : data.doctorName }}</text>
                  </g>
                  
                  <!-- X-axis title (Doctors) -->
                  <text 
                    :x="chartPadding.left + chartAreaWidth / 2" 
                    :y="chartPadding.top + chartAreaHeight + 50" 
                    font-size="14" 
                    fill="#374151" 
                    font-weight="bold"
                    text-anchor="middle"
                  >Doctors</text>
                  
                  <!-- Grid lines -->
                  <line v-for="(label, index) in yAxisLabels" 
                        :key="`grid-${index}`"
                        :x1="chartPadding.left" 
                        :y1="chartPadding.top + chartAreaHeight - (index * (chartAreaHeight / (yAxisLabels.length - 1)))" 
                        :x2="chartPadding.left + chartAreaWidth" 
                        :y2="chartPadding.top + chartAreaHeight - (index * (chartAreaHeight / (yAxisLabels.length - 1)))" 
                        stroke="#f3f4f6" stroke-width="1" stroke-dasharray="2,2"/>
                </svg>
                <div v-else class="d-flex align-items-center justify-content-center h-100 text-secondary">
                  <p class="mb-0">No appointment data available</p>
                </div>
                </div>
            </div>
          </div>

            <!-- Calendar -->
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4" style="min-height: 22rem;">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <h3 class="fs-5 fw-semibold text-dark mb-0">Calendar</h3>
                  <div class="d-flex align-items-center gap-2 small text-secondary">
                    <div class="d-flex align-items-center gap-1">
                      <div class="rounded-circle bg-success" style="width: 0.5rem; height: 0.5rem;"></div>
                    <span>Appointment</span>
                </div>
                </div>
              </div>
              
              <!-- Month/Year Navigation -->
                <div class="d-flex align-items-center justify-content-between mb-3">
                <button 
                  @click="previousMonth" 
                    class="text-primary border-0 bg-transparent rounded-2 p-1"
                >
                  &lt;
                </button>
                  <div class="d-flex align-items-center gap-2">
                  <select 
                    v-model="selectedMonth" 
                    @change="updateCalendar"
                      class="form-select form-select-sm"
                      style="width: auto;"
                  >
                    <option v-for="(month, idx) in monthNames" :key="idx" :value="idx">
                      {{ month }}
                    </option>
                  </select>
                  <select 
                    v-model="selectedYear" 
                    @change="updateCalendar"
                      class="form-select form-select-sm"
                      style="width: auto;"
                  >
                    <option v-for="year in availableYears" :key="year" :value="year">
                      {{ year }}
                    </option>
                  </select>
              </div>
                <button 
                  @click="nextMonth" 
                    class="text-primary border-0 bg-transparent rounded-2 p-1"
                >
                  &gt;
                </button>
            </div>
              
              <!-- Calendar Grid -->
                <div class="row g-1 text-center small fw-medium mb-2">
                  <div class="col text-secondary">S</div>
                  <div class="col text-secondary">M</div>
                  <div class="col text-secondary">T</div>
                  <div class="col text-secondary">W</div>
                  <div class="col text-secondary">T</div>
                  <div class="col text-secondary">F</div>
                  <div class="col text-secondary">S</div>
              </div>
              
                <div class="row g-1 text-center small">
                <div 
                  v-for="(day, index) in calendarDays" 
                  :key="index" 
                  @click="selectDate(day)"
                    class="col p-2 d-flex flex-column align-items-center justify-content-center position-relative rounded-2 cursor-pointer"
                  :class="[
                      day.isCurrentMonth ? 'text-dark' : 'text-secondary',
                      day.isToday ? 'bg-primary bg-opacity-10 fw-semibold' : '',
                      day.isSelected ? 'bg-primary text-white' : ''
                  ]"
                    style="min-height: 2.5rem;"
                >
                  <span>{{ day.date }}</span>
                  <!-- Appointment indicator -->
                  <div 
                    v-if="day.hasAppointments" 
                      class="position-absolute bottom-0 start-50 translate-middle-x"
                  >
                      <div class="rounded-circle bg-success" style="width: 0.5rem; height: 0.5rem;"></div>
                    </div>
          </div>
        </div>
      </div>
            </div>
          </div>
        </div>

        <!-- Patients View -->
        <div v-if="activeMenu === 'patients'">
          <div class="d-flex align-items-center justify-content-between mb-4">
            <h2 class="fs-3 fw-bold text-dark mb-0">Patients</h2>
            <div class="d-flex align-items-center gap-3">
              <select class="form-select form-select-sm">
                <option>All Status</option>
                <option>Admitted</option>
                <option>Diagnosed</option>
                <option>Treatment Ongoing</option>
                <option>Released</option>
              </select>
              <button 
                @click="openAddPatientModal"
                class="bg-primary text-white px-3 py-2 rounded-2 border-0 d-flex align-items-center gap-2"
              >
                <svg style="width: 1.25rem; height: 1.25rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
                </svg>
                Add Patient
              </button>
            </div>
          </div>

          <div class="bg-white rounded-3 shadow-sm border overflow-hidden">
            <div class="table-responsive">
              <table class="table mb-0">
                <thead class="bg-primary bg-opacity-10 border-bottom">
                <tr>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Patient Name</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Age/Gender</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Disease</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Severity</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Status</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Days</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Cost</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Action</th>
                </tr>
              </thead>
              <tbody>
                <tr 
                  v-for="patient in patients" 
                  :key="patient.id" 
                    class="table-row-hover"
                >
                    <td class="px-4 py-3">
                      <div class="d-flex align-items-center gap-2">
                        <div class="fw-medium text-dark">{{ patient.name }}</div>
                        <span 
                          v-if="!patient.is_active" 
                          class="badge bg-danger small"
                          title="Blacklisted"
                        >
                          Blacklisted
                        </span>
                      </div>
                  </td>
                    <td class="px-4 py-3 text-dark">{{ patient.age || 'N/A' }} / {{ patient.gender || 'N/A' }}</td>
                    <td class="px-4 py-3 text-dark">{{ patient.disease }}</td>
                    <td class="px-4 py-3">
                      <span class="px-2 py-1 rounded-pill small fw-medium text-dark" :class="getSeverityClass(patient.severity)">
                      {{ patient.severity }}
                    </span>
                  </td>
                    <td class="px-4 py-3">
                      <span class="px-2 py-1 rounded-pill small fw-medium text-dark" :class="getStatusClass(patient.status)">
                      {{ patient.status }}
                    </span>
                  </td>
                    <td class="px-4 py-3 text-dark">{{ patient.days || 0 }} days</td>
                    <td class="px-4 py-3 fw-semibold text-dark">{{ patient.cost || '$0' }}</td>
                    <td class="px-4 py-3">
                      <div class="d-flex align-items-center gap-3">
                      <button 
                        @click="selectPatient(patient)"
                          class="text-primary fw-medium small border-0 bg-transparent"
                      >
                        View Profile
                      </button>
                      <button 
                        @click="openEditPatientModal(patient)"
                          class="text-success fw-medium small border-0 bg-transparent"
                      >
                        Edit Profile
                      </button>
                      <button 
                        v-if="!patient.is_active"
                        @click="unblacklistPatient(patient.id)"
                        class="text-warning fw-medium small border-0 bg-transparent"
                        title="Unblacklist Patient"
                      >
                        Unblacklist
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
            </div>
          </div>
        </div>

        <!-- Patient Profile View -->
        <div v-if="activeMenu === 'patient-profile'">
          <button 
            @click="activeMenu = 'patients'"
            class="d-flex align-items-center gap-2 text-primary fw-medium mb-4 border-0 bg-transparent"
          >
            ← Back to Patients
          </button>

          <div v-if="selectedPatient" class="bg-white rounded-3 shadow-sm border p-4">
            <div class="d-flex align-items-start gap-4 mb-4">
              <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-bold" style="width: 6rem; height: 6rem; font-size: 1.875rem;">
                {{ selectedPatient.name.split(' ').map(n => n[0]).join('') }}
              </div>
              <div class="flex-fill">
                <div class="d-flex align-items-center gap-3 mb-2">
                  <h2 class="fs-2 fw-bold text-dark mb-0">{{ selectedPatient.name }}</h2>
                  <span 
                    v-if="selectedPatient.is_active === false || selectedPatient.is_active === 'false'"
                    class="px-3 py-1 bg-danger bg-opacity-10 text-danger rounded-pill small fw-semibold"
                  >
                    Blacklisted
                  </span>
                </div>
                <div class="d-flex align-items-center gap-4 text-secondary">
                  <span>{{ selectedPatient.age }} years old</span>
                  <span>•</span>
                  <span>{{ selectedPatient.gender }}</span>
                  <span>•</span>
                  <span>Admitted {{ selectedPatient.days }} days ago</span>
                </div>
              </div>
              <div class="d-flex align-items-center gap-3">
                <div class="px-3 py-2 rounded-2 small fw-medium" :class="getStatusClass(selectedPatient.status)">
                  {{ selectedPatient.status }}
                </div>
                <button
                  v-if="selectedPatient.is_active !== false && selectedPatient.is_active !== 'false'"
                  @click="blacklistPatient(selectedPatient.id)"
                  class="px-3 py-2 bg-danger text-white rounded-2 border-0 d-flex align-items-center gap-2 small"
                >
                  <svg style="width: 1rem; height: 1rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636" />
                  </svg>
                  Blacklist
                </button>
                <button
                  v-else
                  @click="unblacklistPatient(selectedPatient.id)"
                  class="px-3 py-2 bg-success text-white rounded-2 border-0 d-flex align-items-center gap-2 small"
                >
                  <svg style="width: 1rem; height: 1rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                  Unblacklist
                </button>
              </div>
            </div>

            <div class="row g-3">
              <div class="col-md-6">
                <div class="border-start border-primary border-4 ps-3">
                  <p class="small text-secondary mb-1">Disease</p>
                  <p class="fs-5 fw-semibold text-dark mb-0">{{ selectedPatient.disease }}</p>
                </div>
                <div class="border-start border-warning border-4 ps-3 mb-3">
                  <p class="small text-secondary mb-1">Severity Level</p>
                  <p class="fs-5 fw-semibold text-dark mb-0">{{ selectedPatient.severity }}</p>
                </div>
                <div class="border-start border-success border-4 ps-3">
                  <p class="small text-secondary mb-1">Admission Date</p>
                  <p class="fs-5 fw-semibold text-dark mb-0">{{ selectedPatient.admitted }}</p>
                </div>
              </div>

              <div class="col-md-6">
                <div class="border-start border-info border-4 ps-3 mb-3">
                  <p class="small text-secondary mb-1">Treatment Plan</p>
                  <p class="fs-5 fw-semibold text-dark mb-0">Medication & Monitoring</p>
                </div>
                <div class="border-start border-primary border-4 ps-3 mb-3">
                  <p class="small text-secondary mb-1">Days Admitted</p>
                  <p class="fs-5 fw-semibold text-dark mb-0">{{ selectedPatient.days }} days</p>
                </div>
                <div class="border-start border-danger border-4 ps-3">
                  <p class="small text-secondary mb-1">Total Cost</p>
                  <p class="fs-5 fw-semibold text-dark mb-0">{{ selectedPatient.cost }}</p>
                </div>
              </div>
            </div>

            <div class="mt-4 pt-4 border-top">
              <h3 class="fs-5 fw-semibold text-dark mb-3">Treatment Progress</h3>
              <div class="bg-light rounded-2 p-3">
                <div class="d-flex align-items-center justify-content-between mb-2">
                  <span class="small text-secondary">Recovery Progress</span>
                  <span class="small fw-semibold text-primary">65%</span>
                </div>
                <div class="w-100 bg-secondary rounded-pill overflow-hidden" style="height: 0.5rem;">
                  <div class="h-100 bg-primary rounded-pill" style="width: 65%;"></div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Doctors View -->
        <div v-if="activeMenu === 'doctors'">
          <div class="d-flex align-items-center justify-content-between mb-4">
            <h2 class="fs-3 fw-bold text-dark mb-0">Doctors</h2>
            <button 
              @click="openAddDoctorModal"
              class="bg-primary text-white px-3 py-2 rounded-2 border-0 d-flex align-items-center gap-2"
            >
              <svg style="width: 1.25rem; height: 1.25rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
              </svg>
              Add Doctor
            </button>
          </div>

          <div class="row g-3">
            <div 
              v-for="doctor in doctors" 
              :key="doctor.id" 
              @click="selectDoctor(doctor)"
              class="col-md-6 col-lg-4"
            >
              <div class="bg-white rounded-3 shadow-sm border p-4 card-hover cursor-pointer">
                <div class="d-flex align-items-center gap-3 mb-3">
                  <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-bold" style="width: 4rem; height: 4rem; font-size: 1.25rem;">
                  {{ getDoctorInitial(doctor.name) }}
                </div>
                <div>
                  <h3 
                    @click.stop="selectDoctor(doctor)"
                      class="fw-semibold text-dark fs-5 mb-0 cursor-pointer"
                  >
                    {{ doctor.name }}
                  </h3>
                    <p class="text-primary small mb-0">{{ doctor.specialty }}</p>
                </div>
              </div>
                <div class="small">
                  <div class="d-flex justify-content-between mb-2">
                    <span class="text-secondary">Patients Treated</span>
                    <span class="fw-semibold text-dark">{{ doctor.patients }}</span>
                </div>
                  <div class="d-flex justify-content-between mb-2">
                    <span class="text-secondary">This Week</span>
                    <span class="fw-semibold text-dark">{{ doctor.appointments.week }} appointments</span>
                </div>
                  <div v-if="doctor.location" class="d-flex justify-content-between mb-2">
                    <span class="text-secondary">Location</span>
                    <span class="fw-semibold text-dark small">{{ doctor.location }}</span>
                </div>
                  <div class="pt-2 border-top">
                    <span class="text-secondary">Availability</span>
                    <p class="text-dark fw-medium mb-0">{{ doctor.availability }}</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Doctor Profile View -->
        <div v-if="activeMenu === 'doctor-profile'">
          <button 
            @click="activeMenu = 'doctors'"
            class="d-flex align-items-center gap-2 text-primary fw-medium mb-4 border-0 bg-transparent"
          >
            ← Back to Doctors
          </button>

          <div v-if="selectedDoctor" class="bg-white rounded-3 shadow-sm border p-4">
            <div class="d-flex align-items-start gap-4 mb-4">
              <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-bold" style="width: 6rem; height: 6rem; font-size: 1.875rem;">
                {{ getDoctorInitial(selectedDoctor.name) }}
              </div>
              <div class="flex-fill">
                <div class="d-flex align-items-start justify-content-between">
                  <div>
                    <div class="d-flex align-items-center gap-3 mb-2">
                      <h2 class="fs-2 fw-bold text-dark mb-0">{{ selectedDoctor.name }}</h2>
                      <span 
                        v-if="selectedDoctor.is_active === false || selectedDoctor.is_active === 'false'"
                        class="px-3 py-1 bg-danger bg-opacity-10 text-danger rounded-pill small fw-semibold"
                      >
                        Blacklisted
                      </span>
                    </div>
                    <p class="fs-4 text-primary mb-3">{{ selectedDoctor.specialization || selectedDoctor.specialty }}</p>
                    <div class="d-flex align-items-center gap-3">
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
                        Blacklisted
                      </span>
                      <span class="text-secondary">{{ selectedDoctor.availability_schedule || selectedDoctor.availability || 'Not specified' }}</span>
                    </div>
                  </div>
                  <div class="d-flex align-items-center gap-2">
                    <button
                      @click="openEditDoctorModal(selectedDoctor)"
                      class="px-4 py-2 bg-primary text-white rounded-2 border-0 d-flex align-items-center gap-2"
                    >
                      <svg style="width: 1.25rem; height: 1.25rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                      </svg>
                      Edit Doctor
                    </button>
                    <button
                      v-if="selectedDoctor.is_active !== false && selectedDoctor.is_active !== 'false'"
                      @click="blacklistDoctor(selectedDoctor.id)"
                      class="px-4 py-2 bg-danger text-white rounded-2 border-0 d-flex align-items-center gap-2"
                    >
                      <svg style="width: 1.25rem; height: 1.25rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M18.364 18.364A9 9 0 005.636 5.636m12.728 12.728A9 9 0 015.636 5.636m12.728 12.728L5.636 5.636" />
                      </svg>
                      Blacklist
                    </button>
                    <button
                      v-else
                      @click="unblacklistDoctor(selectedDoctor.id)"
                      class="px-4 py-2 bg-success text-white rounded-2 border-0 d-flex align-items-center gap-2"
                    >
                      <svg style="width: 1.25rem; height: 1.25rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                      </svg>
                      Unblacklist
                    </button>
                  </div>
                </div>
              </div>
            </div>

            <div class="row g-3 mb-4">
              <div class="col-md-4">
                <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
                  <p class="small text-info mb-2">Annual Income</p>
                  <p class="fs-2 fw-bold text-info">${{ formatNumber(selectedDoctor.statistics?.annual_income || selectedDoctor.income || 0) }}</p>
              </div>
              </div>
              <div class="col-md-4">
                <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
                  <p class="small text-info mb-2">Total Patients</p>
                  <p class="fs-2 fw-bold text-info mb-0">
                    {{ selectedDoctor.statistics?.total_patients || selectedDoctor.patients || 0 }}
                  </p>
                </div>
              </div>
              <div class="col-md-4">
                <div class="bg-secondary bg-opacity-10 rounded-3 p-4 border border-secondary">
                  <p class="small text-secondary mb-2">This Month</p>
                  <p class="fs-2 fw-bold text-secondary">{{ selectedDoctor.statistics?.appointments_this_month || selectedDoctor.appointments?.month || 0 }} appointments</p>
                </div>
              </div>
            </div>

            <div class="row g-3">
              <div class="col-md-6">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Appointment Statistics</h3>
                <div class="bg-light rounded-2 p-3">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <span class="text-secondary">This Week</span>
                    <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.appointments_this_week || selectedDoctor.appointments?.week || 0 }} appointments</span>
                  </div>
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <span class="text-secondary">This Month</span>
                    <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.appointments_this_month || selectedDoctor.appointments?.month || 0 }} appointments</span>
                  </div>
                  <div class="d-flex justify-content-between align-items-center">
                    <span class="text-secondary">Average per Day</span>
                    <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.average_per_day || Math.round((selectedDoctor.statistics?.appointments_this_week || selectedDoctor.appointments?.week || 0) / 7) }}</span>
                  </div>
                </div>
              </div>

              <div class="col-md-6">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Availability Schedule</h3>
                <div class="bg-light rounded-2 p-3">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <span class="text-secondary">Working Hours</span>
                    <span class="fw-semibold text-dark">{{ selectedDoctor.availability_schedule || selectedDoctor.availability || 'Not specified' }}</span>
                  </div>
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <span class="text-secondary">Status</span>
                    <span 
                      v-if="selectedDoctor.is_active === false || selectedDoctor.is_active === 'false'"
                      class="px-3 py-1 bg-danger bg-opacity-10 text-danger rounded-pill small fw-medium"
                    >
                      Blacklisted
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
                    <span class="fw-semibold text-dark">{{ selectedDoctor.statistics?.total_patients || selectedDoctor.patients || 0 }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Rooms View -->
        <div v-if="activeMenu === 'rooms'">
          <h2 class="fs-3 fw-bold text-dark mb-4">Room Management</h2>

          <div class="row g-3 mb-4">
            <div class="col-md-4">
              <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <Bed style="width: 2rem; height: 2rem;" class="text-info" />
                  <span class="px-3 py-1 bg-info text-white rounded-pill small fw-semibold">Total</span>
              </div>
                <p class="fs-2 fw-bold text-info mb-1">167</p>
                <p class="text-info mb-0">Total Rooms</p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="bg-success bg-opacity-10 rounded-3 p-4 border border-success">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <Bed style="width: 2rem; height: 2rem;" class="text-success" />
                  <span class="px-3 py-1 bg-success text-white rounded-pill small fw-semibold">Available</span>
              </div>
                <p class="fs-2 fw-bold text-success mb-1">89</p>
                <p class="text-success mb-0">Rooms Available</p>
              </div>
            </div>

            <div class="col-md-4">
              <div class="bg-danger bg-opacity-10 rounded-3 p-4 border border-danger">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <Bed style="width: 2rem; height: 2rem;" class="text-danger" />
                  <span class="px-3 py-1 bg-danger text-white rounded-pill small fw-semibold">Occupied</span>
              </div>
                <p class="fs-2 fw-bold text-danger mb-1">78</p>
                <p class="text-danger mb-0">Rooms Occupied</p>
              </div>
            </div>
          </div>

          <div class="row g-3">
            <div 
              v-for="(room, idx) in roomAvailability" 
              :key="idx" 
              class="col-md-6 col-lg-4"
            >
              <div class="bg-white rounded-3 shadow-sm border p-4 card-hover">
                <div class="d-flex align-items-center justify-content-between mb-3">
                  <div class="rounded-circle" :class="room.color" style="width: 0.75rem; height: 0.75rem;"></div>
                  <span class="fs-3 fw-bold text-dark">{{ room.count }}</span>
              </div>
                <h3 class="fs-5 fw-semibold text-dark mb-2">{{ room.name }}</h3>
                <div class="w-100 bg-secondary rounded-pill overflow-hidden mb-2" style="height: 0.5rem;">
                  <div :class="room.color" class="h-100 rounded-pill" :style="{width: `${(room.count / 60) * 100}%`}"></div>
              </div>
                <div class="mt-2 d-flex justify-content-between small text-secondary">
                <span>Available: {{ room.count }}</span>
                <span>Total: 60</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Analytics View -->
        <div v-if="activeMenu === 'analytics'">
          <div class="d-flex align-items-center justify-content-between mb-4">
            <h2 class="fs-3 fw-bold text-dark mb-0">Analytics Dashboard</h2>
            <div class="d-flex align-items-center gap-2">
                      <button 
                @click="analyticsTimeRange = 'week'"
                :class="analyticsTimeRange === 'week' ? 'bg-primary text-white' : 'bg-white text-dark border'"
                class="px-3 py-2 rounded-2 small fw-medium border-0"
                      >
                This Week
                      </button>
                      <button 
                @click="analyticsTimeRange = 'month'"
                :class="analyticsTimeRange === 'month' ? 'bg-primary text-white' : 'bg-white text-dark border'"
                class="px-3 py-2 rounded-2 small fw-medium border-0"
                      >
                This Month
                      </button>
                      <button 
                @click="analyticsTimeRange = 'year'"
                :class="analyticsTimeRange === 'year' ? 'bg-primary text-white' : 'bg-white text-dark border'"
                class="px-3 py-2 rounded-2 small fw-medium border-0"
                      >
                This Year
                      </button>
                    </div>
          </div>

          <!-- Summary Cards -->
          <div class="row g-3 mb-4">
            <div class="col-md-6 col-lg-3">
              <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
                <div class="d-flex align-items-center justify-content-between mb-2">
                  <Users style="width: 2rem; height: 2rem;" class="text-info" />
                  <span class="fs-3 fw-bold text-info">{{ analyticsData.totalPatients }}</span>
              </div>
                <p class="small text-info fw-medium mb-0">Total Patients</p>
                <p class="small text-info mt-1 mb-0">{{ analyticsData.patientsTreated }} Treated</p>
            </div>
              </div>
            <div class="col-md-6 col-lg-3">
              <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
                <div class="d-flex align-items-center justify-content-between mb-2">
                  <Calendar style="width: 2rem; height: 2rem;" class="text-info" />
                  <span class="fs-3 fw-bold text-info">{{ analyticsData.totalAppointments }}</span>
                </div>
                <p class="small text-info fw-medium mb-0">Total Appointments</p>
                <p class="small text-info mt-1 mb-0">{{ analyticsData.completedAppointments }} Completed</p>
              </div>
            </div>
            <div class="col-md-6 col-lg-3">
              <div class="bg-info bg-opacity-10 rounded-3 p-4 border border-info">
                <div class="d-flex align-items-center justify-content-between mb-2">
                  <Stethoscope style="width: 2rem; height: 2rem;" class="text-info" />
                  <span class="fs-3 fw-bold text-info">{{ analyticsData.totalDoctors }}</span>
                </div>
                <p class="small text-info fw-medium mb-0">Total Doctors</p>
                <p class="small text-info mt-1 mb-0">{{ analyticsData.activeDoctors }} Active</p>
              </div>
            </div>
            <div class="col-md-6 col-lg-3">
              <div class="bg-secondary bg-opacity-10 rounded-3 p-4 border border-secondary">
                <div class="d-flex align-items-center justify-content-between mb-2">
                  <Activity style="width: 2rem; height: 2rem;" class="text-secondary" />
                  <span class="fs-3 fw-bold text-secondary">{{ analyticsData.totalDepartments }}</span>
                </div>
                <p class="small text-secondary fw-medium mb-0">Departments</p>
                <p class="small text-secondary mt-1 mb-0">{{ analyticsData.activeDepartments }} Active</p>
              </div>
            </div>
          </div>

          <!-- Row 1: Patients Treated vs Booked & Department Distribution -->
          <div class="row g-3 mb-4">
            <!-- Patients Treated vs Booked Appointments -->
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Patients: Treated vs Booked</h3>
                <div v-if="patientsChartData.length === 0" class="d-flex align-items-center justify-content-center text-secondary" style="height: 20rem;">
                  <p class="mb-0">No data available</p>
              </div>
                <div v-else style="height: 20rem;">
                  <svg :viewBox="`0 0 ${analyticsChartWidth} ${analyticsChartHeight}`" class="w-100 h-100">
                  <!-- Axes -->
                  <line :x1="analyticsPadding.left" :y1="analyticsPadding.top + analyticsChartAreaHeight" 
                        :x2="analyticsPadding.left + analyticsChartAreaWidth" :y2="analyticsPadding.top + analyticsChartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  <line :x1="analyticsPadding.left" :y1="analyticsPadding.top" 
                        :x2="analyticsPadding.left" :y2="analyticsPadding.top + analyticsChartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  
                  <!-- Y-axis labels -->
                  <text v-for="(label, idx) in patientsChartYLabels" 
                        :key="`y-${idx}`"
                        :x="analyticsPadding.left - 10" 
                        :y="analyticsPadding.top + analyticsChartAreaHeight - (idx * (analyticsChartAreaHeight / (patientsChartYLabels.length - 1))) + 4" 
                        font-size="11" fill="#6b7280" text-anchor="end">{{ label }}</text>
                  
                  <!-- Bars for Treated vs Booked -->
                  <g v-for="(data, idx) in patientsChartData" :key="`bar-${idx}`">
                    <!-- Treated bar -->
                    <rect 
                      :x="data.x" 
                      :y="data.treatedY" 
                      :width="data.barWidth" 
                      :height="data.treatedHeight" 
                      fill="#06b6d4"
                      class="chart-bar-hover"
                    />
                    <!-- Booked bar -->
                    <rect 
                      :x="data.x + data.barWidth + 5" 
                      :y="data.bookedY" 
                      :width="data.barWidth" 
                      :height="data.bookedHeight" 
                      fill="#10b981"
                      class="chart-bar-hover"
                    />
                    <!-- Labels -->
                    <text :x="data.x + data.barWidth" :y="data.treatedY - 5" font-size="10" fill="#374151" text-anchor="middle" font-weight="600">
                      {{ data.treated }}
                    </text>
                    <text :x="data.x + data.barWidth * 2 + 5" :y="data.bookedY - 5" font-size="10" fill="#374151" text-anchor="middle" font-weight="600">
                      {{ data.booked }}
                    </text>
                    <text :x="data.x + data.barWidth + 2.5" :y="analyticsPadding.top + analyticsChartAreaHeight + 20" font-size="9" fill="#6b7280" text-anchor="middle" font-weight="600">
                      {{ data.label }}
                    </text>
                  </g>
                  
                  <!-- Legend -->
                  <g transform="translate(50, 20)">
                    <rect x="0" y="0" width="12" height="12" fill="#06b6d4"/>
                    <text x="15" y="9" font-size="11" fill="#374151">Treated</text>
                    <rect x="70" y="0" width="12" height="12" fill="#10b981"/>
                    <text x="85" y="9" font-size="11" fill="#374151">Booked</text>
                  </g>
                </svg>
                </div>
              </div>
            </div>

            <!-- Department Distribution (Pie Chart) -->
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Department Distribution</h3>
                <div v-if="departmentPieSegments.length === 0" class="d-flex align-items-center justify-content-center text-secondary" style="height: 16rem;">
                  <p class="mb-0">No department data available</p>
              </div>
                <div v-else class="d-flex align-items-center justify-content-center">
                  <div class="position-relative" style="width: 16rem; height: 16rem;">
                    <svg style="transform: rotate(-90deg);" viewBox="0 0 100 100">
                    <circle cx="50" cy="50" r="40" fill="none" stroke="#e5e7eb" stroke-width="12"/>
                    <circle 
                      v-for="(segment, idx) in departmentPieSegments" 
                      :key="idx"
                      cx="50" 
                      cy="50" 
                      r="40" 
                      fill="none" 
                      :stroke="segment.color" 
                      stroke-width="12" 
                      :stroke-dasharray="segment.dashArray"
                      :stroke-dashoffset="segment.dashOffset"
                      stroke-linecap="round"
                    />
                  </svg>
                    <div class="position-absolute top-0 start-0 end-0 bottom-0 d-flex align-items-center justify-content-center">
                    <div class="text-center">
                        <p class="fs-3 fw-bold text-dark mb-0">{{ analyticsData.totalDepartments }}</p>
                        <p class="small text-secondary mb-0">Departments</p>
                    </div>
                  </div>
                </div>
              </div>
                <div class="mt-4" style="max-height: 12rem; overflow-y: auto;">
                  <div v-for="(dept, idx) in departmentPieData" :key="idx" class="d-flex align-items-center justify-content-between small mb-2">
                    <div class="d-flex align-items-center gap-2">
                      <div class="rounded-circle" :style="{ backgroundColor: dept.color, width: '0.75rem', height: '0.75rem' }"></div>
                      <span class="text-secondary">{{ dept.name }}</span>
                  </div>
                    <div class="d-flex align-items-center gap-2">
                      <span class="small text-secondary">({{ dept.count }})</span>
                      <span class="fw-semibold text-dark">{{ dept.percentage }}%</span>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- Row 2: Doctor Comparison & Appointments Timeline -->
          <div class="row g-3 mb-4">
            <!-- Doctor Comparison (Bar Chart) -->
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Doctor Performance Comparison</h3>
                <div v-if="doctorsChartData.length === 0" class="d-flex align-items-center justify-content-center text-secondary" style="height: 20rem;">
                  <p class="mb-0">No doctor data available</p>
              </div>
                <div v-else style="height: 20rem;">
                  <svg :viewBox="`0 0 ${analyticsChartWidth} ${analyticsChartHeight}`" class="w-100 h-100">
                  <!-- Axes -->
                  <line :x1="analyticsPadding.left" :y1="analyticsPadding.top + analyticsChartAreaHeight" 
                        :x2="analyticsPadding.left + analyticsChartAreaWidth" :y2="analyticsPadding.top + analyticsChartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  <line :x1="analyticsPadding.left" :y1="analyticsPadding.top" 
                        :x2="analyticsPadding.left" :y2="analyticsPadding.top + analyticsChartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  
                  <!-- Y-axis labels -->
                  <text v-for="(label, idx) in doctorsChartYLabels" 
                        :key="`y-doc-${idx}`"
                        :x="analyticsPadding.left - 10" 
                        :y="analyticsPadding.top + analyticsChartAreaHeight - (idx * (analyticsChartAreaHeight / (doctorsChartYLabels.length - 1))) + 4" 
                        font-size="11" fill="#6b7280" text-anchor="end">{{ label }}</text>
                  
                  <!-- Doctor bars -->
                  <g v-for="(data, idx) in doctorsChartData" :key="`doc-bar-${idx}`">
                    <rect 
                      :x="data.x" 
                      :y="data.y" 
                      :width="data.width" 
                      :height="data.height" 
                      fill="#06b6d4"
                      class="chart-bar-hover cursor-pointer"
                    />
                    <text :x="data.x + data.width / 2" :y="data.y - 5" font-size="10" fill="#374151" text-anchor="middle" font-weight="600">
                      {{ data.count }}
                    </text>
                    <text 
                      :x="data.x + data.width / 2" 
                      :y="analyticsPadding.top + analyticsChartAreaHeight + 20" 
                      font-size="9" 
                      fill="#6b7280" 
                      font-weight="600"
                      text-anchor="middle"
                    >{{ data.name.length > 10 ? data.name.substring(0, 10) + '...' : data.name }}</text>
                  </g>
                  
                  <!-- Grid lines -->
                  <line v-for="(label, idx) in doctorsChartYLabels" 
                        :key="`grid-doc-${idx}`"
                        :x1="analyticsPadding.left" 
                        :y1="analyticsPadding.top + analyticsChartAreaHeight - (idx * (analyticsChartAreaHeight / (doctorsChartYLabels.length - 1)))" 
                        :x2="analyticsPadding.left + analyticsChartAreaWidth" 
                        :y2="analyticsPadding.top + analyticsChartAreaHeight - (idx * (analyticsChartAreaHeight / (doctorsChartYLabels.length - 1)))" 
                        stroke="#f3f4f6" stroke-width="1" stroke-dasharray="2,2"/>
                </svg>
                </div>
              </div>
            </div>

            <!-- Appointments Timeline (Line Chart) -->
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Appointments Timeline</h3>
                <div v-if="timelineCoords.length === 0" class="d-flex align-items-center justify-content-center text-secondary" style="height: 20rem;">
                  <p class="mb-0">No timeline data available</p>
              </div>
                <div v-else style="height: 20rem;">
                  <svg :viewBox="`0 0 ${analyticsChartWidth} ${analyticsChartHeight}`" class="w-100 h-100">
                  <!-- Axes -->
                  <line :x1="analyticsPadding.left" :y1="analyticsPadding.top + analyticsChartAreaHeight" 
                        :x2="analyticsPadding.left + analyticsChartAreaWidth" :y2="analyticsPadding.top + analyticsChartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  <line :x1="analyticsPadding.left" :y1="analyticsPadding.top" 
                        :x2="analyticsPadding.left" :y2="analyticsPadding.top + analyticsChartAreaHeight" 
                        stroke="#e5e7eb" stroke-width="2"/>
                  
                  <!-- Y-axis labels -->
                  <text v-for="(label, idx) in timelineChartYLabels" 
                        :key="`y-timeline-${idx}`"
                        :x="analyticsPadding.left - 10" 
                        :y="analyticsPadding.top + analyticsChartAreaHeight - (idx * (analyticsChartAreaHeight / (timelineChartYLabels.length - 1))) + 4" 
                        font-size="11" fill="#6b7280" text-anchor="end">{{ label }}</text>
                  
                  <!-- Area under line -->
                  <path
                    :d="timelineAreaPath"
                    fill="url(#timelineGradient)"
                    stroke="none"
                  />
                  
                  <!-- Line -->
                  <polyline
                    :points="timelinePoints"
                    fill="none"
                    stroke="#06b6d4"
                    stroke-width="3"
                    stroke-linejoin="round"
                    stroke-linecap="round"
                  />
                  
                  <!-- Points -->
                  <circle 
                    v-for="(pt, idx) in timelineCoords" 
                    :key="`point-${idx}`"
                    :cx="pt.x" 
                    :cy="pt.y" 
                    r="4" 
                    fill="#06b6d4"
                    class="chart-point-hover cursor-pointer"
                  />
                  
                  <!-- X-axis labels -->
                  <text 
                    v-for="(label, idx) in timelineLabels" 
                    :key="`x-${idx}`"
                    :x="analyticsPadding.left + (idx * (analyticsChartAreaWidth / (timelineLabels.length - 1)))" 
                    :y="analyticsPadding.top + analyticsChartAreaHeight + 20" 
                    font-size="9" 
                    fill="#6b7280" 
                    text-anchor="middle"
                  >{{ label }}</text>
                  
                  <!-- Gradient definition -->
                  <defs>
                    <linearGradient id="timelineGradient" x1="0" y1="0" x2="0" y2="1">
                      <stop offset="0%" stop-color="#06b6d4" stop-opacity="0.3" />
                      <stop offset="100%" stop-color="#06b6d4" stop-opacity="0" />
                    </linearGradient>
                  </defs>
                </svg>
                </div>
              </div>
            </div>
          </div>

          <!-- Row 3: Weekly/Monthly Appointments Histogram -->
          <div class="bg-white rounded-3 shadow-sm border p-4 mb-4">
            <h3 class="fs-5 fw-semibold text-dark mb-3">Appointments: {{ analyticsTimeRange === 'week' ? 'This Week' : analyticsTimeRange === 'month' ? 'This Month' : 'This Year' }}</h3>
            <div class="d-flex align-items-end justify-content-between gap-2" style="height: 16rem;">
              <div 
                v-for="(data, idx) in appointmentsHistogramData" 
                :key="idx"
                class="flex-fill d-flex flex-column align-items-center gap-2 position-relative"
                style="height: 200px;"
              >
                <div class="position-relative w-100 h-100 d-flex align-items-end">
                  <div 
                    class="w-100 bg-primary rounded-top-2 cursor-pointer" 
                    :style="{height: `${(data.count / maxHistogramValue) * 100}%`, minHeight: '4px'}"
                    :title="`${data.label}: ${data.count} appointments`"
                  ></div>
                  <span 
                    class="position-absolute top-0 start-50 translate-middle-x small fw-semibold text-dark"
                    style="top: -1.5rem; white-space: nowrap;"
                    v-if="(data.count / maxHistogramValue) * 100 > 15"
                  >
                    {{ data.count }}
                      </span>
                    </div>
                <span class="small text-secondary fw-medium mt-1">{{ data.label }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- Appointments View -->
        <div v-if="activeMenu === 'appointments'">
          <div class="d-flex align-items-center justify-content-between mb-4">
            <h2 class="fs-3 fw-bold text-dark mb-0">Appointments</h2>
            <div class="d-flex align-items-center gap-3">
              <select 
                v-model="appointmentFilter" 
                @change="fetchAppointments"
                class="form-select form-select-sm"
              >
                <option value="all">All Status</option>
                <option value="booked">Booked</option>
                <option value="completed">Completed</option>
                <option value="cancelled">Cancelled</option>
              </select>
            </div>
          </div>

          <div class="bg-white rounded-3 shadow-sm border overflow-hidden">
            <div class="table-responsive">
              <table class="table mb-0">
                <thead class="bg-primary bg-opacity-10 border-bottom">
                <tr>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Patient</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Doctor</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Department</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Date & Time</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Status</th>
                    <th class="text-start px-4 py-3 small fw-semibold text-dark">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr 
                  v-for="apt in filteredAppointments" 
                  :key="apt.id"
                  :data-appointment-id="apt.id"
                  class="table-row-hover"
                >
                  <td class="px-4 py-3">
                    <div class="fw-medium text-dark">{{ apt.patient_name }}</div>
                  </td>
                  <td class="px-4 py-3 small text-dark">{{ apt.doctor_name }}</td>
                  <td class="px-4 py-3 small text-dark">
                    {{ apt.department || apt.doctor_specialization || 'N/A' }}
                  </td>
                  <td class="px-4 py-3">
                    <div class="small text-dark">{{ formatAppointmentDate(apt.appointment_date) }}</div>
                    <div class="small text-dark">{{ formatAppointmentTime(apt.appointment_time) }}</div>
                  </td>
                  <td class="px-4 py-3">
                    <span :class="[getAppointmentStatusClass(apt.status), 'px-2 py-1 rounded-pill small fw-medium text-dark']">
                      {{ apt.status }}
                    </span>
                  </td>
                  <td class="px-4 py-3">
                    <div class="d-flex gap-2">
                      <button 
                        v-if="apt.status === 'booked'"
                        @click="cancelAppointment(apt.id)"
                        class="text-danger fw-medium small border-0 bg-transparent"
                      >
                        Cancel
                      </button>
                      <button 
                        v-if="apt.status === 'booked'"
                        @click="completeAppointment(apt.id)"
                        class="text-success fw-medium small border-0 bg-transparent"
                      >
                        Complete
                      </button>
                    </div>
                  </td>
                </tr>
                <tr v-if="filteredAppointments.length === 0">
                  <td colspan="6" class="px-4 py-4 text-center text-dark">
                    No appointments found
                  </td>
                </tr>
              </tbody>
            </table>
            </div>
          </div>
        </div>

        <!-- Settings View -->
        <div v-if="activeMenu === 'settings'">
          <h2 class="fs-3 fw-bold text-dark mb-4">Settings</h2>

          <div class="row g-3">
            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Hospital Information</h3>
                <div>
                  <div class="mb-3">
                    <label class="form-label small fw-medium text-dark mb-2">Hospital Name</label>
                    <input type="text" v-model="hospitalName" class="form-control" />
                </div>
                  <div class="mb-3">
                    <label class="form-label small fw-medium text-dark mb-2">Contact Email</label>
                    <input type="email" v-model="contactEmail" class="form-control" />
                </div>
                <div>
                    <label class="form-label small fw-medium text-dark mb-2">Phone Number</label>
                    <input type="tel" v-model="phoneNumber" class="form-control" />
                  </div>
                </div>
              </div>
            </div>

            <div class="col-lg-6">
              <div class="bg-white rounded-3 shadow-sm border p-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Preferences</h3>
                  <div>
                  <div class="d-flex align-items-center justify-content-between mb-3">
                  <div>
                      <p class="fw-medium text-dark mb-0">Dark Mode</p>
                      <p class="small text-secondary mb-0">Switch to dark theme</p>
                  </div>
                    <div class="form-check form-switch">
                      <input type="checkbox" v-model="darkMode" class="form-check-input" role="switch" />
                </div>
                  </div>
                  <div class="d-flex align-items-center justify-content-between">
                <div>
                      <p class="fw-medium text-dark mb-0">Email Notifications</p>
                      <p class="small text-secondary mb-0">Receive email updates</p>
                </div>
                    <div class="form-check form-switch">
                      <input type="checkbox" v-model="emailNotifications" class="form-check-input" role="switch" />
              </div>
            </div>
          </div>
            </div>
          </div>
          </div>
        </div>
      </main>
    </div>

    <!-- Event Modal -->
    <div v-if="showEventModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center" style="z-index: 1050;" @click.self="showEventModal = false">
      <div class="bg-white rounded-3 shadow-lg" style="max-width: 42rem; width: 100%; max-height: 90vh; overflow-y: auto;">
        <div class="p-4 border-bottom position-relative">
          <h3 class="fs-5 fw-semibold text-dark mb-2">Add New Event</h3>
          <p class="text-secondary mb-0">Select event type and add details</p>
          <button @click="showEventModal = false" class="position-absolute top-0 end-0 m-3 text-danger border-0 bg-transparent" aria-label="Close">
            <X style="width: 1.25rem; height: 1.25rem;" />
          </button>
        </div>
        <div class="p-4">
          <!-- Appointments Section -->
          <div class="mb-4">
            <h4 class="fs-5 fw-medium text-dark mb-3">Appointments</h4>
            <div class="mb-3">
              <div v-for="(appt, idx) in appointmentsList" :key="idx" class="d-flex align-items-center justify-content-between p-2 bg-light rounded-2 mb-2">
                <span class="small text-dark">{{ appt }}</span>
                <button class="text-danger small border-0 bg-transparent">Delete</button>
              </div>
            </div>
            <form @submit.prevent="addAppointment">
              <div class="row g-2 mb-2">
                <div class="col-md-4">
                  <input v-model="newAppointment" placeholder="e.g., Dr. Smith Checkup" class="form-control form-control-sm" />
                </div>
                <div class="col-md-4">
                  <input v-model="appointmentDate" type="date" class="form-control form-control-sm" />
                </div>
                <div class="col-md-4">
                  <select v-model="appointmentDay" class="form-select form-select-sm">
                  <option disabled value="">Day</option>
                  <option>Monday</option>
                  <option>Tuesday</option>
                  <option>Wednesday</option>
                  <option>Thursday</option>
                  <option>Friday</option>
                  <option>Saturday</option>
                  <option>Sunday</option>
                </select>
              </div>
              </div>
              <button type="submit" class="w-100 bg-success text-white py-2 rounded-2 border-0">Add Appointment</button>
            </form>
          </div>
          <!-- Meetings Section -->
          <div class="mb-4">
            <h4 class="fs-5 fw-medium text-dark mb-3">Meetings</h4>
            <div class="mb-3">
              <div v-for="(meeting, idx) in meetingsList" :key="'m'+idx" class="d-flex align-items-center justify-content-between p-2 bg-light rounded-2 mb-2">
                <span class="small text-dark">{{ meeting }}</span>
                <button class="text-danger small border-0 bg-transparent">Delete</button>
              </div>
            </div>
            <form @submit.prevent="addMeeting">
              <div class="row g-2 mb-2">
                <div class="col-md-4">
                  <input v-model="newMeeting" placeholder="e.g., Staff Meeting" class="form-control form-control-sm" />
                </div>
                <div class="col-md-4">
                  <input v-model="meetingDate" type="date" class="form-control form-control-sm" />
                </div>
                <div class="col-md-4">
                  <select v-model="meetingDay" class="form-select form-select-sm">
                  <option disabled value="">Day</option>
                  <option>Monday</option>
                  <option>Tuesday</option>
                  <option>Wednesday</option>
                  <option>Thursday</option>
                  <option>Friday</option>
                  <option>Saturday</option>
                  <option>Sunday</option>
                </select>
              </div>
              </div>
              <button type="submit" class="w-100 bg-primary text-white py-2 rounded-2 border-0">Add Meeting</button>
            </form>
          </div>
          <!-- Surgeries Section -->
          <div>
            <h4 class="fs-5 fw-medium text-dark mb-3">Surgeries</h4>
            <div class="mb-3">
              <div v-for="(surgery, idx) in surgeriesList" :key="'s'+idx" class="d-flex align-items-center justify-content-between p-2 bg-light rounded-2 mb-2">
                <span class="small text-dark">{{ surgery }}</span>
                <button class="text-danger small border-0 bg-transparent">Delete</button>
              </div>
            </div>
            <form @submit.prevent="addSurgery">
              <div class="row g-2 mb-2">
                <div class="col-md-4">
                  <input v-model="newSurgery" placeholder="e.g., Knee Replacement" class="form-control form-control-sm" />
                </div>
                <div class="col-md-4">
                  <input v-model="surgeryDate" type="date" class="form-control form-control-sm" />
                </div>
                <div class="col-md-4">
                  <select v-model="surgeryDay" class="form-select form-select-sm">
                  <option disabled value="">Day</option>
                  <option>Monday</option>
                  <option>Tuesday</option>
                  <option>Wednesday</option>
                  <option>Thursday</option>
                  <option>Friday</option>
                  <option>Saturday</option>
                  <option>Sunday</option>
                </select>
              </div>
              </div>
              <button type="submit" class="w-100 bg-warning text-white py-2 rounded-2 border-0">Add Surgery</button>
            </form>
          </div>
        </div>
      </div>
    </div>

    <div 
      v-if="sidebarOpen"
      class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-lg-none" 
      style="z-index: 1020;"
      @click="sidebarOpen = false"
    ></div>

    <!-- Add Doctor Modal -->
    <div v-if="showAddDoctorModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3" style="z-index: 1050;" @click.self="showAddDoctorModal = false">
      <div class="bg-white rounded-3 shadow-lg" style="max-width: 42rem; width: 100%; max-height: 90vh; overflow-y: auto;">
          <div class="p-4 border-bottom position-sticky top-0 bg-white">
            <div class="d-flex align-items-center justify-content-between">
              <h3 class="fs-3 fw-bold text-dark mb-0">{{ editingDoctorId ? 'Edit Doctor' : 'Add New Doctor' }}</h3>
              <button @click="closeDoctorModal" class="text-secondary border-0 bg-transparent">
                <X style="width: 1.5rem; height: 1.5rem;" />
              </button>
            </div>
          </div>
        
        <form @submit.prevent="handleAddDoctor" class="p-4">
          <!-- Name -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Doctor Name *</label>
            <input
              v-model="newDoctor.name"
              type="text"
              required
              placeholder="e.g., Dr. John Smith"
              class="form-control"
            />
          </div>

          <!-- Email -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Email Address *</label>
            <input
              v-model="newDoctor.email"
              type="email"
              :required="!editingDoctorId"
              :disabled="!!editingDoctorId"
              placeholder="doctor@hospital.com"
              class="form-control"
            />
            <p v-if="editingDoctorId" class="small text-secondary mt-1 mb-0">Email cannot be changed</p>
          </div>

          <!-- Password -->
          <div v-if="!editingDoctorId" class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Password</label>
            <input
              v-model="newDoctor.password"
              type="password"
              placeholder="Minimum 8 characters (default: doctor123)"
              minlength="8"
              class="form-control"
            />
            <p class="small text-secondary mt-1 mb-0">Leave empty to use default password: doctor123</p>
          </div>
          <div v-else class="bg-info bg-opacity-10 border border-info rounded-2 p-3 mb-3">
            <p class="small text-info mb-0">Password cannot be changed from here. Use the doctor's settings page to change password.</p>
          </div>

          <!-- Specialization/Category -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Specialization/Category *</label>
            <select
              v-model="newDoctor.specialization"
              required
              class="form-select"
            >
              <option value="">Select Specialization</option>
              <option value="Cardiology">Cardiology</option>
              <option value="Neurology">Neurology</option>
              <option value="Orthopedics">Orthopedics</option>
              <option value="Pediatrics">Pediatrics</option>
              <option value="Dermatology">Dermatology</option>
              <option value="General Medicine">General Medicine</option>
              <option value="Psychiatry">Psychiatry</option>
              <option value="Ophthalmology">Ophthalmology</option>
              <option value="Gynecology">Gynecology</option>
              <option value="Oncology">Oncology</option>
            </select>
          </div>

          <!-- Location -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Location</label>
            <input
              v-model="newDoctor.location"
              type="text"
              placeholder="e.g., Building A, Floor 2, Room 201"
              class="form-control"
            />
          </div>

          <!-- Contact -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Contact Number</label>
            <input
              v-model="newDoctor.contact"
              type="tel"
              placeholder="e.g., +1 234-567-8900"
              class="form-control"
            />
          </div>

          <!-- Consultation Fee -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Consultation Fee ($) *</label>
            <input
              v-model.number="newDoctor.consultation_fee"
              type="number"
              step="0.01"
              min="0"
              required
              placeholder="e.g., 500.00"
              class="form-control"
            />
          </div>

          <!-- Experience Years -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Years of Experience</label>
            <input
              v-model.number="newDoctor.experience_years"
              type="number"
              min="0"
              placeholder="e.g., 10"
              class="form-control"
            />
          </div>

          <!-- Availability Schedule -->
          <div class="mb-3">
            <label class="form-label small fw-medium text-dark mb-2">Availability Schedule *</label>
            <select
              v-model="newDoctor.availability_schedule"
              required
              class="form-select"
            >
              <option value="">Select Availability</option>
              <option value="Mon-Tue 12PM-5PM">Mon-Tue 12PM-5PM</option>
              <option value="Mon-Fri 11AM-6PM">Mon-Fri 11AM-6PM</option>
              <option value="Thu-Sat 10AM-2PM">Thu-Sat 10AM-2PM</option>
              <option value="Wed-Thu 2PM-6PM">Wed-Thu 2PM-6PM</option>
              <option value="Mon-Wed 9AM-5PM">Mon-Wed 9AM-5PM</option>
              <option value="Tue-Fri 8AM-4PM">Tue-Fri 8AM-4PM</option>
              <option value="Mon-Sat 10AM-6PM">Mon-Sat 10AM-6PM</option>
              <option value="Wed-Sun 11AM-7PM">Wed-Sun 11AM-7PM</option>
              <option value="Mon-Fri 9AM-5PM">Mon-Fri 9AM-5PM</option>
              <option value="Tue-Sat 10AM-6PM">Tue-Sat 10AM-6PM</option>
            </select>
            <p class="small text-secondary mt-1 mb-0">Select the doctor's working days and hours</p>
          </div>

          <!-- Error Message -->
          <div v-if="doctorError" class="bg-danger bg-opacity-10 border border-danger text-danger px-3 py-2 rounded-2 mb-3">
            {{ doctorError }}
          </div>

          <!-- Success Message -->
          <div v-if="doctorSuccess" class="bg-success bg-opacity-10 border border-success text-success px-3 py-2 rounded-2 mb-3">
            {{ doctorSuccess }}
          </div>

          <!-- Form Actions -->
          <div class="d-flex gap-2 pt-3">
              <button
                type="button"
                @click="closeDoctorModal"
                class="flex-fill px-3 py-2 border rounded-2 text-dark bg-transparent"
              >
                Cancel
              </button>
              <button
                type="submit"
                :disabled="isAddingDoctor"
                class="flex-fill px-3 py-2 bg-primary text-white rounded-2 border-0"
                :class="{'opacity-50': isAddingDoctor}"
              >
                {{ isAddingDoctor ? (editingDoctorId ? 'Updating...' : 'Adding...') : (editingDoctorId ? 'Update Doctor' : 'Add Doctor') }}
              </button>
          </div>
        </form>
      </div>
    </div>
  </div>

  <!-- Edit Patient Modal -->
  <div v-if="showEditPatientModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3" style="z-index: 1050;" @click.self="showEditPatientModal = false">
    <div class="bg-white rounded-3 shadow-lg" style="max-width: 42rem; width: 100%; max-height: 90vh; overflow-y: auto;">
      <div class="p-4 border-bottom position-sticky top-0 bg-white">
        <div class="d-flex align-items-center justify-content-between">
          <h3 class="fs-3 fw-bold text-dark mb-0">Edit Patient Profile</h3>
          <button @click="closePatientModal" class="text-secondary border-0 bg-transparent">
            <X style="width: 1.5rem; height: 1.5rem;" />
          </button>
        </div>
      </div>
      
      <form @submit.prevent="handleUpdatePatient" class="p-4">
        <!-- Read-only Patient Information -->
        <div class="bg-light p-3 rounded-2 border mb-3">
          <h4 class="small fw-semibold text-dark mb-3">Patient Information (Read-only)</h4>
          <div class="row g-3">
            <div class="col-md-4">
              <label class="small fw-medium text-secondary mb-1">Name</label>
              <p class="small fw-medium text-dark mb-0">{{ editPatient.name || 'N/A' }}</p>
            </div>
            <div class="col-md-4">
              <label class="small fw-medium text-secondary mb-1">Age</label>
              <p class="small fw-medium text-dark mb-0">{{ editPatient.age || 'N/A' }}</p>
            </div>
            <div class="col-md-4">
              <label class="small fw-medium text-secondary mb-1">Gender</label>
              <p class="small fw-medium text-dark mb-0">{{ editPatient.gender || 'N/A' }}</p>
            </div>
          </div>
        </div>
        
        <!-- Disease -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Disease *</label>
          <input
            v-model="editPatient.disease"
            type="text"
            required
            placeholder="e.g., Diabetes, Hypertension"
            class="form-control"
          />
        </div>
        
        <!-- Symptoms -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Symptoms</label>
          <textarea
            v-model="editPatient.symptoms"
            rows="3"
            placeholder="e.g., Headache, Fever, Fatigue"
            class="form-control"
          ></textarea>
          <p class="small text-secondary mt-1 mb-0">Describe the patient's symptoms</p>
        </div>
        
        <!-- Treatment -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Treatment</label>
          <textarea
            v-model="editPatient.treatment"
            rows="3"
            placeholder="e.g., Medication prescribed, therapy sessions"
            class="form-control"
          ></textarea>
          <p class="small text-secondary mt-1 mb-0">Current treatment plan or prescription</p>
        </div>
        
        <!-- Days Admitted and Total Cost -->
        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label small fw-medium text-dark mb-2">Days Admitted</label>
            <input
              v-model.number="editPatient.days_admitted"
              type="number"
              min="0"
              placeholder="e.g., 5"
              class="form-control"
            />
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-medium text-dark mb-2">Total Cost Incurred ($)</label>
            <input
              v-model.number="editPatient.total_cost"
              type="number"
              min="0"
              step="0.01"
              placeholder="e.g., 1500.00"
              class="form-control"
            />
          </div>
        </div>
        
        <!-- Contact -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Contact Number</label>
          <input
            v-model="editPatient.contact"
            type="tel"
            placeholder="e.g., +1 234-567-8900"
            class="form-control"
          />
        </div>
        
        <!-- Address -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Address</label>
          <textarea
            v-model="editPatient.address"
            rows="3"
            placeholder="e.g., 123 Main St, City, State, ZIP"
            class="form-control"
          ></textarea>
        </div>
        
        <!-- Blood Group -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Blood Group</label>
          <select
            v-model="editPatient.blood_group"
            class="form-select"
          >
            <option value="">Select Blood Group</option>
            <option value="A+">A+</option>
            <option value="A-">A-</option>
            <option value="B+">B+</option>
            <option value="B-">B-</option>
            <option value="AB+">AB+</option>
            <option value="AB-">AB-</option>
            <option value="O+">O+</option>
            <option value="O-">O-</option>
          </select>
        </div>
        
        <!-- Allergies -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Allergies</label>
          <textarea
            v-model="editPatient.allergies"
            rows="2"
            placeholder="e.g., Penicillin, Peanuts"
            class="form-control"
          ></textarea>
          <p class="small text-secondary mt-1 mb-0">List any known allergies, separated by commas</p>
        </div>
        
        <!-- Error Message -->
        <div v-if="patientError" class="bg-danger bg-opacity-10 border border-danger text-danger px-3 py-2 rounded-2 mb-3">
          {{ patientError }}
        </div>
        
        <!-- Success Message -->
        <div v-if="patientSuccess" class="bg-success bg-opacity-10 border border-success text-success px-3 py-2 rounded-2 mb-3">
          {{ patientSuccess }}
        </div>
        
        <!-- Form Actions -->
        <div class="d-flex gap-2 pt-3">
          <button
            type="button"
            @click="closePatientModal"
            class="flex-fill px-3 py-2 border rounded-2 text-dark bg-transparent"
          >
            Cancel
          </button>
          <button
            type="submit"
            :disabled="isUpdatingPatient"
            class="flex-fill px-3 py-2 bg-primary text-white rounded-2 border-0"
            :class="{'opacity-50': isUpdatingPatient}"
          >
            {{ isUpdatingPatient ? 'Updating...' : 'Update Patient' }}
          </button>
        </div>
      </form>
    </div>
  </div>

  <!-- Add Patient Modal -->
  <div v-if="showAddPatientModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3" style="z-index: 1050;" @click.self="showAddPatientModal = false">
    <div class="bg-white rounded-3 shadow-lg" style="max-width: 42rem; width: 100%; max-height: 90vh; overflow-y: auto;">
      <div class="p-4 border-bottom position-sticky top-0 bg-white">
        <div class="d-flex align-items-center justify-content-between">
          <h3 class="fs-3 fw-bold text-dark mb-0">Add New Patient</h3>
          <button @click="closeAddPatientModal" class="text-secondary border-0 bg-transparent">
            <X style="width: 1.5rem; height: 1.5rem;" />
          </button>
        </div>
      </div>
      
      <form @submit.prevent="handleAddPatient" class="p-4">
        <!-- Name -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Patient Name *</label>
          <input
            v-model="newPatient.name"
            type="text"
            required
            placeholder="e.g., John Doe"
            class="form-control"
          />
        </div>
        
        <!-- Email -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Email Address *</label>
          <input
            v-model="newPatient.email"
            type="email"
            required
            placeholder="patient@example.com"
            class="form-control"
          />
        </div>
        
        <!-- Password -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Password</label>
          <input
            v-model="newPatient.password"
            type="password"
            placeholder="Minimum 8 characters (default: patient123)"
            minlength="8"
            class="form-control"
          />
          <p class="small text-secondary mt-1 mb-0">Leave empty to use default password: patient123</p>
        </div>
        
        <!-- Age and Gender -->
        <div class="row g-3 mb-3">
          <div class="col-md-6">
            <label class="form-label small fw-medium text-dark mb-2">Age *</label>
            <input
              v-model.number="newPatient.age"
              type="number"
              min="0"
              max="150"
              required
              placeholder="e.g., 35"
              class="form-control"
            />
          </div>
          <div class="col-md-6">
            <label class="form-label small fw-medium text-dark mb-2">Gender *</label>
            <select
              v-model="newPatient.gender"
              required
              class="form-select"
            >
              <option value="">Select Gender</option>
              <option value="Male">Male</option>
              <option value="Female">Female</option>
              <option value="Other">Other</option>
            </select>
          </div>
        </div>
        
        <!-- Contact -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Contact Number</label>
          <input
            v-model="newPatient.contact"
            type="tel"
            placeholder="e.g., +1 234-567-8900"
            class="form-control"
          />
        </div>
        
        <!-- Address -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Address</label>
          <textarea
            v-model="newPatient.address"
            rows="3"
            placeholder="e.g., 123 Main St, City, State, ZIP"
            class="form-control"
          ></textarea>
        </div>
        
        <!-- Blood Group -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Blood Group</label>
          <select
            v-model="newPatient.blood_group"
            class="form-select"
          >
            <option value="">Select Blood Group</option>
            <option value="A+">A+</option>
            <option value="A-">A-</option>
            <option value="B+">B+</option>
            <option value="B-">B-</option>
            <option value="AB+">AB+</option>
            <option value="AB-">AB-</option>
            <option value="O+">O+</option>
            <option value="O-">O-</option>
          </select>
        </div>
        
        <!-- Allergies -->
        <div class="mb-3">
          <label class="form-label small fw-medium text-dark mb-2">Allergies</label>
          <textarea
            v-model="newPatient.allergies"
            rows="2"
            placeholder="e.g., Penicillin, Peanuts"
            class="form-control"
          ></textarea>
          <p class="small text-secondary mt-1 mb-0">List any known allergies, separated by commas</p>
        </div>
        
        <!-- Error Message -->
        <div v-if="patientError" class="bg-danger bg-opacity-10 border border-danger text-danger px-3 py-2 rounded-2 mb-3">
          {{ patientError }}
        </div>
        
        <!-- Success Message -->
        <div v-if="patientSuccess" class="bg-success bg-opacity-10 border border-success text-success px-3 py-2 rounded-2 mb-3">
          {{ patientSuccess }}
        </div>
        
        <!-- Form Actions -->
        <div class="d-flex gap-2 pt-3">
          <button
            type="button"
            @click="closeAddPatientModal"
            class="flex-fill px-3 py-2 border rounded-2 text-dark bg-transparent"
          >
            Cancel
          </button>
          <button
            type="submit"
            :disabled="isAddingPatient"
            class="flex-fill px-3 py-2 bg-primary text-white rounded-2 border-0"
            :class="{'opacity-50': isAddingPatient}"
          >
            {{ isAddingPatient ? 'Adding...' : 'Add Patient' }}
          </button>
        </div>
      </form>
    </div>
  </div>

    <!-- Appointment Details Modal -->
    <div v-if="showAppointmentModal && selectedDate" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-3" style="z-index: 1050;" @click.self="showAppointmentModal = false">
      <div class="bg-white rounded-3 shadow-lg" style="max-width: 48rem; width: 100%; max-height: 90vh; overflow-y: auto;">
        <div class="p-4 border-bottom position-relative">
          <h3 class="fs-5 fw-semibold text-dark mb-2">
            Appointments for {{ formatSelectedDate(selectedDate) }}
          </h3>
          <p class="text-secondary mb-0">{{ appointmentsForSelectedDate.length }} appointment(s)</p>
          <button 
            @click="showAppointmentModal = false" 
            class="position-absolute top-0 end-0 m-3 text-secondary border-0 bg-transparent"
            aria-label="Close"
          >
            <X style="width: 1.5rem; height: 1.5rem;" />
          </button>
        </div>
        <div class="p-4">
          <div v-if="appointmentsForSelectedDate.length === 0" class="text-center py-4 text-secondary">
            <p class="mb-0">No appointments scheduled for this date</p>
          </div>
          <div v-else>
            <div 
              v-for="apt in appointmentsForSelectedDate" 
              :key="apt.id"
              class="border rounded-2 p-3 mb-3 bg-light"
            >
              <div class="d-flex align-items-start justify-content-between mb-3">
                <div class="flex-fill">
                  <div class="d-flex align-items-center gap-3 mb-3">
                    <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center text-white fw-bold" style="width: 3rem; height: 3rem; font-size: 1.125rem;">
                      {{ (apt.patient_name || apt.patient || 'U')[0].toUpperCase() }}
                    </div>
                    <div>
                      <h4 class="fw-bold fs-5 text-dark mb-0">{{ apt.patient_name || apt.patient || 'Unknown Patient' }}</h4>
                      <p class="small text-secondary mb-0">Appointment ID: #{{ apt.id }}</p>
                    </div>
                    <span 
                      :class="[
                        'px-3 py-1 rounded-pill small fw-semibold ms-auto',
                        apt.status === 'booked' ? 'bg-primary bg-opacity-10 text-primary border border-primary' : '',
                        apt.status === 'completed' ? 'bg-success bg-opacity-10 text-success border border-success' : '',
                        apt.status === 'cancelled' ? 'bg-danger bg-opacity-10 text-danger border border-danger' : ''
                      ]"
                    >
                      {{ apt.status || 'booked' }}
                    </span>
                  </div>
                  
                  <!-- Disease/Category - Prominently displayed -->
                  <div class="bg-warning bg-opacity-10 border-start border-warning border-4 p-3 rounded-end-2 mb-3">
                    <div class="d-flex align-items-center gap-2">
                      <svg style="width: 1.25rem; height: 1.25rem;" class="text-warning" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>
                      </svg>
                      <div>
                        <span class="small fw-semibold text-warning text-uppercase">Disease/Category</span>
                        <p class="small fw-bold text-dark mt-1 mb-0">
                          {{ apt.disease_category || apt.reason || apt.diagnosis || 'General Consultation' }}
                        </p>
                      </div>
                    </div>
                  </div>
                  
                  <!-- Appointment Details Grid -->
                  <div class="row g-3 small">
                    <div class="col-md-6 d-flex align-items-start gap-2">
                      <svg style="width: 1.25rem; height: 1.25rem;" class="text-primary mt-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"/>
                      </svg>
                      <div>
                        <span class="fw-semibold text-dark">Doctor:</span>
                        <p class="text-dark mb-0">{{ apt.doctor_name || apt.doctor || 'N/A' }}</p>
                      </div>
                    </div>
                    <div class="col-md-6 d-flex align-items-start gap-2">
                      <svg style="width: 1.25rem; height: 1.25rem;" class="text-primary mt-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
                      </svg>
                      <div>
                        <span class="fw-semibold text-dark">Time:</span>
                        <p class="text-dark mb-0">{{ formatTime(apt.appointment_time) }}</p>
                      </div>
                    </div>
                    <div v-if="apt.doctor_specialization || apt.department" class="col-md-6 d-flex align-items-start gap-2">
                      <svg style="width: 1.25rem; height: 1.25rem;" class="text-primary mt-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"/>
                      </svg>
                      <div>
                        <span class="fw-semibold text-dark">Department:</span>
                        <p class="text-dark mb-0">{{ apt.doctor_specialization || apt.department || 'N/A' }}</p>
                      </div>
                    </div>
                    <div v-if="apt.appointment_type" class="col-md-6 d-flex align-items-start gap-2">
                      <svg style="width: 1.25rem; height: 1.25rem;" class="text-primary mt-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"/>
                      </svg>
                      <div>
                        <span class="fw-semibold text-dark">Type:</span>
                        <p class="text-dark mb-0">{{ apt.appointment_type }}</p>
                      </div>
                    </div>
                  </div>
                  
                  <!-- Additional Information -->
                  <div v-if="apt.reason && !apt.disease_category" class="mt-3 pt-3 border-top">
                    <span class="small fw-semibold text-secondary text-uppercase">Reason/Notes:</span>
                    <p class="small text-dark mt-1 mb-0">{{ apt.reason }}</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="p-4 border-top d-flex justify-content-end">
          <button 
            @click="showAppointmentModal = false"
            class="px-4 py-2 bg-primary text-white rounded-2 border-0"
          >
            Close
          </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'
import api from '../services/api'
import { 
  Heart, Users, DollarSign, Calendar, 
  Stethoscope, Bed, FileText, Activity,
  Settings, Bell, Search, Menu, X,
  TrendingUp, TrendingDown, BarChart3,
  ChevronRight, Filter
} from 'lucide-vue-next'
// Auth
const router = useRouter()
const store = useStore()
const handleLogout = async () => {
  try {
    await store.dispatch('logout')
  } finally {
    router.push('/login')
  }
}

// State
const activeMenu = ref('dashboard')
const sidebarOpen = ref(true)
const selectedPatient = ref(null)
const selectedDoctor = ref(null)
const showEventModal = ref(false)
const appointments = ref([])
const appointmentFilter = ref('all')

// Calendar state
const selectedMonth = ref(new Date().getMonth())
const selectedYear = ref(new Date().getFullYear())
const selectedDate = ref(null)
const showAppointmentModal = ref(false)
const appointmentsForSelectedDate = ref([])
const monthNames = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

// Analytics state
const analyticsTimeRange = ref('month')
const analyticsData = ref({
  totalPatients: 0,
  patientsTreated: 0,
  patientsBooked: 0,
  totalAppointments: 0,
  completedAppointments: 0,
  totalDoctors: 0,
  activeDoctors: 0,
  totalDepartments: 0,
  activeDepartments: 0
})

// Chart dimensions for analytics
const analyticsChartWidth = 600
const analyticsChartHeight = 320
const analyticsPadding = { left: 50, right: 50, top: 50, bottom: 70 }
const analyticsChartAreaWidth = analyticsChartWidth - analyticsPadding.left - analyticsPadding.right
const analyticsChartAreaHeight = analyticsChartHeight - analyticsPadding.top - analyticsPadding.bottom
const showAddDoctorModal = ref(false)
const isAddingDoctor = ref(false)
const editingDoctorId = ref(null)
const doctorError = ref('')
const doctorSuccess = ref('')
const showEditPatientModal = ref(false)
const showAddPatientModal = ref(false)
const isUpdatingPatient = ref(false)
const isAddingPatient = ref(false)
const editingPatientId = ref(null)
const patientError = ref('')
const patientSuccess = ref('')
const editPatient = ref({
  name: '',
  age: '',
  gender: '',
  contact: '',
  address: '',
  blood_group: '',
  allergies: ''
})
const newPatient = ref({
  name: '',
  email: '',
  password: '',
  age: '',
  gender: '',
  contact: '',
  address: '',
  blood_group: '',
  allergies: ''
})
const searchQuery = ref('')
const showSearchResults = ref(false)
const isSearching = ref(false)
const searchResults = ref({
  doctors: [],
  patients: [],
  appointments: []
})
const newDoctor = ref({
  name: '',
  email: '',
  password: '',
  specialization: '',
  location: '',
  contact: '',
  consultation_fee: 0,
  experience_years: 0,
  availability_schedule: ''
})

// Event Modal State
const newAppointment = ref('')
const newMeeting = ref('')
const newSurgery = ref('')
const appointmentDate = ref('')
const appointmentDay = ref('')
const meetingDate = ref('')
const meetingDay = ref('')
const surgeryDate = ref('')
const surgeryDay = ref('')
const appointmentsList = ref(['Dr. Rick Appointment', 'Dr. Smith Checkup'])
const meetingsList = ref(['Dentist Meetup', 'Team Briefing'])
const surgeriesList = ref(['John Surgery', 'Knee Replacement'])
// Reported cases (for line chart)
const selectedReportedCasesDept = ref('Neurology')
const chartW = 400
const chartH = 160
const pad = 12
const maxVal = 50

// Sample data for each department (8 data points representing months/weeks)
const reportedCasesDataByDept = {
  'Neurology': [34.2, 28.5, 32.1, 38.4, 42.6, 39.8, 44.2, 48.6],
  'Cardiology': [45.3, 42.1, 48.7, 52.3, 49.8, 55.2, 58.1, 61.4],
  'Orthopedics': [28.4, 32.6, 29.8, 35.2, 38.9, 36.4, 41.2, 43.7],
  'Pediatrics': [22.5, 25.3, 24.1, 28.7, 31.2, 29.8, 33.4, 36.1],
  'Dermatology': [18.2, 19.5, 21.3, 23.8, 22.4, 25.1, 26.7, 28.3],
  'General Medicine': [52.3, 48.7, 55.2, 58.9, 61.4, 59.2, 64.8, 67.3],
  'Ophthalmology': [15.8, 17.2, 16.5, 19.3, 21.7, 20.4, 23.1, 24.8],
  'Psychiatry': [12.4, 14.1, 13.7, 16.2, 18.5, 17.3, 19.8, 21.4]
}

// Stats for each department (positive and negative cases)
const reportedCasesStatsByDept = {
  'Neurology': { positive: 34.2, negative: 26.4 },
  'Cardiology': { positive: 45.3, negative: 38.7 },
  'Orthopedics': { positive: 28.4, negative: 22.1 },
  'Pediatrics': { positive: 22.5, negative: 18.3 },
  'Dermatology': { positive: 18.2, negative: 14.5 },
  'General Medicine': { positive: 52.3, negative: 41.2 },
  'Ophthalmology': { positive: 15.8, negative: 12.4 },
  'Psychiatry': { positive: 12.4, negative: 9.8 }
}

const reportedCases = ref(reportedCasesDataByDept[selectedReportedCasesDept.value] || reportedCasesDataByDept['Neurology'])

// Get all departments list
const allDepartmentsList = computed(() => {
  const depts = departmentAppointmentData.value.map(d => d.specialization || d.name).filter(Boolean)
  // Add common departments if not already present
  const commonDepts = ['Neurology', 'Cardiology', 'Orthopedics', 'Pediatrics', 'Dermatology', 'General Medicine', 'Ophthalmology', 'Psychiatry']
  const allDepts = [...new Set([...depts, ...commonDepts])].sort()
  return allDepts
})

// Update reported cases data when department changes
const updateReportedCasesData = () => {
  const data = reportedCasesDataByDept[selectedReportedCasesDept.value]
  if (data) {
    reportedCases.value = data
  } else {
    // Generate sample data if department not in predefined list
    reportedCases.value = Array.from({ length: 8 }, () => Math.random() * 30 + 20)
  }
}

// Computed property for stats
const reportedCasesStats = computed(() => {
  const stats = reportedCasesStatsByDept[selectedReportedCasesDept.value]
  if (stats) {
    return stats
  }
  // Calculate from data if not predefined
  const max = Math.max(...reportedCases.value)
  return {
    positive: Math.round(max * 10) / 10,
    negative: Math.round(max * 0.75 * 10) / 10
  }
})

// Calendar computed properties
const availableYears = computed(() => {
  const currentYear = new Date().getFullYear()
  const years = []
  for (let i = currentYear - 2; i <= currentYear + 2; i++) {
    years.push(i)
  }
  return years
})

// Group appointments by date
const appointmentsByDate = computed(() => {
  const grouped = {}
  appointments.value.forEach(apt => {
    if (!apt.appointment_date) return
    const date = new Date(apt.appointment_date)
    const dateKey = date.toISOString().split('T')[0] // YYYY-MM-DD format
    if (!grouped[dateKey]) {
      grouped[dateKey] = []
    }
    grouped[dateKey].push(apt)
  })
  return grouped
})

// Calendar days computation
const calendarDays = computed(() => {
  const year = selectedYear.value
  const month = selectedMonth.value
  const firstDay = new Date(year, month, 1)
  const lastDay = new Date(year, month + 1, 0)
  const daysInMonth = lastDay.getDate()
  const startingDayOfWeek = firstDay.getDay()
  
  const days = []
  const today = new Date()
  today.setHours(0, 0, 0, 0)
  
  // Previous month's trailing days
  const prevMonthLastDay = new Date(year, month, 0).getDate()
  for (let i = startingDayOfWeek - 1; i >= 0; i--) {
    const date = new Date(year, month - 1, prevMonthLastDay - i)
    days.push({
      date: prevMonthLastDay - i,
      isCurrentMonth: false,
      isToday: false,
      isSelected: false,
      hasAppointments: false,
      fullDate: date
    })
  }
  
  // Current month's days
  for (let day = 1; day <= daysInMonth; day++) {
    const date = new Date(year, month, day)
    const dateKey = date.toISOString().split('T')[0]
    const isToday = date.getTime() === today.getTime()
    const isSelected = selectedDate.value && 
      date.toISOString().split('T')[0] === selectedDate.value.toISOString().split('T')[0]
    const hasAppointments = appointmentsByDate.value[dateKey] && appointmentsByDate.value[dateKey].length > 0
    
    days.push({
      date: day,
      isCurrentMonth: true,
      isToday,
      isSelected,
      hasAppointments,
      fullDate: date
    })
  }
  
  // Next month's leading days
  const remainingDays = 42 - days.length
  for (let day = 1; day <= remainingDays; day++) {
    const date = new Date(year, month + 1, day)
    days.push({
      date: day,
      isCurrentMonth: false,
      isToday: false,
      isSelected: false,
      hasAppointments: false,
      fullDate: date
    })
  }
  
  return days
})
const reportedCasesCoords = computed(() => {
  const n = reportedCases.value.length
  if (!n) return []
  const step = n > 1 ? (chartW - pad * 2) / (n - 1) : 0
  return reportedCases.value.map((v, i) => {
    const x = pad + i * step
    const y = pad + (chartH - pad * 2) * (1 - Math.min(v, maxVal) / maxVal)
    return { x, y }
  })
})
const reportedCasesPoints = computed(() => {
  return reportedCasesCoords.value.map(p => `${p.x},${p.y}`).join(' ')
})
const reportedCasesAreaPath = computed(() => {
  if (!reportedCasesCoords.value.length) return ''
  const start = `${reportedCasesCoords.value[0].x},${chartH - pad}`
  const line = reportedCasesCoords.value.map(p => `${p.x},${p.y}`).join(' ')
  const end = `${reportedCasesCoords.value[reportedCasesCoords.value.length - 1].x},${chartH - pad}`
  return `M ${start} L ${line} L ${end} Z`
})

// Dashboard Stats Data
const summaryData = ref([
  { 
    title: 'Total Doctors', 
    value: '0', 
    change: 'Loading...',
    trend: 'up',
    icon: Stethoscope,
    color: 'cyan'
  },
  { 
    title: 'Total Patient', 
    value: '0', 
    change: 'Loading...',
    trend: 'up',
    icon: Users,
    color: 'green'
  },
  { 
    title: 'Total Transaction', 
    value: '$0', 
    change: 'Loading...',
    trend: 'down',
    icon: DollarSign,
    color: 'red'
  },
  { 
    title: 'Total Appointment', 
    value: '0', 
    change: 'Loading...',
    trend: 'up',
    icon: Calendar,
    color: 'blue'
  }
])

const appointmentStats = ref([
  { name: 'This Month', count: 234, color: 'bg-primary' },
  { name: 'This Week', count: 56, color: 'bg-success' },
  { name: 'Upcoming Appointments', count: 23, color: 'bg-warning' },
  { name: 'Completed Appointments', count: 211, color: 'bg-info' },
  { name: 'Total Patients', count: 178, color: 'bg-info' }
])

const roomAvailability = ref([
  { name: 'General Ward', count: 56, color: 'bg-danger bg-opacity-75' },
  { name: 'Private Room', count: 45, color: 'bg-info' },
  { name: 'Semi-private Room', count: 32, color: 'bg-warning' },
  { name: 'Emergency Room', count: 12, color: 'bg-danger' },
  { name: 'ICU', count: 10, color: 'bg-success' },
  { name: 'Operation Theatre', count: 4, color: 'bg-info bg-opacity-75' }
])

// Doctor appointment data for chart
const doctorAppointmentData = ref([])


// Chart dimensions and calculations
const chartWidth = 700
const chartHeight = 300
const chartPadding = { left: 50, right: 50, top: 50, bottom: 70 } // Increased bottom padding for doctor names
const chartAreaWidth = chartWidth - chartPadding.left - chartPadding.right
const chartAreaHeight = chartHeight - chartPadding.top - chartPadding.bottom

// Computed properties for chart
const maxAppointments = computed(() => {
  if (doctorAppointmentData.value.length === 0) return 10
  const max = Math.max(...doctorAppointmentData.value.map(d => d.count || 0))
  // Round up to nearest 10 for better scaling
  return Math.ceil(max / 10) * 10 || 10
})

const yAxisLabels = computed(() => {
  const labels = []
  const steps = 5
  const stepValue = maxAppointments.value / steps
  for (let i = 0; i <= steps; i++) {
    labels.push(Math.round(stepValue * i))
  }
  return labels.reverse()
})

const chartData = computed(() => {
  if (doctorAppointmentData.value.length === 0) return []
  
  const barWidth = 30
  const barSpacing = 10
  const totalBarWidth = barWidth + barSpacing
  const maxBars = Math.min(doctorAppointmentData.value.length, 10) // Limit to 10 doctors for readability
  const availableWidth = chartAreaWidth - 20
  const spacing = maxBars > 1 ? (availableWidth - (maxBars * totalBarWidth)) / (maxBars - 1) : 0
  
  return doctorAppointmentData.value.slice(0, maxBars).map((doctor, index) => {
    const x = chartPadding.left + (index * (totalBarWidth + spacing))
    const height = (doctor.count / maxAppointments.value) * chartAreaHeight
    const y = chartPadding.top + chartAreaHeight - height
    
    return {
      doctorName: doctor.doctor_name || 'Unknown',
      count: doctor.count || 0,
      x: x,
      y: y,
      width: barWidth,
      height: height
    }
  })
})

// Department appointment data from backend
const departmentAppointmentData = ref([])

// Color mapping for departments
const departmentColors = [
  'bg-success', 'bg-warning', 'bg-info', 'bg-primary', 
  'bg-info bg-opacity-75', 'bg-danger bg-opacity-75', 'bg-warning', 'bg-danger',
  'bg-primary bg-opacity-75', 'bg-info', 'bg-warning bg-opacity-75', 'bg-success bg-opacity-75'
]

const departmentStrokeColors = [
  '#4ade80', '#fb923c', '#22d3ee', '#60a5fa',
  '#a78bfa', '#f472b6', '#fbbf24', '#f87171',
  '#818cf8', '#2dd4bf', '#fbbf24', '#84cc16'
]

// Computed property for departments with percentages
const departments = computed(() => {
  if (departmentAppointmentData.value.length === 0) {
    return []
  }
  
  const total = departmentAppointmentData.value.reduce((sum, dept) => sum + (dept.count || 0), 0)
  
  return departmentAppointmentData.value.map((dept, index) => ({
    name: dept.specialization || dept.name || 'Unknown',
    count: dept.count || 0,
    percentage: total > 0 ? Math.round((dept.count / total) * 100) : 0,
    color: departmentColors[index % departmentColors.length],
    strokeColor: departmentStrokeColors[index % departmentStrokeColors.length]
  })).sort((a, b) => b.percentage - a.percentage)
})

// Computed property for donut chart segments
const donutChartSegments = computed(() => {
  if (departments.value.length === 0) return []
  
  const circumference = 2 * Math.PI * 40 // radius is 40
  const total = departments.value.reduce((sum, dept) => sum + dept.count, 0)
  
  let offset = 0
  return departments.value.map((dept, index) => {
    const percentage = total > 0 ? dept.count / total : 0
    const dashArray = `${circumference * percentage} ${circumference}`
    const dashOffset = index === 0 ? 0 : -offset
    
    offset += circumference * percentage
    
    return {
      ...dept,
      dashArray,
      dashOffset
    }
  })
})

// Analytics computed properties
const patientsChartYLabels = computed(() => {
  const max = Math.max(...patientsChartData.value.map(d => Math.max(d.treated, d.booked)), 1)
  const roundedMax = Math.ceil(max / 10) * 10 || 10
  const steps = 5
  const stepValue = roundedMax / steps
  const labels = []
  for (let i = 0; i <= steps; i++) {
    labels.push(Math.round(stepValue * i))
  }
  return labels.reverse()
})

const patientsChartData = computed(() => {
  const data = [
    { label: 'Treated', treated: analyticsData.value.patientsTreated, booked: 0 },
    { label: 'Booked', treated: 0, booked: analyticsData.value.patientsBooked }
  ]
  
  const max = Math.max(...data.map(d => Math.max(d.treated, d.booked)), 1)
  const roundedMax = Math.ceil(max / 10) * 10 || 10
  const barWidth = 40
  const spacing = 30
  
  return data.map((item, idx) => {
    const x = analyticsPadding.left + idx * (barWidth * 2 + spacing + 10)
    const treatedHeight = (item.treated / roundedMax) * analyticsChartAreaHeight
    const bookedHeight = (item.booked / roundedMax) * analyticsChartAreaHeight
    const treatedY = analyticsPadding.top + analyticsChartAreaHeight - treatedHeight
    const bookedY = analyticsPadding.top + analyticsChartAreaHeight - bookedHeight
    
    return {
      ...item,
      x,
      barWidth,
      treatedY,
      bookedY,
      treatedHeight,
      bookedHeight
    }
  })
})

const departmentPieData = computed(() => {
  if (departmentAppointmentData.value.length === 0) return []
  const total = departmentAppointmentData.value.reduce((sum, dept) => sum + (dept.count || 0), 0)
  return departmentAppointmentData.value.map((dept, index) => ({
    name: dept.specialization || dept.name || 'Unknown',
    count: dept.count || 0,
    percentage: total > 0 ? Math.round((dept.count / total) * 100) : 0,
    color: departmentStrokeColors[index % departmentStrokeColors.length]
  })).sort((a, b) => b.percentage - a.percentage).slice(0, 8)
})

const departmentPieSegments = computed(() => {
  if (departmentPieData.value.length === 0) return []
  const circumference = 2 * Math.PI * 40
  const total = departmentPieData.value.reduce((sum, dept) => sum + dept.count, 0)
  
  let offset = 0
  return departmentPieData.value.map((dept) => {
    const percentage = total > 0 ? dept.count / total : 0
    const dashArray = `${circumference * percentage} ${circumference}`
    const dashOffset = offset === 0 ? 0 : -offset
    
    offset += circumference * percentage
    
    return {
      ...dept,
      dashArray,
      dashOffset
    }
  })
})

const doctorsChartYLabels = computed(() => {
  if (doctorAppointmentData.value.length === 0) return [0, 2, 4, 6, 8, 10]
  const max = Math.max(...doctorAppointmentData.value.map(d => d.count || 0), 1)
  const roundedMax = Math.ceil(max / 10) * 10 || 10
  const steps = 5
  const stepValue = roundedMax / steps
  const labels = []
  for (let i = 0; i <= steps; i++) {
    labels.push(Math.round(stepValue * i))
  }
  return labels.reverse()
})

const doctorsChartData = computed(() => {
  if (doctorAppointmentData.value.length === 0) return []
  const max = Math.max(...doctorAppointmentData.value.map(d => d.count || 0), 1)
  const roundedMax = Math.ceil(max / 10) * 10 || 10
  const barWidth = 35
  const maxBars = Math.min(doctorAppointmentData.value.length, 8)
  const spacing = maxBars > 1 ? (analyticsChartAreaWidth - (maxBars * barWidth)) / (maxBars - 1) : 0
  
  return doctorAppointmentData.value.slice(0, maxBars).map((doctor, idx) => {
    const x = analyticsPadding.left + idx * (barWidth + spacing)
    const height = (doctor.count / roundedMax) * analyticsChartAreaHeight
    const y = analyticsPadding.top + analyticsChartAreaHeight - height
    
    return {
      name: doctor.doctor_name || 'Unknown',
      count: doctor.count || 0,
      x,
      y,
      width: barWidth,
      height
    }
  })
})

const timelineData = computed(() => {
  const today = new Date()
  const data = []
  
  if (analyticsTimeRange.value === 'week') {
    for (let i = 6; i >= 0; i--) {
      const date = new Date(today)
      date.setDate(date.getDate() - i)
      const dateKey = date.toISOString().split('T')[0]
      const count = appointmentsByDate.value[dateKey]?.length || 0
      data.push({
        label: date.toLocaleDateString('en-US', { weekday: 'short' }),
        count
      })
    }
  } else if (analyticsTimeRange.value === 'month') {
    const daysInMonth = new Date(today.getFullYear(), today.getMonth() + 1, 0).getDate()
    const step = Math.ceil(daysInMonth / 7)
    for (let i = 0; i < daysInMonth; i += step) {
      const date = new Date(today.getFullYear(), today.getMonth(), i + 1)
      let count = 0
      for (let j = 0; j < step && (i + j) < daysInMonth; j++) {
        const checkDate = new Date(today.getFullYear(), today.getMonth(), i + j + 1)
        const checkKey = checkDate.toISOString().split('T')[0]
        count += appointmentsByDate.value[checkKey]?.length || 0
      }
      data.push({
        label: `W${Math.floor(i / step) + 1}`,
        count
      })
    }
  } else {
    for (let i = 11; i >= 0; i--) {
      const date = new Date(today.getFullYear(), today.getMonth() - i, 1)
      const monthKey = date.toLocaleDateString('en-US', { month: 'short' })
      let count = 0
      const monthStart = new Date(date.getFullYear(), date.getMonth(), 1)
      const monthEnd = new Date(date.getFullYear(), date.getMonth() + 1, 0)
      for (let d = new Date(monthStart); d <= monthEnd; d.setDate(d.getDate() + 1)) {
        const dateKey = d.toISOString().split('T')[0]
        count += appointmentsByDate.value[dateKey]?.length || 0
      }
      data.push({
        label: monthKey,
        count
      })
    }
  }
  
  return data
})

const timelineLabels = computed(() => timelineData.value.map(d => d.label))
const maxTimelineValue = computed(() => Math.max(...timelineData.value.map(d => d.count), 1))

const timelineCoords = computed(() => {
  if (timelineData.value.length === 0) return []
  const step = timelineData.value.length > 1 ? analyticsChartAreaWidth / (timelineData.value.length - 1) : 0
  return timelineData.value.map((d, i) => {
    const x = analyticsPadding.left + i * step
    const y = analyticsPadding.top + analyticsChartAreaHeight - (d.count / maxTimelineValue.value) * analyticsChartAreaHeight
    return { x, y }
  })
})

const timelinePoints = computed(() => {
  return timelineCoords.value.map(p => `${p.x},${p.y}`).join(' ')
})

const timelineAreaPath = computed(() => {
  if (timelineCoords.value.length === 0) return ''
  const start = `${timelineCoords.value[0].x},${analyticsChartHeight - analyticsPadding.bottom}`
  const line = timelineCoords.value.map(p => `${p.x},${p.y}`).join(' ')
  const end = `${timelineCoords.value[timelineCoords.value.length - 1].x},${analyticsChartHeight - analyticsPadding.bottom}`
  return `M ${start} L ${line} L ${end} Z`
})

const appointmentsHistogramData = computed(() => {
  const today = new Date()
  const data = []
  
  if (analyticsTimeRange.value === 'week') {
    for (let i = 6; i >= 0; i--) {
      const date = new Date(today)
      date.setDate(date.getDate() - i)
      const dateKey = date.toISOString().split('T')[0]
      const count = appointmentsByDate.value[dateKey]?.length || 0
      data.push({
        label: date.toLocaleDateString('en-US', { weekday: 'short' }),
        count
      })
    }
  } else if (analyticsTimeRange.value === 'month') {
    const daysInMonth = new Date(today.getFullYear(), today.getMonth() + 1, 0).getDate()
    const weeks = Math.ceil(daysInMonth / 7)
    for (let week = 0; week < weeks; week++) {
      let count = 0
      const weekStart = week * 7 + 1
      const weekEnd = Math.min(weekStart + 6, daysInMonth)
      for (let day = weekStart; day <= weekEnd; day++) {
        const date = new Date(today.getFullYear(), today.getMonth(), day)
        const dateKey = date.toISOString().split('T')[0]
        count += appointmentsByDate.value[dateKey]?.length || 0
      }
      data.push({
        label: `W${week + 1}`,
        count
      })
    }
  } else {
    for (let i = 11; i >= 0; i--) {
      const date = new Date(today.getFullYear(), today.getMonth() - i, 1)
      const monthKey = date.toLocaleDateString('en-US', { month: 'short' })
      let count = 0
      const monthStart = new Date(date.getFullYear(), date.getMonth(), 1)
      const monthEnd = new Date(date.getFullYear(), date.getMonth() + 1, 0)
      for (let d = new Date(monthStart); d <= monthEnd; d.setDate(d.getDate() + 1)) {
        const dateKey = d.toISOString().split('T')[0]
        count += appointmentsByDate.value[dateKey]?.length || 0
      }
      data.push({
        label: monthKey,
        count
      })
    }
  }
  
  return data
})

const maxHistogramValue = computed(() => {
  return Math.max(...appointmentsHistogramData.value.map(d => d.count), 1)
})

const patients = ref([])

const doctors = ref([])

const menuItems = ref([
  { id: 'dashboard', label: 'Dashboard', icon: BarChart3 },
  { id: 'patients', label: 'Patients', icon: Users },
  { id: 'doctors', label: 'Doctors', icon: Stethoscope },
  { id: 'appointments', label: 'Appointments', icon: Calendar },
  { id: 'rooms', label: 'Bedroom', icon: Bed },
  { id: 'analytics', label: 'Analytics', icon: BarChart3 },
  { id: 'settings', label: 'Settings', icon: Settings }
])

// Settings data
const hospitalName = ref('CarePoint Medical Center')
const contactEmail = ref('contact@carepoint.com')
const phoneNumber = ref('+1 (555) 123-4567')
const darkMode = ref(false)
const emailNotifications = ref(true)
const language = ref('English')

// Methods
const handleMenuClick = (menuId) => {
  console.log('Menu clicked:', menuId)
  activeMenu.value = menuId
  sidebarOpen.value = false
  
}

const selectPatient = async (patient) => {
  // Fetch full patient details including admission_date
  try {
    const response = await api.get(`/admin/patients/${patient.id}`)
    const patientData = response.data
    
    // Map the patient data to match the expected structure
    selectedPatient.value = {
      ...patient,
      ...patientData,
      admitted: patientData.admission_date ? formatDate(patientData.admission_date) : 'Not specified',
      disease: patientData.disease || patient.disease || 'Not specified',
      severity: patient.severity || 'Mild',
      status: patientData.is_active ? (patient.status || 'Treatment Ongoing') : 'Blacklisted'
    }
  } catch (error) {
    console.error('Error fetching patient details:', error)
    // Fallback to basic patient data if API call fails
    selectedPatient.value = {
      ...patient,
      admitted: 'Not specified',
      disease: patient.disease || 'Not specified'
    }
  }
  activeMenu.value = 'patient-profile'
}

const selectDoctor = async (doctor) => {
  try {
    // Fetch detailed doctor data with statistics
    const response = await api.get(`/admin/doctors/${doctor.id}`)
    const doctorData = response.data
    
    // Map the API response to match the expected structure
    selectedDoctor.value = {
      id: doctorData.id,
      name: doctorData.name,
      email: doctorData.email,
      specialty: doctorData.specialization,
      specialization: doctorData.specialization,
      contact: doctorData.contact || '',
      location: doctorData.location || '',
      availability: doctorData.availability_schedule || 'Not specified',
      availability_schedule: doctorData.availability_schedule || '',
      consultation_fee: doctorData.consultation_fee || 0,
      experience_years: doctorData.experience_years || 0,
      is_active: doctorData.is_active !== undefined ? doctorData.is_active : true,
      // Statistics from API
      income: doctorData.statistics?.annual_income || 0,
      patients: doctorData.statistics?.total_patients || 0,
      appointments: {
        week: doctorData.statistics?.appointments_this_week || 0,
        month: doctorData.statistics?.appointments_this_month || 0
      },
      statistics: doctorData.statistics || {
        annual_income: 0,
        total_patients: 0,
        appointments_this_month: 0,
        appointments_this_week: 0,
        average_per_day: 0
      }
    }
    activeMenu.value = 'doctor-profile'
  } catch (error) {
    console.error('Error fetching doctor details:', error)
    // Fallback to basic doctor data if API call fails
    selectedDoctor.value = {
      ...doctor,
      income: 0,
      patients: doctor.patients || 0,
      appointments: doctor.appointments || { week: 0, month: 0 },
      statistics: {
        annual_income: 0,
        total_patients: doctor.patients || 0,
        appointments_this_month: doctor.appointments?.month || 0,
        appointments_this_week: doctor.appointments?.week || 0,
        average_per_day: 0
      }
    }
    activeMenu.value = 'doctor-profile'
  }
}

// Open add doctor modal
const openAddDoctorModal = () => {
  editingDoctorId.value = null
  newDoctor.value = {
    name: '',
    email: '',
    password: '',
    specialization: '',
    location: '',
    contact: '',
    consultation_fee: 0,
    experience_years: 0,
    availability_schedule: ''
  }
  doctorError.value = ''
  doctorSuccess.value = ''
  showAddDoctorModal.value = true
}

// Open add patient modal
const openAddPatientModal = () => {
  editingPatientId.value = null
  newPatient.value = {
    name: '',
    email: '',
    password: '',
    age: '',
    gender: '',
    contact: '',
    address: '',
    blood_group: '',
    allergies: ''
  }
  patientError.value = ''
  patientSuccess.value = ''
  showAddPatientModal.value = true
}

// Close add patient modal
const closeAddPatientModal = () => {
  showAddPatientModal.value = false
  newPatient.value = {
    name: '',
    email: '',
    password: '',
    age: '',
    gender: '',
    contact: '',
    address: '',
    blood_group: '',
    allergies: ''
  }
  patientError.value = ''
  patientSuccess.value = ''
}

// Handle add patient
const handleAddPatient = async () => {
  isAddingPatient.value = true
  patientError.value = ''
  patientSuccess.value = ''
  
  try {
    const payload = {
      name: newPatient.value.name.trim(),
      email: newPatient.value.email.trim(),
      password: newPatient.value.password || 'patient123',
      age: parseInt(newPatient.value.age) || null,
      gender: newPatient.value.gender || null,
      contact: newPatient.value.contact.trim() || null,
      address: newPatient.value.address.trim() || null,
      blood_group: newPatient.value.blood_group || null,
      allergies: newPatient.value.allergies.trim() || null
    }
    
    // Validate required fields
    if (!payload.name) {
      patientError.value = 'Patient name is required'
      isAddingPatient.value = false
      return
    }
    if (!payload.email) {
      patientError.value = 'Email is required'
      isAddingPatient.value = false
      return
    }
    if (!payload.age) {
      patientError.value = 'Age is required'
      isAddingPatient.value = false
      return
    }
    if (!payload.gender) {
      patientError.value = 'Gender is required'
      isAddingPatient.value = false
      return
    }
    
    const response = await api.post('/admin/patients', payload)
    patientSuccess.value = 'Patient added successfully!'
    
    // Refresh patients list
    await fetchPatients()
    
    // Refresh dashboard stats
    await fetchDashboardStats()
    
    // Close modal after a short delay
    setTimeout(() => {
      closeAddPatientModal()
    }, 1500)
  } catch (error) {
    console.error('Error adding patient:', error)
    if (error.response && error.response.data && error.response.data.error) {
      patientError.value = error.response.data.error
    } else {
      patientError.value = 'Failed to add patient. Please try again.'
    }
  } finally {
    isAddingPatient.value = false
  }
}

// Open edit patient modal
const openEditPatientModal = async (patient) => {
  editingPatientId.value = patient.id
  patientError.value = ''
  patientSuccess.value = ''
  
  // Fetch full patient details if needed
  try {
    const response = await api.get(`/admin/patients/${patient.id}`)
    const patientData = response.data
    editPatient.value = {
      name: patientData.name || '',
      age: patientData.age || '',
      gender: patientData.gender || '',
      contact: patientData.contact || '',
      address: patientData.address || '',
      blood_group: patientData.blood_group || '',
      allergies: patientData.allergies || '',
      disease: patientData.disease || '',
      symptoms: patientData.symptoms || '',
      treatment: patientData.treatment || '',
      days_admitted: patientData.days_admitted || 0,
      total_cost: patientData.total_cost || 0
    }
    // Update selected patient with full data including is_active
    if (selectedPatient.value && selectedPatient.value.id === patient.id) {
      selectedPatient.value.is_active = patientData.is_active
    }
  } catch (error) {
    // If endpoint doesn't exist, use the data we have
    console.warn('Could not fetch patient details, using provided data:', error)
    editPatient.value = {
      name: patient.name || '',
      age: patient.age || '',
      gender: patient.gender || '',
      contact: patient.contact || '',
      address: patient.address || '',
      blood_group: patient.blood_group || '',
      allergies: patient.allergies || '',
      disease: patient.disease || '',
      symptoms: patient.symptoms || '',
      treatment: patient.treatment || '',
      days_admitted: patient.days || 0,
      total_cost: patient.cost ? parseFloat(patient.cost.replace('$', '')) || 0 : 0
    }
  }
  
  showEditPatientModal.value = true
}

// Close patient modal
const closePatientModal = () => {
  showEditPatientModal.value = false
  editingPatientId.value = null
  editPatient.value = {
    name: '',
    age: '',
    gender: '',
    contact: '',
    address: '',
    blood_group: '',
    allergies: '',
    disease: '',
    symptoms: '',
    treatment: '',
    days_admitted: 0,
    total_cost: 0
  }
  patientError.value = ''
  patientSuccess.value = ''
}

// Handle update patient
const handleUpdatePatient = async () => {
  if (!editingPatientId.value) {
    patientError.value = 'Patient ID is missing'
    return
  }
  
  isUpdatingPatient.value = true
  patientError.value = ''
  patientSuccess.value = ''
  
  try {
    const payload = {
      // Name, age, gender are read-only - not sent in update
      contact: editPatient.value.contact.trim() || null,
      address: editPatient.value.address.trim() || null,
      blood_group: editPatient.value.blood_group || null,
      allergies: editPatient.value.allergies.trim() || null,
      disease: editPatient.value.disease.trim() || null,
      symptoms: editPatient.value.symptoms.trim() || null,
      treatment: editPatient.value.treatment.trim() || null,
      days_admitted: parseInt(editPatient.value.days_admitted) || 0,
      total_cost: parseFloat(editPatient.value.total_cost) || 0
    }
    
    const response = await api.put(`/admin/patients/${editingPatientId.value}`, payload)
    patientSuccess.value = 'Patient updated successfully!'
    
    // Update in-memory patient list so table reflects new values immediately
    const listIndex = patients.value.findIndex(p => p.id === editingPatientId.value)
    if (listIndex !== -1) {
      const updated = { ...patients.value[listIndex] }
      updated.disease = payload.disease || updated.disease
      updated.contact = payload.contact || updated.contact
      updated.address = payload.address || updated.address
      updated.blood_group = payload.blood_group || updated.blood_group
      updated.allergies = payload.allergies || updated.allergies
      updated.days = payload.days_admitted
      updated.cost = payload.total_cost ? `$${payload.total_cost}` : '$0'
      patients.value.splice(listIndex, 1, updated)
    }
    
    // Refresh patient profile view if it's open
    if (selectedPatient.value && selectedPatient.value.id === editingPatientId.value) {
      selectedPatient.value.disease = payload.disease || selectedPatient.value.disease
      selectedPatient.value.contact = payload.contact || selectedPatient.value.contact
      selectedPatient.value.address = payload.address || selectedPatient.value.address
      selectedPatient.value.blood_group = payload.blood_group || selectedPatient.value.blood_group
      selectedPatient.value.allergies = payload.allergies || selectedPatient.value.allergies
      selectedPatient.value.days = payload.days_admitted
      selectedPatient.value.cost = payload.total_cost ? `$${payload.total_cost}` : '$0'
      selectedPatient.value.symptoms = payload.symptoms || selectedPatient.value.symptoms
      selectedPatient.value.treatment = payload.treatment || selectedPatient.value.treatment
    }
    
    // Close modal after a short delay
    setTimeout(() => {
      closePatientModal()
    }, 1500)
  } catch (error) {
    console.error('Error updating patient:', error)
    if (error.response && error.response.data && error.response.data.error) {
      patientError.value = error.response.data.error
    } else {
      patientError.value = 'Failed to update patient. Please try again.'
    }
  } finally {
    isUpdatingPatient.value = false
  }
}

// Open edit doctor modal
const openEditDoctorModal = (doctor) => {
  editingDoctorId.value = doctor.id
  newDoctor.value = {
    name: doctor.name || '',
    email: doctor.email || '', // We'll need to get this from the doctor data
    password: '', // Don't pre-fill password
    specialization: doctor.specialty || doctor.specialization || '',
    location: doctor.location || '',
    contact: doctor.contact || '',
    consultation_fee: doctor.fee || doctor.consultation_fee || 0,
    experience_years: doctor.experience_years || 0,
    availability_schedule: doctor.availability || doctor.availability_schedule || ''
  }
  showAddDoctorModal.value = true
  doctorError.value = ''
  doctorSuccess.value = ''
}

// Close doctor modal and reset
const closeDoctorModal = () => {
  showAddDoctorModal.value = false
  editingDoctorId.value = null
  newDoctor.value = {
    name: '',
    email: '',
    password: '',
    specialization: '',
    location: '',
    contact: '',
    consultation_fee: 0,
    experience_years: 0,
    availability_schedule: ''
  }
  doctorError.value = ''
  doctorSuccess.value = ''
}

const addAppointment = () => {
  if (newAppointment.value.trim()) {
    const datePart = appointmentDate.value ? ` (${appointmentDate.value}${appointmentDay.value ? ', ' + appointmentDay.value : ''})` : ''
    appointmentsList.value.push(newAppointment.value + datePart)
    newAppointment.value = ''
    appointmentDate.value = ''
    appointmentDay.value = ''
  }
}

const addMeeting = () => {
  if (newMeeting.value.trim()) {
    const datePart = meetingDate.value ? ` (${meetingDate.value}${meetingDay.value ? ', ' + meetingDay.value : ''})` : ''
    meetingsList.value.push(newMeeting.value + datePart)
    newMeeting.value = ''
    meetingDate.value = ''
    meetingDay.value = ''
  }
}

const addSurgery = () => {
  if (newSurgery.value.trim()) {
    const datePart = surgeryDate.value ? ` (${surgeryDate.value}${surgeryDay.value ? ', ' + surgeryDay.value : ''})` : ''
    surgeriesList.value.push(newSurgery.value + datePart)
    newSurgery.value = ''
    surgeryDate.value = ''
    surgeryDay.value = ''
  }
}

const getTrendColor = (color) => {
  const colors = {
    cyan: 'text-info',
    green: 'text-success',
    blue: 'text-primary',
    red: 'text-danger'
  }
  return colors[color] || 'text-secondary'
}

const getBgColor = (color) => {
  const colors = {
    cyan: 'bg-info bg-opacity-10',
    green: 'bg-success bg-opacity-10',
    blue: 'bg-primary bg-opacity-10',
    red: 'bg-danger bg-opacity-10'
  }
  return colors[color] || 'bg-secondary bg-opacity-10'
}

const getSeverityClass = (severity) => {
  const classes = {
    Severe: 'bg-danger bg-opacity-10 text-danger',
    Moderate: 'bg-warning bg-opacity-10 text-warning',
    Mild: 'bg-success bg-opacity-10 text-success'
  }
  return classes[severity] || ''
}

const getStatusClass = (status) => {
  const classes = {
    Admitted: 'bg-primary bg-opacity-10 text-primary',
    'Treatment Ongoing': 'bg-warning bg-opacity-10 text-warning',
    Diagnosed: 'bg-info bg-opacity-10 text-info'
  }
  return classes[status] || ''
}


// Calendar methods
const previousMonth = () => {
  if (selectedMonth.value === 0) {
    selectedMonth.value = 11
    selectedYear.value--
  } else {
    selectedMonth.value--
  }
}

const nextMonth = () => {
  if (selectedMonth.value === 11) {
    selectedMonth.value = 0
    selectedYear.value++
  } else {
    selectedMonth.value++
  }
}

const updateCalendar = () => {
  // Calendar will automatically update via computed property
}

const selectDate = (day) => {
  if (!day.isCurrentMonth) return
  
  selectedDate.value = day.fullDate
  const dateKey = day.fullDate.toISOString().split('T')[0]
  appointmentsForSelectedDate.value = appointmentsByDate.value[dateKey] || []
  showAppointmentModal.value = true
}

const formatSelectedDate = (date) => {
  if (!date) return ''
  return date.toLocaleDateString('en-US', { 
    weekday: 'long', 
    year: 'numeric', 
    month: 'long', 
    day: 'numeric' 
  })
}

const formatTime = (timeString) => {
  if (!timeString) return 'N/A'
  try {
    if (typeof timeString === 'string') {
      // Handle HH:MM format
      if (timeString.includes(':')) {
        const parts = timeString.split(':')
        if (parts.length >= 2) {
          const hours = parseInt(parts[0], 10)
          const minutes = parts[1]
          const ampm = hours >= 12 ? 'PM' : 'AM'
          const displayHours = hours % 12 || 12
          return `${displayHours}:${minutes} ${ampm}`
        }
      }
    }
    return timeString
  } catch (error) {
    return timeString
  }
}

// Analytics functions
const fetchAnalyticsData = async () => {
  try {
    // Ensure appointments and dashboard stats are loaded first
    if (appointments.value.length === 0) {
      await fetchAppointments()
    }
    
    const response = await api.get('/admin/dashboard')
    const stats = response.data
    
    // Calculate patients treated (unique patients with completed appointments)
    const today = new Date()
    const weekStart = new Date(today)
    weekStart.setDate(today.getDate() - today.getDay())
    weekStart.setHours(0, 0, 0, 0)
    
    const monthStart = new Date(today.getFullYear(), today.getMonth(), 1)
    const yearStart = new Date(today.getFullYear(), 0, 1)
    
    // Filter appointments based on time range
    let filteredAppointments = appointments.value
    if (analyticsTimeRange.value === 'week') {
      filteredAppointments = appointments.value.filter(apt => {
        if (!apt.appointment_date) return false
        const aptDate = new Date(apt.appointment_date)
        return aptDate >= weekStart
      })
    } else if (analyticsTimeRange.value === 'month') {
      filteredAppointments = appointments.value.filter(apt => {
        if (!apt.appointment_date) return false
        const aptDate = new Date(apt.appointment_date)
        return aptDate >= monthStart
      })
    } else if (analyticsTimeRange.value === 'year') {
      filteredAppointments = appointments.value.filter(apt => {
        if (!apt.appointment_date) return false
        const aptDate = new Date(apt.appointment_date)
        return aptDate >= yearStart
      })
    }
    
    // Calculate unique patients treated (completed appointments)
    const treatedPatients = new Set(
      filteredAppointments
        .filter(apt => apt.status === 'completed')
        .map(apt => apt.patient_id || apt.patient_name || apt.patient)
        .filter(Boolean)
    )
    
    // Calculate booked patients
    const bookedPatients = new Set(
      filteredAppointments
        .filter(apt => apt.status === 'booked')
        .map(apt => apt.patient_id || apt.patient_name || apt.patient)
        .filter(Boolean)
    )
    
    analyticsData.value = {
      totalPatients: stats.total_patients || 0,
      patientsTreated: treatedPatients.size,
      patientsBooked: bookedPatients.size,
      totalAppointments: filteredAppointments.length,
      completedAppointments: filteredAppointments.filter(apt => apt.status === 'completed').length,
      totalDoctors: stats.total_doctors || 0,
      activeDoctors: stats.total_doctors || 0,
      totalDepartments: departmentAppointmentData.value.length || 0,
      activeDepartments: departmentAppointmentData.value.filter(d => d.count > 0).length || 0
    }
  } catch (error) {
    console.error('Error fetching analytics data:', error)
  }
}

// Appointments methods
const fetchAppointments = async () => {
  try {
    const response = await api.get('/admin/appointments')
    appointments.value = response.data
    // Update analytics when appointments are fetched
    if (activeMenu.value === 'analytics') {
      fetchAnalyticsData()
    }
  } catch (error) {
    console.error('Error fetching appointments:', error)
    appointments.value = []
  }
}

const filteredAppointments = computed(() => {
  if (appointmentFilter.value === 'all') {
    return appointments.value
  }
  return appointments.value.filter(apt => apt.status === appointmentFilter.value)
})

const formatNumber = (num) => {
  if (num === null || num === undefined) return '0'
  return new Intl.NumberFormat('en-US').format(num)
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  try {
    const date = new Date(dateString)
    if (isNaN(date.getTime())) return dateString // Return original if invalid date
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric' 
    })
  } catch (error) {
    console.error('Error formatting date:', error)
    return dateString
  }
}

const formatAppointmentDate = (dateString) => {
  if (!dateString) return ''
  try {
    const date = new Date(dateString)
    if (isNaN(date.getTime())) return dateString
    return date.toLocaleDateString('en-US', { 
      year: 'numeric', 
      month: 'short', 
      day: 'numeric' 
    })
  } catch (error) {
    console.error('Error formatting appointment date:', error)
    return dateString
  }
}

const formatAppointmentTime = (timeString) => {
  if (!timeString) return ''
  // Handle both ISO time format and HH:MM format
  if (timeString.includes('T')) {
    const date = new Date(timeString)
    return date.toLocaleTimeString('en-US', { 
      hour: '2-digit', 
      minute: '2-digit',
      hour12: true 
    })
  }
  // If it's already in HH:MM format
  const [hours, minutes] = timeString.split(':')
  const hour = parseInt(hours)
  const ampm = hour >= 12 ? 'PM' : 'AM'
  const displayHour = hour % 12 || 12
  return `${displayHour}:${minutes} ${ampm}`
}

const getAppointmentStatusClass = (status) => {
  const classes = {
    booked: 'bg-primary bg-opacity-10',
    completed: 'bg-success bg-opacity-10',
    cancelled: 'bg-danger bg-opacity-10'
  }
  return classes[status] || 'bg-secondary bg-opacity-10'
}

// Get doctor initial for avatar display
const getDoctorInitial = (name) => {
  if (!name) return '?'
  const parts = name.trim().split(' ')
  if (parts.length > 1) {
    // If name has multiple parts, use first letter of last name
    return parts[parts.length - 1][0].toUpperCase()
  } else {
    // If only one word, use first letter
    return parts[0][0].toUpperCase()
  }
}

const cancelAppointment = async (appointmentId) => {
  if (!confirm('Are you sure you want to cancel this appointment?')) {
    return
  }
  try {
    await api.put(`/appointments/${appointmentId}/cancel`)
    await fetchAppointments()
  } catch (error) {
    console.error('Error cancelling appointment:', error)
    alert('Failed to cancel appointment')
  }
}

const completeAppointment = async (appointmentId) => {
  if (!confirm('Mark this appointment as completed?')) {
    return
  }
  try {
    await api.put(`/appointments/${appointmentId}/complete`)
    await fetchAppointments()
  } catch (error) {
    console.error('Error completing appointment:', error)
    alert('Failed to complete appointment')
  }
}

// Fetch dashboard stats
const fetchDashboardStats = async () => {
  try {
    const response = await api.get('/admin/dashboard')
    const stats = response.data
    
    // Update summary data with real stats
    summaryData.value[0].value = stats.total_doctors?.toString() || '0'
    summaryData.value[0].change = `${stats.total_doctors || 0} Total Doctors`
    
    summaryData.value[1].value = stats.total_patients?.toString() || '0'
    summaryData.value[1].change = `${stats.total_patients || 0} Total Patients`
    
    summaryData.value[3].value = stats.total_appointments?.toString() || '0'
    summaryData.value[3].change = `${stats.total_appointments || 0} Total Appointments`
    
    // Update appointment stats
    appointmentStats.value = [
      { name: 'This Month', count: stats.total_appointments || 0, color: 'bg-primary' },
      { name: 'This Week', count: Math.floor((stats.total_appointments || 0) / 4), color: 'bg-success' },
      { name: 'Upcoming Appointments', count: stats.upcoming_appointments || 0, color: 'bg-warning' },
      { name: 'Completed Appointments', count: stats.completed_appointments || 0, color: 'bg-info' },
      { name: 'Total Patients', count: stats.total_patients || 0, color: 'bg-info' }
    ]
    
    // Update doctor appointment data for chart
    doctorAppointmentData.value = stats.appointments_by_doctor || []
    
    // Update department appointment data for "Most Visited Dept." chart
    departmentAppointmentData.value = stats.appointments_by_specialization || []
    
    // Update analytics if on analytics page
    if (activeMenu.value === 'analytics') {
      fetchAnalyticsData()
    }
  } catch (error) {
    console.error('Error fetching dashboard stats:', error)
  }
}

// Watch for menu changes to fetch data
watch(activeMenu, async (newMenu) => {
  if (newMenu === 'appointments') {
    fetchAppointments()
  } else if (newMenu === 'doctors') {
    fetchDoctors()
  } else if (newMenu === 'patients') {
    fetchPatients()
  } else if (newMenu === 'analytics') {
    // Ensure all data is loaded for analytics
    const loadData = async () => {
      if (appointments.value.length === 0) {
        await fetchAppointments()
      }
      if (departmentAppointmentData.value.length === 0) {
        await fetchDashboardStats()
      }
      fetchAnalyticsData()
    }
    loadData()
  } else if (newMenu === 'dashboard') {
    fetchDashboardStats()
  }
})

// Watch for department changes to update reported cases
watch(selectedReportedCasesDept, () => {
  updateReportedCasesData()
})

// Watch analytics time range to update data
watch(analyticsTimeRange, () => {
  if (activeMenu.value === 'analytics') {
    fetchAnalyticsData()
  }
})

// Watch for department data to initialize selected department
watch(allDepartmentsList, (newList) => {
  if (newList.length > 0 && (!selectedReportedCasesDept.value || !newList.includes(selectedReportedCasesDept.value))) {
    selectedReportedCasesDept.value = newList[0]
    updateReportedCasesData()
  }
}, { immediate: true })

const fetchPatients = async () => {
  try {
    const response = await api.get('/admin/patients')
    const fetchedPatients = response.data
    if (fetchedPatients && fetchedPatients.length > 0) {
      // Map fetched patients to match the expected structure
      patients.value = fetchedPatients.map(p => ({
        id: p.id,
        name: p.name,
        age: p.age || null,
        gender: p.gender || 'Not specified',
        disease: p.disease || 'Not specified', // Use disease from API
        severity: 'Mild', // Default
        status: p.is_active ? 'Treatment Ongoing' : 'Blacklisted',
        is_active: p.is_active, // Store is_active status
        days: p.days_admitted || 0, // Use days_admitted from API
        cost: p.total_cost ? `$${p.total_cost}` : '$0', // Use total_cost from API
        contact: p.contact,
        address: p.address,
        blood_group: p.blood_group,
        allergies: p.allergies,
        email: p.email,
        symptoms: p.symptoms || '',
        treatment: p.treatment || ''
      }))
    } else {
      // If no patients, set to empty array
      patients.value = []
    }
  } catch (error) {
    console.error('Error fetching patients:', error)
    // Set to empty array on error - no fallback to mock data
    patients.value = []
  }
}

// Blacklist/Unblacklist functions
const blacklistDoctor = async (doctorId) => {
  if (!confirm('Are you sure you want to blacklist this doctor? They will not be able to login.')) {
    return
  }
  
  try {
    const response = await api.put(`/admin/doctors/${doctorId}/blacklist`, { is_active: false })
    alert('Doctor blacklisted successfully!')
    
    // Update selected doctor if viewing profile
    if (selectedDoctor.value && selectedDoctor.value.id === doctorId) {
      selectedDoctor.value.is_active = false
    }
    
    // Refresh doctors list
    await fetchDoctors()
    await fetchDashboardStats()
  } catch (error) {
    console.error('Error blacklisting doctor:', error)
    alert(error.response?.data?.error || 'Failed to blacklist doctor')
  }
}

const unblacklistDoctor = async (doctorId) => {
  if (!confirm('Are you sure you want to unblacklist this doctor? They will be able to login again.')) {
    return
  }
  
  try {
    const response = await api.put(`/admin/doctors/${doctorId}/blacklist`, { is_active: true })
    alert('Doctor unblacklisted successfully!')
    
    // Update selected doctor if viewing profile
    if (selectedDoctor.value && selectedDoctor.value.id === doctorId) {
      selectedDoctor.value.is_active = true
    }
    
    // Refresh doctors list
    await fetchDoctors()
    await fetchDashboardStats()
  } catch (error) {
    console.error('Error unblacklisting doctor:', error)
    alert(error.response?.data?.error || 'Failed to unblacklist doctor')
  }
}

const blacklistPatient = async (patientId) => {
  if (!confirm('Are you sure you want to blacklist this patient? They will not be able to login.')) {
    return
  }
  
  try {
    const response = await api.put(`/admin/patients/${patientId}/blacklist`, { is_active: false })
    alert('Patient blacklisted successfully!')
    
    // Update selected patient if viewing profile
    if (selectedPatient.value && selectedPatient.value.id === patientId) {
      selectedPatient.value.is_active = false
    }
    
    // Update patient in the list
    const patientIndex = patients.value.findIndex(p => p.id === patientId)
    if (patientIndex !== -1) {
      patients.value[patientIndex].is_active = false
      patients.value[patientIndex].status = 'Blacklisted'
    }
    
    // Refresh patients list and dashboard stats
    await fetchPatients()
    await fetchDashboardStats()
  } catch (error) {
    console.error('Error blacklisting patient:', error)
    alert(error.response?.data?.error || 'Failed to blacklist patient')
  }
}

const unblacklistPatient = async (patientId) => {
  if (!confirm('Are you sure you want to unblacklist this patient? They will be able to login again.')) {
    return
  }
  
  try {
    const response = await api.put(`/admin/patients/${patientId}/blacklist`, { is_active: true })
    alert('Patient unblacklisted successfully!')
    
    // Update selected patient if viewing profile
    if (selectedPatient.value && selectedPatient.value.id === patientId) {
      selectedPatient.value.is_active = true
    }
    
    // Update patient in the list
    const patientIndex = patients.value.findIndex(p => p.id === patientId)
    if (patientIndex !== -1) {
      patients.value[patientIndex].is_active = true
      patients.value[patientIndex].status = 'Treatment Ongoing'
    }
    
    // Refresh patients list and dashboard stats
    await fetchPatients()
    await fetchDashboardStats()
  } catch (error) {
    console.error('Error unblacklisting patient:', error)
    alert(error.response?.data?.error || 'Failed to unblacklist patient')
  }
}

// Fetch doctors
const fetchDoctors = async () => {
  try {
    const response = await api.get('/admin/doctors')
    doctors.value = response.data.map(doc => ({
      id: doc.id,
      name: doc.name,
      email: doc.email || '',
      specialty: doc.specialization,
      specialization: doc.specialization,
      patients: doc.total_patients || 0,
      appointments: { 
        week: doc.appointments_this_week || 0, 
        month: doc.appointments_this_month || 0 
      },
      availability: doc.availability_schedule || 'Not specified',
      availability_schedule: doc.availability_schedule || '',
      location: doc.location || '',
      contact: doc.contact || '',
      fee: doc.consultation_fee,
      consultation_fee: doc.consultation_fee,
      experience_years: doc.experience_years || 0,
      is_active: doc.is_active !== undefined ? doc.is_active : true
    }))
  } catch (error) {
    console.error('Error fetching doctors:', error)
  }
}

// Handle add doctor
  const handleAddDoctor = async () => {
    doctorError.value = ''
    doctorSuccess.value = ''
    isAddingDoctor.value = true

    // Frontend validation
    if (!newDoctor.value.name || !newDoctor.value.specialization) {
      doctorError.value = 'Name and specialization are required'
      isAddingDoctor.value = false
      return
    }
    
    // Email is only required when creating, not when editing
    if (!editingDoctorId.value && !newDoctor.value.email) {
      doctorError.value = 'Email is required when creating a new doctor'
      isAddingDoctor.value = false
      return
    }

    if (!newDoctor.value.consultation_fee || newDoctor.value.consultation_fee <= 0) {
      doctorError.value = 'Consultation fee is required and must be greater than 0'
      isAddingDoctor.value = false
      return
    }

    if (!newDoctor.value.availability_schedule) {
      doctorError.value = 'Please select an availability schedule'
      isAddingDoctor.value = false
      return
    }

  try {
    // Ensure all values are properly formatted
    const consultationFee = parseFloat(newDoctor.value.consultation_fee)
    if (isNaN(consultationFee) || consultationFee <= 0) {
      doctorError.value = 'Consultation fee must be a valid number greater than 0'
      isAddingDoctor.value = false
      return
    }

    const payload = {
      name: (newDoctor.value.name || '').trim(),
      specialization: newDoctor.value.specialization || '',
      location: (newDoctor.value.location || '').trim() || '',
      contact: (newDoctor.value.contact || '').trim() || '',
      consultation_fee: consultationFee,
      experience_years: parseInt(newDoctor.value.experience_years) || 0,
      availability_schedule: newDoctor.value.availability_schedule || ''
    }
    
    // Only include email and password when creating, not when updating
    if (!editingDoctorId.value) {
      payload.email = (newDoctor.value.email || '').trim()
      payload.password = newDoctor.value.password || 'doctor123'
    }

    console.log('Sending doctor data:', payload)
    console.log('Payload validation:', {
      hasName: !!payload.name,
      hasEmail: !!payload.email,
      hasSpecialization: !!payload.specialization,
      hasFee: payload.consultation_fee > 0,
      hasSchedule: !!payload.availability_schedule
    })

    let response
    if (editingDoctorId.value) {
      // Update existing doctor
      response = await api.put(`/admin/doctors/${editingDoctorId.value}`, payload)
      doctorSuccess.value = 'Doctor updated successfully!'
    } else {
      // Create new doctor
      response = await api.post('/admin/doctors', payload)
      doctorSuccess.value = 'Doctor added successfully!'
    }
    
    // Store the doctor ID before resetting (for refreshing the profile)
    const wasEditing = editingDoctorId.value
    const editedDoctorId = wasEditing

    // Reset form
    newDoctor.value = {
      name: '',
      email: '',
      password: '',
      specialization: '',
      location: '',
      contact: '',
      consultation_fee: 0,
      experience_years: 0,
      availability_schedule: ''
    }
    editingDoctorId.value = null

    // Refresh doctors list and dashboard stats
    await fetchDoctors()
    await fetchDashboardStats()  // Update total doctors count
    
    // If we're on the doctor profile page, refresh the selected doctor
    if (selectedDoctor.value && editedDoctorId === selectedDoctor.value.id) {
      // Find the updated doctor from the refreshed list
      const updatedDoctor = doctors.value.find(d => d.id === selectedDoctor.value.id)
      if (updatedDoctor) {
        selectedDoctor.value = {
          ...selectedDoctor.value,
          name: updatedDoctor.name,
          specialty: updatedDoctor.specialty,
          specialization: updatedDoctor.specialization,
          availability: updatedDoctor.availability,
          availability_schedule: updatedDoctor.availability_schedule,
          location: updatedDoctor.location,
          contact: updatedDoctor.contact,
          fee: updatedDoctor.fee,
          consultation_fee: updatedDoctor.consultation_fee,
          experience_years: updatedDoctor.experience_years
        }
      }
    }

    // Close modal after 1.5 seconds
    setTimeout(() => {
      closeDoctorModal()
      doctorSuccess.value = ''
    }, 1500)

  } catch (error) {
    console.error('Error adding doctor:', error)
    console.error('Error response:', error.response)
    console.error('Error data:', error.response?.data)
    console.error('Error status:', error.response?.status)
    
    // Extract error message
    let errorMessage = 'Failed to add doctor. Please try again.'
    
    if (error.response) {
      // Server responded with error
      const errorData = error.response.data
      
      if (errorData?.error) {
        errorMessage = errorData.error
      } else if (errorData?.message) {
        errorMessage = errorData.message
      } else if (typeof errorData === 'string') {
        errorMessage = errorData
      } else if (error.response.status === 422) {
        errorMessage = errorData?.error || 'Validation error: Please check all required fields (Name, Email, Specialization, Consultation Fee, Availability Schedule) are filled correctly.'
      } else if (error.response.status === 400) {
        errorMessage = errorData?.error || 'Bad request: Please check all required fields are filled.'
      } else {
        errorMessage = `Server error: ${error.response.status} ${error.response.statusText || 'UNPROCESSABLE ENTITY'}`
      }
      
      // Log full error for debugging
      console.error('Full error response:', JSON.stringify(errorData, null, 2))
    } else if (error.request) {
      // Request was made but no response received
      errorMessage = 'No response from server. Please check if the backend is running.'
    } else {
      // Error in setting up the request
      errorMessage = `Request error: ${error.message || 'Unknown error'}`
    }
    
    doctorError.value = errorMessage
  } finally {
    isAddingDoctor.value = false
  }
}

// Search functionality
let searchTimeout = null
const handleSearch = async () => {
  const query = searchQuery.value.trim()
  
  // Clear previous timeout
  if (searchTimeout) {
    clearTimeout(searchTimeout)
  }
  
  // If query is too short, clear results
  if (query.length < 2) {
    searchResults.value = { doctors: [], patients: [], appointments: [] }
    showSearchResults.value = false
    return
  }
  
  // Debounce search - wait 300ms after user stops typing
  searchTimeout = setTimeout(async () => {
    isSearching.value = true
    showSearchResults.value = true
    
    try {
      const response = await api.get('/admin/search', {
        params: { q: query }
      })
      searchResults.value = response.data
    } catch (error) {
      console.error('Search error:', error)
      searchResults.value = { doctors: [], patients: [], appointments: [] }
    } finally {
      isSearching.value = false
    }
  }, 300)
}

// Handle clicking outside search to close results
const handleClickOutside = (event) => {
  // Check if click is outside the search container
  const searchInput = event.target.closest('input[type="text"]')
  const searchDropdown = event.target.closest('.absolute.top-full')
  if (!searchInput && !searchDropdown) {
    showSearchResults.value = false
  }
}

// Select doctor from search results
const selectDoctorFromSearch = (doctor) => {
  const doctorData = {
    id: doctor.id,
    name: doctor.name,
    email: doctor.email,
    specialty: doctor.specialization,
    specialization: doctor.specialization,
    availability: doctor.availability_schedule || 'Not specified',
    availability_schedule: doctor.availability_schedule || '',
    location: doctor.location || '',
    contact: doctor.contact || '',
    fee: doctor.consultation_fee,
    consultation_fee: doctor.consultation_fee,
    patients: 0,
    appointments: { week: 0, month: 0 }
  }
  selectDoctor(doctorData)
  searchQuery.value = ''
  showSearchResults.value = false
}

// Select patient from search results
const selectPatientFromSearch = (patient) => {
  const patientData = {
    id: patient.id,
    name: patient.name,
    email: patient.email,
    age: patient.age,
    gender: patient.gender,
    contact: patient.contact,
    address: patient.address
  }
  selectPatient(patientData)
  searchQuery.value = ''
  showSearchResults.value = false
}

// View appointment from search results
const viewAppointmentFromSearch = (appointment) => {
  activeMenu.value = 'appointments'
  searchQuery.value = ''
  showSearchResults.value = false
  // Scroll to appointment or highlight it
  setTimeout(() => {
    const appointmentElement = document.querySelector(`[data-appointment-id="${appointment.id}"]`)
    if (appointmentElement) {
      appointmentElement.scrollIntoView({ behavior: 'smooth', block: 'center' })
      appointmentElement.classList.add('border', 'border-info', 'border-3')
      setTimeout(() => {
        appointmentElement.classList.remove('border', 'border-info', 'border-3')
      }, 2000)
    }
  }, 100)
}

// Initialize dashboard stats on component mount
onMounted(() => {
  fetchDashboardStats()
  fetchDoctors() // Fetch doctors list on dashboard load
  fetchAppointments() // Fetch appointments for calendar
  // Add click outside listener
  document.addEventListener('click', handleClickOutside)
})

// Cleanup on unmount
onUnmounted(() => {
  document.removeEventListener('click', handleClickOutside)
  if (searchTimeout) {
    clearTimeout(searchTimeout)
  }
})
</script>

<style scoped>
/* Align main content with fixed sidebar on desktop */
@media (min-width: 768px) {
  .admin-main {
    margin-left: 16rem !important;
  }
  
  /* Adjust search container to start after sidebar */
  nav .search-container {
    margin-left: 1rem !important;
  }
  
  /* Ensure sidebar starts below navbar */
  aside {
    top: 4.5rem !important;
    height: calc(100vh - 4.5rem) !important;
  }
}

/* Hover effects for search results */
.search-result-item:hover {
  background-color: rgba(13, 110, 253, 0.1) !important;
}

.search-result-item-success:hover {
  background-color: rgba(25, 135, 84, 0.1) !important;
}

.notification-btn:hover {
  background-color: rgba(13, 110, 253, 0.1) !important;
}

.doctor-item-hover:hover {
  background-color: #f8f9fa !important;
}

.table-row-hover:hover {
  background-color: #f8f9fa !important;
}

.card-hover:hover {
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15) !important;
}

.chart-bar-hover {
  transition: opacity 0.2s ease;
}

.chart-bar-hover:hover {
  opacity: 0.8;
}

.chart-point-hover {
  transition: all 0.2s ease;
}

.chart-point-hover:hover {
  r: 6;
}
</style>