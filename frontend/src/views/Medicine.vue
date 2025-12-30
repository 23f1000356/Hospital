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
          <h1 class="fs-2 fw-bold text-dark mb-0">Medicine & Pharmacy</h1>
          <p class="text-secondary mt-1 mb-0">Manage inventory, prescriptions, and billing</p>
        </div>
        
        <button 
          class="bg-primary text-white border-0 shadow-sm px-3 py-2 rounded-2 d-flex align-items-center gap-2"
          @click="isDialogOpen = true"
        >
          <span>➕</span>
          Add Medicine
        </button>
      </div>

      <!-- Stats Grid -->
      <div class="row g-3 mb-4">
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Total Medicines"
            :value="formatNumber(stats.total_medicines)"
            icon="💊"
            variant="primary"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Out of Stock"
            :value="formatNumber(stats.out_of_stock)"
            icon="📦"
            variant="default"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Low Stock Items"
            :value="formatNumber(stats.low_stock)"
            icon="⚠️"
            variant="accent"
          />
        </div>
        <div class="col-md-6 col-lg-3">
          <StatsCard 
            title="Expiring Soon"
            :value="formatNumber(stats.expiring_soon)"
            icon="📈"
            variant="default"
          />
        </div>
      </div>

      <!-- Tabs -->
      <div>
        <div class="d-flex gap-2 bg-light p-1 rounded-2 mb-4">
          <button 
            :class="['px-3 py-2 rounded-2', activeTab === 'inventory' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
            @click="activeTab = 'inventory'"
          >
            Inventory
          </button>
          <button 
            :class="['px-3 py-2 rounded-2', activeTab === 'prescriptions' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
            @click="activeTab = 'prescriptions'"
          >
            Prescriptions
          </button>
          <button 
            :class="['px-3 py-2 rounded-2', activeTab === 'reports' ? 'bg-white shadow-sm' : 'border-0 bg-transparent']"
            @click="activeTab = 'reports'"
          >
            Reports
          </button>
        </div>

        <!-- Inventory Tab -->
        <div v-if="activeTab === 'inventory'">
          <!-- Search & Filters -->
          <div class="d-flex flex-column flex-md-row gap-3 mb-4">
            <div class="position-relative flex-fill">
              <span class="position-absolute start-0 top-50 translate-middle-y ms-3 text-secondary">🔍</span>
              <input
                type="text"
                v-model="searchQuery"
                @input="handleSearch"
                placeholder="Search medicines by name, batch, or manufacturer..."
                class="form-control ps-5 pe-3"
              />
            </div>
            <select v-model="categoryFilter" @change="fetchMedicines" class="form-select" style="width: 12rem;">
              <option value="all">All Categories</option>
              <option value="tablet">Tablet</option>
              <option value="capsule">Capsule</option>
              <option value="syrup">Syrup</option>
              <option value="injection">Injection</option>
            </select>
            <select v-model="statusFilter" @change="fetchMedicines" class="form-select" style="width: 12rem;">
              <option value="all-status">All Status</option>
              <option value="available">Available</option>
              <option value="low">Low Stock</option>
              <option value="out">Out of Stock</option>
              <option value="expiring">Expiring Soon</option>
            </select>
          </div>

          <!-- Inventory Table -->
          <div class="border-0 shadow-sm rounded-3 bg-white overflow-hidden">
            <div class="table-responsive">
              <table class="table">
                <thead class="border-bottom bg-light">
                  <tr>
                    <th class="text-start small fw-semibold text-dark">Medicine</th>
                    <th class="text-start small fw-semibold text-dark">Category</th>
                    <th class="text-start small fw-semibold text-dark">Batch</th>
                    <th class="text-start small fw-semibold text-dark">Manufacturer</th>
                    <th class="text-start small fw-semibold text-dark">Stock</th>
                    <th class="text-start small fw-semibold text-dark">Price</th>
                    <th class="text-start small fw-semibold text-dark">Expiry</th>
                    <th class="text-start small fw-semibold text-dark">Status</th>
                    <th class="text-start small fw-semibold text-dark">Actions</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-if="isLoading">
                    <td colspan="9" class="text-center text-secondary py-5">
                      Loading medicines...
                    </td>
                  </tr>
                  <tr v-else-if="medicines.length === 0">
                    <td colspan="9" class="text-center text-secondary py-5">
                      No medicines found
                    </td>
                  </tr>
                  <tr 
                    v-else
                    v-for="med in medicines" 
                    :key="med.id"
                    class="table-row-hover"
                  >
                    <td>
                      <div class="fw-medium text-dark">{{ med.name }}</div>
                    </td>
                    <td>
                      <span class="px-2 py-1 small border rounded-2">{{ med.category }}</span>
                    </td>
                    <td class="small text-secondary">{{ med.batch }}</td>
                    <td class="small text-secondary">{{ med.manufacturer }}</td>
                    <td>
                      <div class="small fw-medium text-dark">{{ med.stock }}</div>
                      <div class="small text-secondary">Min: {{ med.minStock }}</div>
                    </td>
                    <td class="small fw-medium text-dark">${{ med.price }}</td>
                    <td class="small text-secondary">{{ med.expiry || 'N/A' }}</td>
                    <td>
                      <span :class="getStatusBadgeClass(med.status)">
                        {{ getStatusText(med.status) }}
                      </span>
                    </td>
                    <td>
                      <div class="d-flex align-items-center gap-2">
                        <button class="text-primary text-decoration-none small border-0 bg-transparent">✏️</button>
                        <button class="text-danger text-decoration-none small border-0 bg-transparent">🗑️</button>
                      </div>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>

        <!-- Prescriptions Tab -->
        <div v-if="activeTab === 'prescriptions'" class="border-0 shadow-sm rounded-3 bg-white">
          <div class="border-bottom p-4">
            <h2 class="fs-5 fw-bold mb-0">My Prescriptions</h2>
            <p class="small text-secondary mt-1 mb-0">Prescriptions from completed appointments</p>
          </div>
          <div class="p-4">
            <div v-if="prescriptions.length === 0" class="text-center py-5 text-secondary">
              <p class="fs-5 mb-2">No prescriptions found</p>
              <p class="small mb-0">Prescriptions will appear here after your appointments are completed</p>
            </div>
            <div v-else>
              <div 
                v-for="presc in prescriptions" 
                :key="presc.id"
                class="p-4 rounded-3 border bg-light mb-3 prescription-card-hover"
              >
                <div class="d-flex align-items-start justify-content-between mb-2">
                  <div class="flex-fill">
                    <h4 class="fw-semibold text-dark mb-0">{{ presc.patient }}</h4>
                    <p class="small text-secondary mt-1 mb-0">Prescribed by {{ presc.doctor }}</p>
                  </div>
                  <span :class="['px-2 py-1 small rounded-2 border-0', presc.status === 'dispensed' ? 'bg-success bg-opacity-10 text-success' : 'bg-warning bg-opacity-10 text-warning']">
                    {{ presc.status === 'dispensed' ? 'Dispensed' : 'Pending' }}
                  </span>
                </div>
                <div class="mb-2">
                  <p class="small text-secondary mb-2">Medicines:</p>
                  <div class="d-flex flex-wrap gap-2">
                    <span 
                      v-for="(med, idx) in presc.medicines" 
                      :key="idx"
                      class="px-2 py-1 small border rounded-2"
                    >
                      {{ med }}
                    </span>
                  </div>
                </div>
                <div class="d-flex align-items-center justify-content-between">
                  <p class="small text-secondary mb-0">Date: {{ formatDate(presc.date) }}</p>
                  <button 
                    v-if="presc.status === 'pending'"
                    class="bg-primary text-white border-0 px-3 py-1 rounded-2 small"
                  >
                    Dispense
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Reports Tab -->
        <div v-if="activeTab === 'reports'" class="row g-3">
          <div class="col-md-6">
            <div class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Low Stock Alert</h2>
              </div>
              <div class="p-4">
                <div class="d-flex flex-column gap-3">
                  <div 
                    v-for="med in lowStockMedicines" 
                    :key="med.id"
                    class="d-flex align-items-center justify-content-between p-3 rounded-3 bg-danger bg-opacity-10 border border-danger"
                  >
                    <div>
                      <p class="fw-medium small text-dark mb-1">{{ med.name }}</p>
                      <p class="small text-secondary mb-0">Current: {{ med.stock }} | Min: {{ med.minStock }}</p>
                    </div>
                    <span class="text-danger fs-4">⚠️</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div class="col-md-6">
            <div class="border-0 shadow-sm rounded-3 bg-white">
              <div class="border-bottom p-4">
                <h2 class="fs-5 fw-bold mb-0">Expiring Soon</h2>
              </div>
              <div class="p-4">
                <div class="d-flex flex-column gap-3">
                  <div 
                    v-for="med in expiringMedicines" 
                    :key="med.id"
                    class="d-flex align-items-center justify-content-between p-3 rounded-3 bg-warning bg-opacity-10 border border-warning"
                  >
                    <div>
                      <p class="fw-medium small text-dark mb-1">{{ med.name }}</p>
                      <p class="small text-secondary mb-0">Expiry: {{ med.expiry }}</p>
                    </div>
                    <span class="text-warning fs-4">⚠️</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- Dialog Modal -->
    <div 
      v-if="isDialogOpen" 
      class="position-fixed top-0 start-0 w-100 h-100 d-flex align-items-center justify-content-center bg-dark bg-opacity-50 px-3"
      style="z-index: 1060;"
      @click.self="isDialogOpen = false"
    >
      <div class="bg-white rounded-3 shadow-lg w-100" style="max-width: 28rem;">
        <div class="p-4">
          <h2 class="fs-4 fw-bold text-dark mb-4">Add New Medicine</h2>
          <div class="d-flex flex-column gap-3">
            <div>
              <label class="small fw-medium d-block mb-2">Medicine Name *</label>
              <input 
                type="text" 
                v-model="medicineForm.name" 
                placeholder="Enter medicine name" 
                class="form-control" 
                required 
              />
            </div>
            <div class="row g-3">
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-2">Category</label>
                <select v-model="medicineForm.category" class="form-select">
                  <option value="">Select</option>
                  <option>Tablet</option>
                  <option>Capsule</option>
                  <option>Syrup</option>
                  <option>Injection</option>
                </select>
              </div>
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-2">Batch Number</label>
                <input 
                  type="text" 
                  v-model="medicineForm.batch" 
                  placeholder="BT2024XXX" 
                  class="form-control" 
                />
              </div>
            </div>
            <div>
              <label class="small fw-medium d-block mb-2">Manufacturer</label>
              <input 
                type="text" 
                v-model="medicineForm.manufacturer" 
                placeholder="Enter manufacturer" 
                class="form-control" 
              />
            </div>
            <div class="row g-3">
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-2">Quantity *</label>
                <input 
                  type="number" 
                  v-model.number="medicineForm.stock" 
                  placeholder="0" 
                  min="0" 
                  class="form-control" 
                  required 
                />
              </div>
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-2">Min Stock</label>
                <input 
                  type="number" 
                  v-model.number="medicineForm.minStock" 
                  placeholder="0" 
                  min="0" 
                  class="form-control" 
                />
              </div>
            </div>
            <div class="row g-3">
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-2">Price ($) *</label>
                <input 
                  type="number" 
                  v-model.number="medicineForm.price" 
                  placeholder="0.00" 
                  min="0" 
                  step="0.01" 
                  class="form-control" 
                  required 
                />
              </div>
              <div class="col-md-6">
                <label class="small fw-medium d-block mb-2">Expiry Date</label>
                <input 
                  type="date" 
                  v-model="medicineForm.expiry" 
                  class="form-control" 
                />
              </div>
            </div>
            <div class="d-flex gap-2 pt-2">
              <button 
                type="button"
                class="flex-fill btn btn-secondary"
                @click="isDialogOpen = false"
              >
                Cancel
              </button>
              <button 
                type="button"
                class="flex-fill btn btn-primary"
                @click="handleAddMedicine"
              >
                Add Medicine
              </button>
            </div>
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
import { toast } from 'vue3-toastify'
import 'vue3-toastify/dist/index.css'

