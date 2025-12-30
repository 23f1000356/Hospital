<template>
  <div class="min-vh-100 bg-light">
    <!-- Navbar (matching Home page) -->
    <nav class="bg-white shadow-sm sticky-top" style="z-index: 1050;">
      <div class="container px-4 py-3 d-flex justify-content-between align-items-center">
        <div class="d-flex align-items-center">
          <svg class="text-primary" style="width: 2.5rem; height: 2.5rem;" fill="currentColor" viewBox="0 0 24 24">
            <path d="M19.5 8.5c0-1.38-1.12-2.5-2.5-2.5s-2.5 1.12-2.5 2.5c0 .37.08.72.24 1.03l-2.1 2.1c-.31-.16-.66-.24-1.03-.24-.37 0-.72.08-1.03.24l-2.1-2.1c.16-.31.24-.66.24-1.03 0-1.38-1.12-2.5-2.5-2.5s-2.5 1.12-2.5 2.5.12 2.5 2.5 2.5c.37 0 .72-.08 1.03-.24l2.1 2.1c-.16.31-.24.66-.24 1.03 0 1.38 1.12 2.5 2.5 2.5s2.5-1.12 2.5-2.5c0-.37-.08-.72-.24-1.03l2.1-2.1c.31.16.66.24 1.03.24 1.38 0 2.5-1.12 2.5-2.5z"/>
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8z"/>
          </svg>
          <span class="fs-3 fw-bold text-primary ms-2">MedCare</span>
        </div>
        <button 
          @click="goBack"
          class="px-4 py-2 rounded-pill text-primary border-0 bg-transparent fw-semibold btn-back-hover"
        >
          Back to Appointments
        </button>
      </div>
    </nav>

    <!-- Payment Modal Container -->
    <div class="container px-4 py-5">
      <div class="mx-auto" style="max-width: 72rem;">
        <!-- Payment Modal Card -->
        <div class="bg-white rounded-3 shadow-lg overflow-hidden">
          <div class="row g-0">
            <!-- Left Side: Payment Form -->
            <div class="col-md-6 p-4 p-md-5 bg-white">
              <!-- Header with Logo and Timer -->
              <div class="d-flex align-items-center justify-content-between mb-4">
                <div class="d-flex align-items-center gap-3">
                  <div class="bg-primary rounded-3 d-flex align-items-center justify-content-center" style="width: 2.5rem; height: 2.5rem;">
                    <span class="text-white fw-bold fs-5">₹</span>
                  </div>
                  <span class="fs-3 fw-bold text-dark">MedCarePay</span>
                </div>
                <div class="d-flex align-items-center gap-2 bg-danger bg-opacity-10 px-3 py-2 rounded-2">
                  <svg class="text-danger" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
                  </svg>
                  <span class="text-danger fw-semibold">{{ formatTimer(timer) }}</span>
                </div>
              </div>

              <!-- Loading State -->
              <div v-if="isLoading" class="text-center py-5">
                <div class="spinner-border text-primary mx-auto mb-3" role="status">
                  <span class="visually-hidden">Loading...</span>
                </div>
                <p class="text-secondary mb-0">Loading appointment details...</p>
              </div>

              <!-- Payment Form -->
              <div v-else-if="appointment">
                <!-- Card Number -->
                <div class="mb-4">
                  <label class="d-block small fw-semibold text-dark mb-2">Card Number</label>
                  <p class="small text-secondary mb-2">Enter the 16-digit card number on the card</p>
                  <div class="position-relative">
                    <input
                      type="text"
                      v-model="cardNumber"
                      @input="formatCardNumber"
                      placeholder="2412 - 7512 - 3412 - 3456"
                      maxlength="19"
                      class="form-control px-3 py-2 border-2"
                      style="font-size: 1.125rem;"
                      required
                    />
                    <div class="position-absolute end-0 top-50 translate-middle-y me-3 d-flex align-items-center gap-2">
                      <button 
                        v-if="cardNumber"
                        @click="cardNumber = ''"
                        class="text-secondary small border-0 bg-transparent btn-edit-hover"
                      >
                        Edit
                      </button>
                      <svg v-if="isCardNumberValid" class="text-success" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/>
                      </svg>
                    </div>
                  </div>
                  <div class="d-flex align-items-center gap-3 mt-3">
                    <img src="https://img.icons8.com/color/32/000000/visa.png" alt="Visa" style="height: 1.5rem;" />
                    <img src="https://img.icons8.com/color/32/000000/mastercard.png" alt="Mastercard" style="height: 1.5rem;" />
                  </div>
                </div>

                <!-- CVV Number -->
                <div class="mb-4">
                  <label class="d-block small fw-semibold text-dark mb-2">CVV Number</label>
                  <p class="small text-secondary mb-2">Enter the 3 or 4 digit number on the card</p>
                  <div class="position-relative">
                    <input
                      type="password"
                      v-model="cvv"
                      @input="formatCVV"
                      placeholder="327"
                      maxlength="4"
                      class="form-control px-3 py-2 border-2"
                      style="font-size: 1.125rem;"
                      required
                    />
                    <div class="position-absolute end-0 top-50 translate-middle-y me-3">
                      <svg class="text-secondary" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm.31-8.86c-1.77-.45-2.34-.94-2.34-1.67 0-.84.79-1.43 2.1-1.43 1.38 0 1.9.66 1.94 1.64h1.71c-.05-1.34-.87-2.57-2.49-2.97V5H10.9v1.69c-1.51.32-2.72 1.3-2.72 2.81 0 1.79 1.49 2.69 3.66 3.21 1.95.46 2.34 1.15 2.34 1.87 0 .53-.39 1.39-2.1 1.39-1.6 0-2.23-.72-2.32-1.64H8.04c.1 1.7 1.36 2.66 2.86 2.97V19h2.34v-1.67c1.52-.29 2.72-1.16 2.72-2.81-.01-1.83-1.49-2.68-3.65-3.21z"/>
                      </svg>
                    </div>
                  </div>
                </div>

                <!-- Expiry Date -->
                <div class="mb-4">
                  <label class="d-block small fw-semibold text-dark mb-2">Expiry Date</label>
                  <p class="small text-secondary mb-2">Enter the expiration date of the card</p>
                  <input
                    type="text"
                    v-model="expiryDate"
                    @input="formatExpiryDate"
                    placeholder="09 / 22"
                    maxlength="7"
                    class="form-control px-3 py-2 border-2"
                    style="font-size: 1.125rem;"
                    required
                  />
                </div>

                <!-- Password -->
                <div class="mb-4">
                  <label class="d-block small fw-semibold text-dark mb-2">Password</label>
                  <p class="small text-secondary mb-2">Enter your Dynamic password</p>
                  <div class="position-relative">
                    <input
                      type="password"
                      v-model="password"
                      placeholder="Enter password"
                      class="form-control px-3 py-2 border-2"
                      style="font-size: 1.125rem;"
                      required
                    />
                    <div class="position-absolute end-0 top-50 translate-middle-y me-3">
                      <svg class="text-secondary" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8zm.31-8.86c-1.77-.45-2.34-.94-2.34-1.67 0-.84.79-1.43 2.1-1.43 1.38 0 1.9.66 1.94 1.64h1.71c-.05-1.34-.87-2.57-2.49-2.97V5H10.9v1.69c-1.51.32-2.72 1.3-2.72 2.81 0 1.79 1.49 2.69 3.66 3.21 1.95.46 2.34 1.15 2.34 1.87 0 .53-.39 1.39-2.1 1.39-1.6 0-2.23-.72-2.32-1.64H8.04c.1 1.7 1.36 2.66 2.86 2.97V19h2.34v-1.67c1.52-.29 2.72-1.16 2.72-2.81-.01-1.83-1.49-2.68-3.65-3.21z"/>
                      </svg>
                    </div>
                  </div>
                </div>

                <!-- Pay Now Button -->
                <button
                  @click="processPayment"
                  :disabled="!isFormValid || isProcessing"
                  class="w-100 bg-primary text-white py-3 rounded-3 fw-bold fs-5 border-0 shadow-lg"
                  :class="{'opacity-50': !isFormValid || isProcessing}"
                >
                  {{ isProcessing ? 'Processing Payment...' : 'Pay Now' }}
                </button>

                <!-- Visit Site Link -->
                <div class="mt-4 text-center">
                  <button @click="goBack" class="text-primary small fw-medium d-flex align-items-center gap-2 mx-auto border-0 bg-transparent">
                    <span>←</span>
                    <span>Back to Appointments</span>
                  </button>
                </div>
              </div>

              <!-- Error State -->
              <div v-else class="text-center py-5">
                <div class="fs-1 mb-3">❌</div>
                <p class="fs-5 text-secondary mb-3">Appointment not found</p>
                <button
                  @click="goBack"
                  class="px-4 py-2 bg-primary text-white rounded-3 border-0"
                >
                  Go Back
                </button>
              </div>
            </div>

            <!-- Right Side: Card Preview & Order Summary -->
            <div class="col-md-6 p-4 p-md-5 bg-info bg-opacity-10">
              <!-- Card Preview -->
              <div class="mb-4">
                <h3 class="fs-5 fw-semibold text-dark mb-3">Card Preview</h3>
                <div class="bg-white rounded-3 p-4 shadow-lg">
                  <div class="d-flex align-items-center justify-content-between mb-4">
                    <div style="width: 3rem; height: 2rem; background: linear-gradient(to right, #111827, #1f2937); border-radius: 0.35rem;"></div>
                    <svg style="width: 2.5rem; height: 2.5rem;" viewBox="0 0 24 24" fill="none">
                      <circle cx="12" cy="12" r="10" fill="#EB001B"/>
                      <circle cx="12" cy="12" r="6" fill="#F79E1B"/>
                    </svg>
                  </div>
                  <div class="mb-4">
                    <p class="h5 fw-bold text-dark mb-2" style="letter-spacing: 0.15em;">
                      {{ cardNumber || '**** **** **** ****' }}
                    </p>
                  </div>
                  <div class="d-flex align-items-center justify-content-between">
                    <div>
                      <p class="small text-secondary mb-1">Card Holder</p>
                      <p class="fw-semibold text-dark mb-0">{{ cardHolder || 'YOUR NAME' }}</p>
                    </div>
                    <div>
                      <p class="small text-secondary mb-1">Expires</p>
                      <p class="fw-semibold text-dark mb-0">{{ expiryDate || 'MM/YY' }}</p>
                    </div>
                  </div>
                </div>
              </div>

              <!-- Order Summary -->
              <div v-if="appointment" class="bg-white rounded-3 p-4 shadow-lg">
                <h3 class="fs-5 fw-bold text-dark mb-3">Order Summary</h3>
                <div class="mb-3">
                  <div class="d-flex justify-content-between small mb-2">
                    <span class="text-secondary">Company:</span>
                    <span class="fw-semibold text-dark">MedCare Hospital</span>
                  </div>
                  <div class="d-flex justify-content-between small mb-2">
                    <span class="text-secondary">Appointment ID:</span>
                    <span class="fw-semibold text-dark">#{{ appointment.id || 'N/A' }}</span>
                  </div>
                  <div class="d-flex justify-content-between small mb-2">
                    <span class="text-secondary">Doctor:</span>
                    <span class="fw-semibold text-dark">{{ appointment.doctor_name || 'N/A' }}</span>
                  </div>
                  <div class="d-flex justify-content-between small mb-2">
                    <span class="text-secondary">Service:</span>
                    <span class="fw-semibold text-dark">Consultation</span>
                  </div>
                  <div class="d-flex justify-content-between small mb-2">
                    <span class="text-secondary">Date:</span>
                    <span class="fw-semibold text-dark">{{ formatDateShort(appointment.appointment_date) }}</span>
                  </div>
                  <div class="d-flex justify-content-between small border-top pt-3">
                    <span class="text-secondary">Consultation Fee:</span>
                    <span class="fw-semibold text-dark">₹500.00</span>
                  </div>
                </div>
                <div class="border-top border-3 border-info pt-3 mt-2">
                  <div class="d-flex justify-content-between align-items-center">
                    <span class="h5 fw-bold text-dark mb-0">Total Amount:</span>
                    <span class="fs-3 fw-bold text-info mb-0">₹500.00</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Success Modal -->
    <div v-if="showSuccessModal" class="position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-4" style="z-index: 1030;">
      <div class="bg-white rounded-4 shadow-lg w-100" style="max-width: 40rem; max-height: 90vh; overflow-y: auto;">
        <!-- Modal Header -->
        <div class="text-white p-4 rounded-top-4" style="background: linear-gradient(to right, #16a34a, #15803d);">
          <div class="d-flex align-items-center justify-content-between">
            <div class="d-flex align-items-center gap-3">
              <div class="bg-white bg-opacity-25 rounded-circle d-flex align-items-center justify-content-center" style="width: 3rem; height: 3rem;">
                <svg style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/>
                </svg>
              </div>
              <div>
                <h2 class="h5 fw-bold mb-1">Appointment Booked Successfully!</h2>
                <p class="small mb-0 opacity-75">Your payment has been processed</p>
              </div>
            </div>
            <button 
              @click="closeSuccessModal"
              class="text-white rounded-circle border-0 p-2 bg-transparent"
            >
              <svg style="width: 1.5rem; height: 1.5rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
              </svg>
            </button>
          </div>
        </div>

        <!-- Modal Body -->
        <div class="p-4 p-md-5">
          <!-- Success Icon -->
          <div class="text-center mb-4 mb-md-5">
            <div class="bg-success bg-opacity-10 rounded-circle d-flex align-items-center justify-content-center mx-auto mb-3" style="width: 5rem; height: 5rem;">
              <svg class="text-success" style="width: 3rem; height: 3rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M9 16.17L4.83 12l-1.42 1.41L9 19 21 7l-1.41-1.41z"/>
              </svg>
            </div>
            <p class="fs-5 text-secondary mb-0">Your appointment has been confirmed!</p>
          </div>

          <!-- Appointment Details -->
          <div v-if="appointment" class="bg-info bg-opacity-10 rounded-3 p-4 mb-4">
            <h3 class="h5 fw-bold text-dark mb-3 d-flex align-items-center gap-2">
              <svg class="text-info" style="width: 1.5rem; height: 1.5rem;" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>
              </svg>
              Appointment Details
            </h3>
            
            <div class="d-flex flex-column gap-3">
              <!-- Appointment ID -->
              <div class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Appointment ID:</span>
                <span class="text-dark fw-bold fs-5">#{{ appointment.id || 'N/A' }}</span>
              </div>

              <!-- Patient Details -->
              <div class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Patient Name:</span>
                <span class="text-dark fw-semibold">{{ appointment.patient_name || 'N/A' }}</span>
              </div>

              <!-- Doctor Details -->
              <div class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Doctor:</span>
                <span class="text-dark fw-semibold">{{ appointment.doctor_name || 'N/A' }}</span>
              </div>

              <!-- Department -->
              <div v-if="appointment.doctor_specialization || appointment.department" class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Department:</span>
                <span class="text-dark fw-semibold">{{ appointment.doctor_specialization || appointment.department }}</span>
              </div>

              <!-- Date -->
              <div class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Date:</span>
                <span class="text-dark fw-semibold">{{ formatDateShort(appointment.appointment_date) }}</span>
              </div>

              <!-- Day Booked -->
              <div class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Day:</span>
                <span class="text-dark fw-semibold">{{ getDayName(appointment.appointment_date) }}</span>
              </div>

              <!-- Time -->
              <div class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Time:</span>
                <span class="text-dark fw-semibold">{{ formatTime(appointment.appointment_time) }}</span>
              </div>

              <!-- Disease/Category -->
              <div v-if="appointment.disease_category || appointment.reason || appointment.diagnosis" class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Disease/Category:</span>
                <span class="text-dark fw-semibold">{{ appointment.disease_category || appointment.diagnosis || appointment.reason || 'General Consultation' }}</span>
              </div>

              <!-- Appointment Type/Reason -->
              <div v-if="appointment.appointment_type" class="d-flex justify-content-between align-items-center py-2 border-bottom border-info-subtle">
                <span class="text-secondary fw-medium">Appointment Type:</span>
                <span class="text-dark fw-semibold">{{ appointment.appointment_type }}</span>
              </div>

              <!-- Payment Amount -->
              <div class="d-flex justify-content-between align-items-center py-3 mt-4 bg-white rounded-3 px-4">
                <span class="text-secondary fw-medium">Amount Paid:</span>
                <span class="text-info fw-bold fs-4">₹500.00</span>
              </div>
            </div>
          </div>

          <!-- Additional Info -->
          <div class="bg-info bg-opacity-10 border-start border-4 border-info p-4 rounded-3 mb-4">
            <div class="d-flex align-items-start">
              <svg class="text-info flex-shrink-0 mt-1 me-3" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm1 15h-2v-2h2v2zm0-4h-2V7h2v6z"/>
              </svg>
              <div>
                <p class="small text-info fw-medium mb-1">Important Reminders:</p>
                <ul class="small text-info d-flex flex-column gap-1 list-unstyled mb-0">
                  <li>• Please arrive 15 minutes before your appointment time</li>
                  <li>• Bring a valid ID and any previous medical records</li>
                  <li>• You will receive a confirmation email shortly</li>
                </ul>
              </div>
            </div>
          </div>

          <!-- Action Buttons -->
          <div class="d-flex gap-3">
            <button
              @click="closeSuccessModal"
              class="flex-fill bg-primary text-white py-3 rounded-3 fw-bold fs-5 border-0 shadow-lg btn-primary-hover"
            >
              Back to Appointments
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../services/api'
import { useRouter, useRoute } from 'vue-router'
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { toast } from 'vue3-toastify'

