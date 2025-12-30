<template>
  <div class="login-container d-flex min-vh-100">
    <div class="login-card flex-fill d-flex align-items-center justify-content-center p-4 bg-white">
      <div class="login-form-wrapper w-100" style="max-width: 450px;">
        <div class="logo d-flex align-items-center gap-2 mb-3">
          <div class="logo-icon d-flex align-items-center justify-content-center text-white rounded-2">+</div>
          <span class="text-primary fs-2 fw-bold">HealthCare</span>
        </div>
        
        <h1 class="text-dark fs-2 mb-2">Login</h1>
        <p class="subtitle text-secondary mb-4">Welcome to the Healthcare Management System</p>
        
        <div v-if="error" class="alert alert-danger mb-3">
          {{ error }}
        </div>
        
        <form @submit.prevent="handleLogin" novalidate>
          <div class="mb-3">
            <label for="email" class="form-label">Email</label>
            <input
              type="email"
              id="email"
              v-model="formData.email"
              placeholder="Enter your email"
              required
              autocomplete="email"
              class="form-control"
              :class="{ 'is-invalid': errors.email }"
              @blur="validateEmailField"
              @input="clearError('email')"
            />
            <div v-if="errors.email" class="invalid-feedback d-block">{{ errors.email }}</div>
          </div>
          
          <div class="mb-3">
            <label for="password" class="form-label">Password</label>
            <input
              type="password"
              id="password"
              v-model="formData.password"
              placeholder="Enter your password"
              required
              autocomplete="current-password"
              minlength="1"
              class="form-control"
              :class="{ 'is-invalid': errors.password }"
              @blur="validatePasswordField"
              @input="clearError('password')"
            />
            <div v-if="errors.password" class="invalid-feedback d-block">{{ errors.password }}</div>
          </div>
          
          <div class="mb-3">
            <label for="role" class="form-label">Login As</label>
            <select 
              id="role" 
              v-model="formData.role" 
              class="form-select"
              required
              :class="{ 'is-invalid': errors.role }"
              @change="clearError('role')"
            >
              <option value="" disabled>Select your role</option>
              <option value="patient">Patient</option>
              <option value="doctor">Doctor</option>
              <option value="admin">Admin</option>
            </select>
            <div v-if="errors.role" class="invalid-feedback d-block">{{ errors.role }}</div>
          </div>
          
          <div class="text-end mb-3">
            <a href="#" @click.prevent="handleForgotPassword" class="text-primary text-decoration-none">Forgot Password?</a>
          </div>
          
          <button type="submit" class="btn btn-primary w-100 py-2 fw-semibold" :disabled="loading">
            <span v-if="loading">Logging in...</span>
            <span v-else>Login</span>
          </button>
        </form>
        
        <p class="text-center text-secondary mt-4 small">
          Don't have an account? <router-link to="/register" class="text-primary text-decoration-none fw-semibold">Register as Patient/Doctor</router-link>
        </p>
      </div>
    </div>
    
    <div class="illustration-side flex-fill d-flex align-items-center justify-content-center position-relative overflow-hidden d-none d-lg-flex" style="background: linear-gradient(135deg, #22d3ee, #67e8f9);">
      <div class="illustration text-center position-relative z-1">
        <div class="illustration-icon mb-4">🏥</div>
        <h2 class="text-white fs-2 mb-3">Healthcare Management</h2>
        <p class="text-white opacity-90 fs-5 mb-0">Empowering healthcare professionals with advanced analytics</p>
      </div>
      <svg class="wave position-absolute bottom-0 start-0 w-100 opacity-10" viewBox="0 0 1200 120" preserveAspectRatio="none">
        <path d="M0,0V46.29c47.79,22.2,103.59,32.17,158,28,70.36-5.37,136.33-33.31,206.8-37.5C438.64,32.43,512.34,53.67,583,72.05c69.27,18,138.3,24.88,209.4,13.08,36.15-6,69.85-17.84,104.45-29.34C989.49,25,1113-14.29,1200,52.47V0Z" opacity=".25" fill="#fff"></path>
        <path d="M0,0V15.81C13,36.92,27.64,56.86,47.69,72.05,99.41,111.27,165,111,224.58,91.58c31.15-10.15,60.09-26.07,89.67-39.8,40.92-19,84.73-46,130.83-49.67,36.26-2.85,70.9,9.42,98.6,31.56,31.77,25.39,62.32,62,103.63,73,40.44,10.79,81.35-6.69,119.13-24.28s75.16-39,116.92-43.05c59.73-5.85,113.28,22.88,168.9,38.84,30.2,8.66,59,6.17,87.09-7.5,22.43-10.89,48-26.93,60.65-49.24V0Z" opacity=".5" fill="#fff"></path>
        <path d="M0,0V5.63C149.93,59,314.09,71.32,475.83,42.57c43-7.64,84.23-20.12,127.61-26.46,59-8.63,112.48,12.24,165.56,35.4C827.93,77.22,886,95.24,951.2,90c86.53-7,172.46-45.71,248.8-84.81V0Z" fill="#fff"></path>
      </svg>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { useStore } from 'vuex';