export default {
  name: 'Medicine',
  components: {
    Sidebar,
    StatsCard
  },
  data() {
    return {
      sidebarOpen: false,
      activeTab: 'inventory',
      isDialogOpen: false,
      isLoading: false,
      medicines: [],
      stats: {
        total_medicines: 0,
        out_of_stock: 0,
        low_stock: 0,
        expiring_soon: 0
      },
      searchQuery: '',
      categoryFilter: 'all',
      statusFilter: 'all-status',
      searchTimeout: null,
      medicineForm: {
        name: '',
        category: '',
        batch: '',
        manufacturer: '',
        stock: 0,
        minStock: 0,
        price: 0,
        expiry: ''
      },
      prescriptions: []
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'patient'
    },
    userName() {
      return this.$store.getters.currentUser?.name || 'Patient'
    },
    lowStockMedicines() {
      return this.medicines.filter(m => m.status === 'low' || m.status === 'out')
    },
    expiringMedicines() {
      return this.medicines.filter(m => m.status === 'expiring')
    },
    filteredMedicines() {
      return this.medicines
    }
  },
  methods: {
    formatNumber(num) {
      return new Intl.NumberFormat('en-US').format(num)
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
    async fetchMedicines() {
      this.isLoading = true
      try {
        const params = new URLSearchParams()
        if (this.categoryFilter && this.categoryFilter !== 'all') {
          params.append('category', this.categoryFilter)
        }
        if (this.statusFilter && this.statusFilter !== 'all-status') {
          params.append('status', this.statusFilter)
        }
        if (this.searchQuery) {
          params.append('search', this.searchQuery)
        }
        
        const response = await api.get(`/medicine/?${params.toString()}`)
        this.medicines = response.data.map(med => ({
          ...med,
          expiry: med.expiry ? this.formatDate(med.expiry) : 'N/A'
        }))
      } catch (error) {
        console.error('Error fetching medicines:', error)
        toast.error('Failed to load medicines')
      } finally {
        this.isLoading = false
      }
    },
    async fetchStats() {
      try {
        const response = await api.get('/medicine/stats')
        this.stats = response.data
      } catch (error) {
        console.error('Error fetching medicine stats:', error)
      }
    },
    async fetchPrescriptions() {
      try {
        // Only fetch prescriptions if user is a patient
        if (this.userRole !== 'patient') {
          return
        }
        
        const response = await api.get('/patient/treatment-history')
        if (response.data && Array.isArray(response.data)) {
          // Filter to only show appointments with prescriptions
          const prescriptionsWithMeds = response.data.filter(treatment => 
            treatment.prescription && treatment.prescription.trim() !== ''
          )
          
          // Parse prescription text into medicines array
          this.prescriptions = prescriptionsWithMeds.map(treatment => {
            const medicines = []
            if (treatment.prescription) {
              // Parse prescription text (format: "Medicine Name - Quantity (Instructions)")
              const prescriptionLines = treatment.prescription.split('\n')
              prescriptionLines.forEach(line => {
                if (line.trim()) {
                  const parts = line.split(' - ')
                  if (parts.length >= 2) {
                    const medName = parts[0].trim()
                    const rest = parts[1].trim()
                    // Extract quantity and instructions
                    if (rest.includes('(') && rest.includes(')')) {
                      const quantity = rest.split('(')[0].trim()
                      const instructions = rest.split('(')[1].replace(')', '').trim()
                      medicines.push(`${medName} - ${quantity}${instructions ? ` (${instructions})` : ''}`)
                    } else {
                      medicines.push(`${medName} - ${rest}`)
                    }
                  } else {
                    medicines.push(line.trim())
                  }
                }
              })
            }
            
            return {
              id: treatment.id,
              patient: this.userName || 'You',
              doctor: treatment.doctor_name || 'Doctor',
              medicines: medicines.length > 0 ? medicines : [treatment.prescription],
              date: treatment.date || treatment.appointment_date,
              status: 'pending' // All prescriptions from completed appointments are pending until dispensed
            }
          })
        } else {
          this.prescriptions = []
        }
      } catch (error) {
        console.error('Error fetching prescriptions:', error)
        this.prescriptions = []
      }
    },
    handleSearch() {
      // Debounce search
      if (this.searchTimeout) {
        clearTimeout(this.searchTimeout)
      }
      this.searchTimeout = setTimeout(() => {
        this.fetchMedicines()
      }, 300)
    },
    async handleAddMedicine() {
      if (!this.medicineForm.name || !this.medicineForm.stock || !this.medicineForm.price) {
        toast.warning('Please fill in all required fields (Name, Quantity, Price)')
        return
      }
      
      try {
        await api.post('/medicine/', {
          name: this.medicineForm.name,
          category: this.medicineForm.category,
          batch: this.medicineForm.batch,
          manufacturer: this.medicineForm.manufacturer,
          stock: this.medicineForm.stock,
          minStock: this.medicineForm.minStock,
          price: this.medicineForm.price,
          expiry: this.medicineForm.expiry
        })
        
        toast.success('Medicine added successfully!')
        this.isDialogOpen = false
        this.resetMedicineForm()
        await this.fetchMedicines()
        await this.fetchStats()
      } catch (error) {
        console.error('Error adding medicine:', error)
        toast.error(error.response?.data?.error || 'Failed to add medicine')
      }
    },
    resetMedicineForm() {
      this.medicineForm = {
        name: '',
        category: '',
        batch: '',
        manufacturer: '',
        stock: 0,
        minStock: 0,
        price: 0,
        expiry: ''
      }
    },
    getStatusBadgeClass(status) {
      switch(status) {
        case 'available': return 'px-2 py-1 small rounded-2 border-0 bg-success bg-opacity-10 text-success'
        case 'low': return 'px-2 py-1 small rounded-2 border-0 bg-warning bg-opacity-10 text-warning'
        case 'out': return 'px-2 py-1 small rounded-2 border-0 bg-danger bg-opacity-10 text-danger'
        case 'expiring': return 'px-2 py-1 small rounded-2 border-0 bg-warning bg-opacity-10 text-warning'
        default: return 'px-2 py-1 small rounded-2 border-0 bg-secondary bg-opacity-10 text-secondary'
      }
    },
    getStatusText(status) {
      switch(status) {
        case 'available': return 'Available'
        case 'low': return 'Low Stock'
        case 'out': return 'Out of Stock'
        case 'expiring': return 'Expiring Soon'
        default: return 'Unknown'
      }
    },
    closeSidebar() {
      this.sidebarOpen = false
    }
  },
  async mounted() {
    await this.fetchMedicines()
    await this.fetchStats()
    await this.fetchPrescriptions()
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

.prescription-card-hover:hover {
  box-shadow: 0 0.125rem 0.25rem rgba(0, 0, 0, 0.075) !important;
}
</style>