export default {
  name: 'Payment',
  setup() {
    const router = useRouter()
    const route = useRoute()
    
    const isLoading = ref(false)
    const isProcessing = ref(false)
    const appointment = ref(null)
    const cardNumber = ref('')
    const cvv = ref('')
    const expiryDate = ref('')
    const password = ref('')
    const cardHolder = ref('')
    const timer = ref(300) // 5 minutes in seconds
    const showSuccessModal = ref(false)
    let timerInterval = null
    
    const isCardNumberValid = computed(() => {
      const cleaned = cardNumber.value.replace(/\s/g, '')
      return cleaned.length === 16 && /^\d+$/.test(cleaned)
    })
    
    const isFormValid = computed(() => {
      return isCardNumberValid.value && 
             cvv.value.length >= 3 && 
             expiryDate.value.length === 7 &&
             password.value.length > 0
    })
    
    const formatCardNumber = (event) => {
      // Remove all non-digit characters including spaces and dashes
      let value = event.target.value.replace(/\D/g, '')
      // Limit to 16 digits
      if (value.length > 16) value = value.slice(0, 16)
      // Format with spaces: XXXX - XXXX - XXXX - XXXX
      if (value.length > 0) {
        const formatted = value.match(/.{1,4}/g)?.join(' - ') || value
        cardNumber.value = formatted
      } else {
        cardNumber.value = ''
      }
    }
    
    const formatCVV = (event) => {
      // Only allow digits
      let value = event.target.value.replace(/\D/g, '')
      // Limit to 4 digits (some cards have 4-digit CVV)
      if (value.length > 4) value = value.slice(0, 4)
      cvv.value = value
    }
    
    const formatExpiryDate = (event) => {
      // Remove all non-digit characters
      let value = event.target.value.replace(/\D/g, '')
      // Limit to 4 digits (MMYY)
      if (value.length > 4) value = value.slice(0, 4)
      
      // Format as MM / YY
      if (value.length === 0) {
        expiryDate.value = ''
      } else if (value.length <= 2) {
        expiryDate.value = value
      } else {
        expiryDate.value = value.slice(0, 2) + ' / ' + value.slice(2, 4)
      }
    }
    
    const formatTimer = (seconds) => {
      const mins = Math.floor(seconds / 60)
      const secs = seconds % 60
      return `${String(mins).padStart(2, '0')}:${String(secs).padStart(2, '0')}`
    }
    
    const fetchAppointment = async () => {
      const appointmentId = route.query.appointmentId
      if (!appointmentId) {
        toast.error('No appointment ID provided')
        router.push('/appointments')
        return
      }
      
      isLoading.value = true
      try {
        const response = await api.get(`/appointments/${appointmentId}`)
        appointment.value = response.data
        // Set card holder name from patient name
        if (response.data.patient_name) {
          cardHolder.value = response.data.patient_name.toUpperCase()
        }
      } catch (error) {
        console.error('Error fetching appointment:', error)
        toast.error('Failed to load appointment details')
        router.push('/appointments')
      } finally {
        isLoading.value = false
      }
    }
    
    const processPayment = async () => {
      if (!isFormValid.value) {
        toast.warning('Please fill in all payment details correctly')
        return
      }
      
      isProcessing.value = true
      try {
        // Simulate payment processing
        await new Promise(resolve => setTimeout(resolve, 2000))
        
        // TODO: Call backend API to update payment status
        // await api.put(`/appointments/${appointment.value.id}/payment`, {
        //   payment_status: 'paid',
        //   payment_method: 'card',
        //   transaction_id: generateTransactionId()
        // })
        
        // Show success modal
        showSuccessModal.value = true
        toast.success('Payment completed successfully!')
      } catch (error) {
        console.error('Error processing payment:', error)
        toast.error('Payment failed. Please try again.')
      } finally {
        isProcessing.value = false
      }
    }
    
    const goBack = () => {
      router.push('/appointments')
    }
    
    const closeSuccessModal = () => {
      showSuccessModal.value = false
      router.push('/appointments')
    }
    
    const formatDate = (dateString) => {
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
    }
    
    const formatDateShort = (dateString) => {
      if (!dateString) return 'N/A'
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
    }
    
    const formatTime = (timeString) => {
      if (!timeString) return 'N/A'
      try {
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
        return timeString
      } catch (error) {
        return timeString
      }
    }
    
    const getDayName = (dateString) => {
      if (!dateString) return 'N/A'
      try {
        const date = new Date(dateString)
        const days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
        return days[date.getDay()]
      } catch (error) {
        return 'N/A'
      }
    }
    
    // Timer countdown
    onMounted(() => {
      fetchAppointment()
      
      // Start timer countdown
      timerInterval = setInterval(() => {
        if (timer.value > 0) {
          timer.value--
        } else {
          toast.warning('Payment session expired. Please try again.')
          router.push('/appointments')
        }
      }, 1000)
    })
    
    onUnmounted(() => {
      if (timerInterval) {
        clearInterval(timerInterval)
      }
    })
    
    return {
      isLoading,
      isProcessing,
      appointment,
      cardNumber,
      cvv,
      expiryDate,
      password,
      cardHolder,
      timer,
      isCardNumberValid,
      isFormValid,
      formatCardNumber,
      formatCVV,
      formatExpiryDate,
      formatTimer,
      processPayment,
      goBack,
      formatDate,
      formatDateShort,
      formatTime,
      getDayName,
      showSuccessModal,
      closeSuccessModal
    }
  }
}
</script>

<style scoped>
/* Additional custom styles if needed */
input::placeholder {
  color: #9CA3AF;
  opacity: 0.7;
}

/* Hover effects */
.btn-back-hover:hover {
  background-color: var(--bs-primary) !important;
  color: white !important;
}

.btn-edit-hover:hover {
  color: var(--bs-dark) !important;
}

.btn-primary-hover:hover {
  opacity: 0.9;
}
</style>