import authService from '../services/authService';
import { validateEmail, validateRequired } from '../utils/validation';

export default {
  name: 'Login',
  setup() {
    const router = useRouter();
    const store = useStore();
    
    const formData = ref({
      email: '',
      password: '',
      role: ''
    });
    
    const error = ref('');
    const errors = ref({});
    const loading = ref(false);
    
    const validateEmailField = () => {
      const result = validateEmail(formData.value.email);
      if (!result.valid) {
        errors.value.email = result.message;
      } else {
        delete errors.value.email;
      }
    };
    
    const validatePasswordField = () => {
      const result = validateRequired(formData.value.password, 'Password');
      if (!result.valid) {
        errors.value.password = result.message;
      } else {
        delete errors.value.password;
      }
    };
    
    const validateRoleField = () => {
      const result = validateRequired(formData.value.role, 'Role');
      if (!result.valid) {
        errors.value.role = result.message;
      } else {
        delete errors.value.role;
      }
    };
    
    const clearError = (field) => {
      delete errors.value[field];
    };
    
    const validateForm = () => {
      errors.value = {};
      validateEmailField();
      validatePasswordField();
      validateRoleField();
      return Object.keys(errors.value).length === 0;
    };
    
    const handleLogin = async () => {
      // Clear previous errors
      error.value = '';
      
      // Validate form
      if (!validateForm()) {
        error.value = 'Please fix the errors in the form';
        return;
      }
      
      try {
        loading.value = true;
        error.value = '';
        
        // Trim email and password to remove any whitespace
        const loginCredentials = {
          email: formData.value.email.trim(),
          password: formData.value.password.trim()
        };
        
        // Validate role
        if (!formData.value.role) {
          error.value = 'Please select a role';
          loading.value = false;
          return;
        }
        
        console.log('Attempting login with:', {
          email: loginCredentials.email,
          passwordLength: loginCredentials.password.length,
          role: formData.value.role
        });
        
        const response = await authService.login(loginCredentials);
        
        const { access_token, user } = response.data;
        
 
        if (user.role !== formData.value.role) {
          error.value = `Please login as ${user.role}`;
          loading.value = false;
          return;
        }
        
        // Save token and user data to Vuex store
        store.commit('SET_TOKEN', access_token);
        store.commit('SET_USER', user);
        authService.setAuthHeader(access_token);
        
            await new Promise(resolve => setTimeout(resolve, 100));
        
        // Redirect based on role
        const role = user.role?.toLowerCase();
        console.log('Login successful, user role:', role, 'User data:', user);
        
        switch(role) {
          case 'admin':
            router.push('/dashboard/admin');
            break;
          case 'doctor':
            router.push('/dashboard/doctor');
            break;
          case 'patient':
            router.push('/dashboard/patient');
            break;
          default:
            console.error('Unknown role:', role);
            error.value = 'Unknown user role. Please contact administrator.';
            loading.value = false;
            return;
        }
      } catch (err) {
        console.error('Login error:', err);
        error.value = err.response?.data?.error || err.message || 'Login failed. Please check your credentials.';
      } finally {
        loading.value = false;
      }
    };
    
    const handleForgotPassword = () => {
      // TODO: Implement forgot password functionality
      alert('Please contact the administrator to reset your password.');
    };
    
    return {
      formData,
      error,
      errors,
      loading,
      handleLogin,
      handleForgotPassword,
      validateEmailField,
      validatePasswordField,
      validateRoleField,
      clearError
    };
  }
};
</script>

<style scoped>
.login-container {
  background: #E5F7FA;
}

.logo-icon {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #0AAFD4, #11C5E3);
  font-size: 1.5rem;
}

.illustration-icon {
  font-size: 12rem;
}

.illustration {
  z-index: 1;
}

.wave {
  height: 120px;
}

@media (max-width: 991px) {
  .login-container {
    flex-direction: column;
  }

  .illustration-side {
    min-height: 300px;
  }

  .illustration-icon {
    font-size: 6rem;
  }
}
</style>