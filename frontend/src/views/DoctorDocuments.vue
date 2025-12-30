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
    
    <main class="flex-fill p-3 px-md-5 pt-5 pt-md-4">
      <!-- Header -->
      <div class="d-flex align-items-center justify-content-between mb-4">
        <div>
          <h1 class="fs-2 fs-md-3 fw-bold text-dark mb-0">Documents</h1>
          <p class="text-secondary mt-1 mb-0">Add diagnosis, treatment notes, and write prescriptions</p>
        </div>
        <button
          @click="showNewDocumentModal = true"
          class="bg-primary text-white border-0 px-3 py-2 rounded-2 d-flex align-items-center gap-2 shadow-sm"
        >
          <span>➕</span>
          <span class="d-none d-sm-inline">New Document</span>
        </button>
      </div>

      <!-- Tabs -->
      <div class="mb-4">
        <div class="d-flex gap-2 bg-light p-1 rounded-2">
          <button 
            :class="['px-3 py-2 rounded-2', activeTab === 'diagnosis' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
            @click="activeTab = 'diagnosis'"
          >
            Diagnosis & Treatment
          </button>
          <button 
            :class="['px-3 py-2 rounded-2', activeTab === 'prescriptions' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
            @click="activeTab = 'prescriptions'"
          >
            Prescriptions
          </button>
        </div>
      </div>

      <!-- Diagnosis & Treatment Tab -->
      <div v-if="activeTab === 'diagnosis'">
        <div v-if="isLoading" class="text-center py-5 text-secondary">
          <p class="mb-0">Loading documents...</p>
        </div>
        <div v-else-if="documents.length === 0" class="text-center py-5 text-secondary">
          <p class="mb-0">No completed appointments found</p>
          <p class="small mt-2 mb-0">Complete appointments will appear here</p>
        </div>
        <div
          v-else
          v-for="doc in documents"
          :key="doc.id"
          class="border-0 shadow-sm rounded-3 bg-white mb-4"
        >
          <div class="border-bottom p-4">
            <div class="d-flex align-items-center justify-content-between">
              <div>
                <h3 class="fs-5 fw-bold text-dark mb-0">{{ doc.patient_name }}</h3>
                <p class="small text-secondary mb-0">{{ formatDate(doc.date) }} at {{ doc.time }}</p>
              </div>
              <div class="d-flex gap-2">
                <button
                  @click="editDocument(doc)"
                  class="text-primary text-decoration-none small px-3 py-1 rounded-2 btn-edit-hover border-0 bg-transparent"
                >
                  Edit
                </button>
                <button
                  @click="addPrescriptionForPatient(doc)"
                  class="text-success btn-add-prescription-hover small px-3 py-1 rounded-3"
                >
                  Add Prescription
                </button>
              </div>
            </div>
          </div>
          <div class="p-4 ps-5 d-flex flex-column gap-3">
            <div>
              <h4 class="small fw-semibold text-dark mb-1">Diagnosis:</h4>
              <p class="small text-secondary mb-0">{{ doc.diagnosis || 'No diagnosis recorded' }}</p>
            </div>
            <div v-if="doc.treatment_notes">
              <h4 class="small fw-semibold text-dark mb-1">Treatment Notes:</h4>
              <p class="small text-secondary mb-0">{{ doc.treatment_notes }}</p>
            </div>
            <div v-if="doc.medicines && doc.medicines.length > 0">
              <h4 class="small fw-semibold text-dark mb-1">Current Prescription:</h4>
              <div class="d-flex flex-column gap-2">
                <div
                  v-for="(med, idx) in doc.medicines"
                  :key="idx"
                  class="p-3 rounded-3 bg-light border"
                >
                  <p class="small fw-semibold mb-1">{{ med.name }}</p>
                  <p class="small text-secondary mb-0">{{ med.amount }}</p>
                  <p v-if="med.instructions" class="small text-secondary mb-0 mt-1">{{ med.instructions }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Prescriptions Tab -->
      <div v-if="activeTab === 'prescriptions'" class="d-flex flex-column gap-4">
        <div v-if="isLoading" class="text-center py-5 text-secondary">
          <p class="mb-0">Loading prescriptions...</p>
        </div>
        <div v-else-if="prescriptions.length === 0" class="text-center py-5 text-secondary">
          <p class="mb-0">No prescriptions found</p>
        </div>
        <div
          v-else
          v-for="prescription in prescriptions"
          :key="prescription.id"
          class="border-0 shadow-sm rounded-3 bg-white"
        >
          <div class="border-bottom p-4">
            <div class="d-flex align-items-center justify-content-between">
              <div>
                <h3 class="fs-5 fw-bold text-dark">{{ prescription.patient_name }}</h3>
                <p class="small text-secondary mb-0">{{ formatDate(prescription.date) }} at {{ prescription.time }}</p>
              </div>
              <button
                @click="editPrescription(prescription)"
                class="text-primary btn-edit-hover small px-3 py-1 rounded-3 border-0 bg-transparent"
              >
                Edit
              </button>
            </div>
          </div>
          <div class="p-4">
            <div v-if="prescription.medicines && prescription.medicines.length > 0" class="d-flex flex-column gap-3">
              <div
                v-for="(med, index) in prescription.medicines"
                :key="index"
                class="p-3 rounded-3 border bg-light"
              >
                <div class="d-flex align-items-start justify-content-between">
                  <div class="flex-fill">
                    <h4 class="fw-semibold text-dark mb-1">{{ med.name }}</h4>
                    <p class="small text-secondary mb-1">
                      Amount: {{ med.amount }}
                    </p>
                    <p v-if="med.instructions" class="small text-secondary mb-0">
                      Instructions: {{ med.instructions }}
                    </p>
                  </div>
                </div>
              </div>
            </div>
            <div v-else class="text-center py-4 text-secondary">
              <p class="mb-0">No medicines in this prescription</p>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- New Document Modal -->
    <div v-if="showNewDocumentModal" class="position-fixed top-0 start-0 end-0 bottom-0 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center" style="z-index: 1050;" @click.self="showNewDocumentModal = false">
      <div class="bg-white rounded-3 shadow-lg w-100 mx-4 p-4" style="max-width: 48rem; max-height: 90vh; overflow-y: auto;" @click.stop>
        <h2 class="fs-5 fw-bold mb-4">
          {{ editingDocument ? 'Update Document' : 'Create New Document' }}
        </h2>
        <form @submit.prevent="saveDocument" class="d-flex flex-column gap-4">
          <div>
            <label class="small fw-medium d-block mb-2">Select Patient *</label>
            <select
              v-model="documentForm.patientId"
              class="form-select"
              required
              :disabled="!!editingDocument"
            >
              <option value="">Select a patient</option>
              <option v-for="patient in patients" :key="patient.id" :value="patient.id">
                {{ patient.name }}
              </option>
            </select>
            <p v-if="editingDocument" class="small text-secondary mt-1 mb-0">
              Editing document for: {{ editingDocument.patient_name }}
            </p>
          </div>
          
          <div v-if="editingDocument">
            <label class="small fw-medium d-block mb-2">Appointment Date</label>
            <p class="small text-secondary mb-0">{{ formatDate(editingDocument.date) }} at {{ editingDocument.time }}</p>
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Diagnosis *</label>
            <textarea
              v-model="documentForm.diagnosis"
              placeholder="Enter diagnosis..."
              class="form-control"
              style="min-height: 120px;"
              required
            ></textarea>
          </div>
          
          <div>
            <label class="small fw-medium d-block mb-2">Treatment Notes</label>
            <textarea
              v-model="documentForm.treatmentNotes"
              placeholder="Enter treatment notes..."
              class="form-control"
              style="min-height: 120px;"
            ></textarea>
          </div>

          <div class="border-top pt-4">
            <h3 class="fw-semibold text-dark mb-4">Prescription</h3>
            <div class="d-flex flex-column gap-3">
              <div
                v-for="(med, index) in documentForm.medicines"
                :key="index"
                class="p-3 rounded-3 border bg-light"
              >
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Medicine Name *</label>
                    <input
                      type="text"
                      v-model="med.name"
                      placeholder="e.g., Paracetamol 500mg"
                      class="form-control"
                      required
                    />
                  </div>
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Amount *</label>
                    <input
                      type="text"
                      v-model="med.amount"
                      placeholder="e.g., 10 tablets"
                      class="form-control"
                      required
                    />
                  </div>
                </div>
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Times Per Day *</label>
                    <select
                      v-model="med.timesPerDay"
                      class="form-select"
                      required
                      @change="updateMedicineTimes(med)"
                    >
                      <option value="1">Once a day</option>
                      <option value="2">Twice a day</option>
                      <option value="3">Three times a day</option>
                      <option value="4">Four times a day</option>
                    </select>
                  </div>
                  <div class="col-md-6">
                    <label class="small fw-medium d-block mb-2">Times</label>
                    <div class="d-flex flex-wrap gap-2">
                      <input
                        v-for="(time, idx) in med.times"
                        :key="idx"
                        type="time"
                        v-model="med.times[idx]"
                        class="form-control"
                        style="width: auto; min-width: 100px;"
                      />
                    </div>
                  </div>
                </div>
                <button
                  type="button"
                  @click="removeMedicine(index)"
                  class="text-danger btn-remove-hover small border-0 bg-transparent"
                  v-if="documentForm.medicines.length > 1"
                >
                  Remove Medicine
                </button>
              </div>
              <button
                type="button"
                @click="addMedicine"
                class="w-100 border border-dashed border-secondary py-3 rounded-3 text-secondary btn-add-medicine-hover"
              >
                + Add Another Medicine
              </button>
            </div>
          </div>
          
          <div class="d-flex gap-2 pt-2">
            <button
              type="submit"
              class="flex-fill bg-primary text-white border-0 py-2 rounded-3"
            >
              {{ editingDocument ? 'Update Document' : 'Save Document' }}
            </button>
            <button
              type="button"
              @click="showNewDocumentModal = false"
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
import { toast } from 'vue3-toastify'

export default {
  name: 'DoctorDocuments',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      activeTab: 'diagnosis',
      showNewDocumentModal: false,
      documentForm: {
        patientId: '',
        diagnosis: '',
        treatmentNotes: '',
        medicines: [
          {
            name: '',
            amount: '',
            timesPerDay: '2',
            times: ['09:00', '21:00']
          }
        ]
      },
      patients: [],
      documents: [],
      prescriptions: [],
      isLoading: false,
      editingDocument: null
    }
  },
  methods: {
    addMedicine() {
      this.documentForm.medicines.push({
        name: '',
        amount: '',
        timesPerDay: '2',
        times: ['09:00', '21:00']
      })
    },
    removeMedicine(index) {
      this.documentForm.medicines.splice(index, 1)
    },
    updateMedicineTimes(med) {
      const timesPerDay = parseInt(med.timesPerDay)
      const defaultTimes = ['09:00', '13:00', '18:00', '21:00']
      med.times = defaultTimes.slice(0, timesPerDay)
    },
    async fetchDocuments() {
      this.isLoading = true
      try {
        const response = await api.get('/doctor/documents')
        if (response.data && Array.isArray(response.data)) {
          this.documents = response.data
          this.prescriptions = response.data.filter(doc => doc.medicines && doc.medicines.length > 0)
          
          // Get unique patients from completed appointments
          const uniquePatients = {}
          response.data.forEach(doc => {
            if (!uniquePatients[doc.patient_id]) {
              uniquePatients[doc.patient_id] = {
                id: doc.patient_id,
                name: doc.patient_name
              }
            }
          })
          this.patients = Object.values(uniquePatients)
        } else {
          this.documents = []
          this.prescriptions = []
          this.patients = []
        }
      } catch (error) {
        console.error('Failed to load documents:', error)
        this.documents = []
        this.prescriptions = []
        this.patients = []
      } finally {
        this.isLoading = false
      }
    },
    async saveDocument() {
      try {
        if (this.editingDocument) {
          // Update existing document
          await api.put(`/doctor/documents/${this.editingDocument.appointment_id}`, {
            diagnosis: this.documentForm.diagnosis,
            treatment_notes: this.documentForm.treatmentNotes,
            medicines: this.documentForm.medicines.map(med => ({
              name: med.name,
              amount: med.amount,
              instructions: med.timesPerDay ? `Take ${med.timesPerDay} times per day` : ''
            }))
          })
        } else {
          // This would create a new treatment for an existing completed appointment
          // For now, we'll just update the existing one
          alert('Please select a patient with a completed appointment to add a new prescription')
          return
        }
        
        toast.success('Document saved successfully!')
        this.showNewDocumentModal = false
        this.resetForm()
        await this.fetchDocuments()
      } catch (error) {
        console.error('Error saving document:', error)
        toast.error(error.response?.data?.error || 'Failed to save document')
      }
    },
    editDocument(doc) {
      this.editingDocument = doc
      this.documentForm = {
        patientId: doc.patient_id,
        diagnosis: doc.diagnosis || '',
        treatmentNotes: doc.treatment_notes || '',
        medicines: doc.medicines && doc.medicines.length > 0 
          ? doc.medicines.map(m => ({
              name: m.name,
              amount: m.amount,
              timesPerDay: '2',
              times: ['09:00', '21:00']
            }))
          : [{
              name: '',
              amount: '',
              timesPerDay: '2',
              times: ['09:00', '21:00']
            }]
      }
      this.activeTab = 'diagnosis'
      this.showNewDocumentModal = true
    },
    addPrescriptionForPatient(doc) {
      this.editingDocument = doc
      this.documentForm = {
        patientId: doc.patient_id,
        diagnosis: doc.diagnosis || '',
        treatmentNotes: doc.treatment_notes || '',
        medicines: doc.medicines && doc.medicines.length > 0
          ? [...doc.medicines.map(m => ({
              name: m.name,
              amount: m.amount,
              timesPerDay: '2',
              times: ['09:00', '21:00']
            })), {
              name: '',
              amount: '',
              timesPerDay: '2',
              times: ['09:00', '21:00']
            }]
          : [{
              name: '',
              amount: '',
              timesPerDay: '2',
              times: ['09:00', '21:00']
            }]
      }
      this.activeTab = 'diagnosis'
      this.showNewDocumentModal = true
    },
    editPrescription(prescription) {
      this.editingDocument = prescription
      this.documentForm = {
        patientId: prescription.patient_id,
        diagnosis: prescription.diagnosis || '',
        treatmentNotes: prescription.treatment_notes || '',
        medicines: prescription.medicines && prescription.medicines.length > 0
          ? prescription.medicines.map(m => ({
              name: m.name,
              amount: m.amount,
              timesPerDay: '2',
              times: ['09:00', '21:00']
            }))
          : [{
              name: '',
              amount: '',
              timesPerDay: '2',
              times: ['09:00', '21:00']
            }]
      }
      this.activeTab = 'prescriptions'
      this.showNewDocumentModal = true
    },
    resetForm() {
      this.editingDocument = null
      this.documentForm = {
        patientId: '',
        diagnosis: '',
        treatmentNotes: '',
        medicines: [
          {
            name: '',
            amount: '',
            timesPerDay: '2',
            times: ['09:00', '21:00']
          }
        ]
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
    closeSidebar() {
      this.sidebarOpen = false
    }
  },
  async mounted() {
    await this.fetchDocuments()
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
.btn-edit-hover:hover {
  background-color: var(--bs-primary) !important;
  color: white !important;
}

.btn-add-prescription-hover:hover {
  text-decoration: underline;
  background-color: var(--bs-success-bg-subtle) !important;
}

.btn-remove-hover:hover {
  color: var(--bs-danger) !important;
  opacity: 0.8;
}

.btn-add-medicine-hover:hover {
  background-color: var(--bs-secondary-bg-subtle) !important;
}

.btn-secondary-hover:hover {
  background-color: var(--bs-secondary-bg-subtle) !important;
}
</style>
