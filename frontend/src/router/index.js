import { createRouter, createWebHistory } from 'vue-router'

// Helper function for dynamic imports with error handling
const loadView = (view) => {
  return () => import(/* @vite-ignore */`../views/${view}.vue`).catch((error) => {
    console.error(`Failed to load view: ${view}`, error);
    // Only fallback to Home for non-dashboard routes, but NOT for authenticated routes
    if (view.includes('Dashboard')) {
      console.error(`Critical: Dashboard component ${view} failed to load!`);
      // Return a promise that rejects to prevent fallback
      return Promise.reject(error);
    }
    // For authenticated routes (Medicine, Appointment, etc.), don't fallback to Home
    // Instead, show an error or redirect to login
    if (view === 'Medicine' || view === 'Appointment' || view === 'contact' || view === 'settings') {
      console.error(`Critical: ${view} component failed to load! This is an authenticated route.`);
      return Promise.reject(error);
    }
    return import('../views/Home.vue');
  });
};

const routes = [
  {
    path: '/',
    name: 'Home',
    component: loadView('Home')
  },
  {
    path: '/login',
    name: 'Login',
    component: loadView('Login')
  },
  {
    path: '/register',
    name: 'Register',
    component: loadView('Register')
  },
  {
    path: '/dashboard/admin',
    name: 'AdminDashboard',
    component: loadView('AdminDashboard'),
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/dashboard/doctor',
    name: 'DoctorDashboard',
    component: loadView('DoctorDashboard'),
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/dashboard/patient',
    name: 'PatientDashboard',
    component: loadView('PatientDashboard'),
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/appointments',
    name: 'Appointment',
    component: loadView('Appointment'),
    meta: { requiresAuth: true }
  },
  {
    path: '/pharmacy',
    name: 'Medicine',
    component: loadView('Medicine'),
    meta: { requiresAuth: true }
  },
  {
    path: '/contact',
    name: 'Contact',
    component: loadView('contact'),
    meta: { requiresAuth: true }
  },
  {
    path: '/settings',
    name: 'Settings',
    component: loadView('settings'),
    meta: { requiresAuth: true }
  },
  {
    path: '/patient/history',
    name: 'PatientHistory',
    component: loadView('PatientHistory'),
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/doctor/appointments',
    name: 'DoctorAppointments',
    component: loadView('DoctorAppointments'),
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/patients',
    name: 'DoctorPatients',
    component: loadView('DoctorPatients'),
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/documents',
    name: 'DoctorDocuments',
    component: loadView('DoctorDocuments'),
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/settings',
    name: 'DoctorSettings',
    component: loadView('DoctorSettings'),
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/payment',
    name: 'Payment',
    component: loadView('Payment'),
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes: [
    ...routes,
    {
      path: '/:pathMatch(.*)*',
      redirect: '/'
    }
  ]
})

// Navigation guard to handle authentication
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const userStr = localStorage.getItem('user')
  let user = null
  try {
    user = userStr ? JSON.parse(userStr) : null
  } catch (e) {
    console.error('Error parsing user from localStorage:', e)
    localStorage.removeItem('user')
    localStorage.removeItem('token')
  }
  const role = user?.role ? String(user.role).toLowerCase() : null
  
  console.log('Router guard - Route:', to.path, 'Role:', role, 'Token exists:', !!token)
  
  // Check if route requires authentication
  if (to.meta.requiresAuth) {
    if (!token || !user) {
      // Not authenticated, redirect to login
      next({ name: 'Login' })
    } else {
      // Check role-based access
      if (to.meta.role && role !== to.meta.role) {
        // Wrong role, redirect to appropriate dashboard
        switch(role) {
          case 'admin':
            next('/dashboard/admin')
            break
          case 'doctor':
            next('/dashboard/doctor')
            break
          case 'patient':
            next('/dashboard/patient')
            break
          default:
            next({ name: 'Login' })
        }
      } else {
        next()
      }
    }
  } else {
    // Public route
    if ((to.path === '/login' || to.path === '/register') && token && user) {
      // Allow explicit navigation to auth pages when forced
      if (to.query && to.query.force === 'true') {
        next()
        return
      }
      // If already logged in, redirect to dashboard
      switch(role) {
        case 'admin':
          next('/dashboard/admin')
          break
        case 'doctor':
          next('/dashboard/doctor')
          break
        case 'patient':
          next('/dashboard/patient')
          break
        default:
          next()
      }
    } else {
      next()
    }
  }
})

export default router

