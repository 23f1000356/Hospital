<template>
  <aside 
    :class="[
      'position-fixed start-0 top-0 border-end bg-white',
      isOpen ? '' : 'd-none d-md-block'
    ]"
    style="width: 16rem; height: 100vh; z-index: 1050; overflow-y: auto;"
  >
    <div class="d-flex flex-column h-100">
      <!-- Close Button (Mobile Only) -->
      <button
        @click="$emit('close')"
        class="d-md-none position-absolute top-0 end-0 p-2 rounded-2 m-3 border-0 bg-transparent"
        style="z-index: 1051;"
        aria-label="Close menu"
      >
        <span class="fs-4">✕</span>
      </button>
      
      <!-- Logo -->
      <div class="d-flex align-items-center border-bottom px-4 py-3 flex-shrink-0">
        <div class="d-flex align-items-center gap-2">
          <div class="d-flex align-items-center justify-content-center rounded-3 bg-primary" style="width: 2.5rem; height: 2.5rem;">
            <span class="text-white fs-5">🏥</span>
          </div>
          <div>
            <h2 class="fs-5 fw-bold text-dark mb-0">MedCare</h2>
            <p class="small text-secondary mb-0">Health System</p>
          </div>
        </div>
      </div>

      <!-- Navigation -->
      <nav class="flex-fill p-3 overflow-y-auto">
        <router-link
          v-for="item in menuItems"
          :key="item.path"
          :to="item.path"
          @click="handleNavClick"
          :class="[
            'd-flex align-items-center gap-3 rounded-2 px-3 py-2 small fw-medium text-decoration-none mb-2 nav-link-hover',
            isActive(item.path)
              ? 'bg-primary text-white shadow-sm'
              : 'text-secondary bg-transparent'
          ]"
        >
          <span class="fs-5">{{ item.icon }}</span>
          <span>{{ item.title }}</span>
        </router-link>
      </nav>

      <!-- Footer -->
      <div class="border-top p-3 flex-shrink-0 bg-white">
        <div class="d-flex align-items-center gap-3 rounded-2 bg-light p-3 mb-2">
          <div class="d-flex align-items-center justify-content-center rounded-circle bg-primary bg-opacity-10 flex-shrink-0" style="width: 2.5rem; height: 2.5rem;">
            <span class="text-primary fs-5">👤</span>
          </div>
          <div class="flex-fill" style="min-width: 0;">
            <p class="small fw-medium text-dark text-truncate mb-0">
              {{ userDisplayName }}
            </p>
            <p class="small text-secondary mb-0">{{ role === 'doctor' ? 'Doctor' : role === 'admin' ? 'Administrator' : 'Patient' }}</p>
          </div>
        </div>
        <button
          v-if="role === 'doctor' || role === 'patient'"
          @click="handleLogout"
          class="w-100 d-flex align-items-center justify-content-center gap-2 rounded-2 px-3 py-2 small fw-medium text-danger border border-danger bg-transparent logout-btn"
        >
          <span class="fs-5">🚪</span>
          <span>Logout</span>
        </button>
      </div>
    </div>
  </aside>
</template>

<script>
import { useRoute, useRouter } from 'vue-router'
import { useStore } from 'vuex'
import { computed } from 'vue'

export default {
  name: 'Sidebar',
  props: {
    role: {
      type: String,
      default: 'patient'
    },
    isOpen: {
      type: Boolean,
      default: true
    }
  },
  emits: ['close'],
  setup(props, { emit }) {
    const route = useRoute()
    const router = useRouter()
    const store = useStore()
    
    const menuItems = computed(() => {
      if (props.role === 'admin') {
        return [
          { title: 'Admin Dashboard', icon: '👨‍💼', path: '/dashboard/admin' },
          { title: 'Appointments', icon: '📅', path: '/appointments' },
          { title: 'Pharmacy', icon: '💊', path: '/pharmacy' },
          { title: 'Contact', icon: '✉️', path: '/contact' },
          { title: 'Settings', icon: '⚙️', path: '/settings' },
        ]
      } else if (props.role === 'doctor') {
        return [
          { title: 'Dashboard', icon: '🩺', path: '/dashboard/doctor' },
          { title: 'Appointments', icon: '📅', path: '/doctor/appointments' },
          { title: 'Patients', icon: '👥', path: '/doctor/patients' },
          { title: 'Medications', icon: '💊', path: '/pharmacy' },
          { title: 'Documents', icon: '📄', path: '/doctor/documents' },
          { title: 'Settings', icon: '⚙️', path: '/doctor/settings' },
        ]
      } else {
        return [
          { title: 'Patient Dashboard', icon: '👤', path: '/dashboard/patient' },
          { title: 'Appointments', icon: '📅', path: '/appointments' },
          { title: 'History', icon: '📋', path: '/patient/history' },
          { title: 'Pharmacy', icon: '💊', path: '/pharmacy' },
          { title: 'Contact', icon: '✉️', path: '/contact' },
          { title: 'Settings', icon: '⚙️', path: '/settings' },
        ]
      }
    })

    const userDisplayName = computed(() => {
      const user = store.getters.currentUser
      if (user?.name) {
        return props.role === 'doctor' ? `Dr. ${user.name}` : user.name
      }
      return props.role === 'doctor' ? 'Dr. Sarah Smith' : 'John Doe'
    })

    const isActive = (path) => {
      return route.path === path
    }

    const handleNavClick = () => {
      // Close sidebar on mobile when navigation link is clicked
      if (window.innerWidth < 768) {
        // Emit close event after navigation completes
        setTimeout(() => {
          emit('close')
        }, 300)
      }
    }

    const handleLogout = async () => {
      if (confirm('Are you sure you want to logout?')) {
        try {
          await store.dispatch('logout')
          router.push('/login')
        } catch (error) {
          console.error('Logout error:', error)
          // Still navigate to login even if logout fails
          router.push('/login')
        }
      }
    }

    return {
      menuItems,
      isActive,
      userDisplayName,
      handleNavClick,
      handleLogout
    }
  }
}
</script>

<style scoped>
/* Sidebar styles */
aside {
  box-shadow: 2px 0 8px rgba(0, 0, 0, 0.1);
}

/* Hover effects for navigation links */
nav a:not(.bg-primary):hover {
  background-color: #f8f9fa !important;
  color: #212529 !important;
}

/* Hover effect for logout button */
.logout-btn:hover {
  background-color: #dc3545 !important;
  color: white !important;
  border-color: #dc3545 !important;
}

/* Mobile responsive styles */
@media (max-width: 767.98px) {
  aside {
    box-shadow: 2px 0 8px rgba(0, 0, 0, 0.15);
  }
}
</style>