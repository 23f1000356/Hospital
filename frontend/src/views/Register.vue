<template>
  <div class="register-container d-flex min-vh-100">
    <div class="illustration-side flex-fill d-flex align-items-center justify-content-center position-relative overflow-hidden d-none d-lg-flex" style="background: linear-gradient(135deg, #22d3ee, #67e8f9);">
      <div class="illustration text-center position-relative z-1 text-white">
        <div class="illustration-icon mb-4">🧘‍♀️</div>
        <h2 class="fs-2 mb-3">Join Us Today</h2>
        <p class="fs-5 opacity-90 mb-0">Start your healthcare journey with us</p>
      </div>
      <svg class="wave position-absolute top-0 start-0 w-100 opacity-10" viewBox="0 0 1200 120" preserveAspectRatio="none" style="transform: rotate(180deg);">
        <path d="M0,0V46.29c47.79,22.2,103.59,32.17,158,28,70.36-5.37,136.33-33.31,206.8-37.5C438.64,32.43,512.34,53.67,583,72.05c69.27,18,138.3,24.88,209.4,13.08,36.15-6,69.85-17.84,104.45-29.34C989.49,25,1113-14.29,1200,52.47V0Z" opacity=".25" fill="#fff"></path>
        <path d="M0,0V15.81C13,36.92,27.64,56.86,47.69,72.05,99.41,111.27,165,111,224.58,91.58c31.15-10.15,60.09-26.07,89.67-39.8,40.92-19,84.73-46,130.83-49.67,36.26-2.85,70.9,9.42,98.6,31.56,31.77,25.39,62.32,62,103.63,73,40.44,10.79,81.35-6.69,119.13-24.28s75.16-39,116.92-43.05c59.73-5.85,113.28,22.88,168.9,38.84,30.2,8.66,59,6.17,87.09-7.5,22.43-10.89,48-26.93,60.65-49.24V0Z" opacity=".5" fill="#fff"></path>
      </svg>
    </div>

    <div class="register-card flex-fill d-flex align-items-center justify-content-center p-4 bg-white">
      <div class="register-form-wrapper w-100" style="max-width: 500px;">
        <h1 class="text-center text-dark fs-1 mb-2" style="letter-spacing: 2px;">REGISTER</h1>
        <p class="text-center text-secondary mb-4 small">Create your healthcare account</p>

        <div v-if="error" class="alert alert-danger mb-3">
          {{ error }}
        </div>
        
        <form @submit.prevent="handleRegister" novalidate>
          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label for="name" class="form-label">Full Name</label>
              <input
                type="text"
                id="name"
                v-model="formData.name"
                placeholder="Enter your full name"
                required
                minlength="2"
                maxlength="100"
                pattern="[a-zA-Z\s'-]+"
                autocomplete="name"
                class="form-control"
                :class="{ 'is-invalid': errors.name }"
                @blur="validateNameField"
                @input="clearError('name')"
              />
              <div v-if="errors.name" class="invalid-feedback d-block">{{ errors.name }}</div>
            </div>

            <div class="col-md-6">
              <label for="email" class="form-label">Email</label>
              <input
                type="email"
                id="email"
                v-model="formData.email"
                placeholder="your@email.com"
                required
                autocomplete="email"
                class="form-control"
                :class="{ 'is-invalid': errors.email }"
                @blur="validateEmailField"
                @input="clearError('email')"
              />
              <div v-if="errors.email" class="invalid-feedback d-block">{{ errors.email }}</div>
            </div>
          </div>

          <div class="mb-3">
            <label for="phone" class="form-label">Phone Number</label>
            <input
              type="tel"
              id="phone"
              v-model="formData.phone"
              placeholder="+91 98765 43210"
              pattern="[\d\s\-\+\(\)]+"
              minlength="10"
              maxlength="15"
              autocomplete="tel"
              class="form-control"
              :class="{ 'is-invalid': errors.phone }"
              @blur="validatePhoneField"
              @input="clearError('phone')"
            />
            <div v-if="errors.phone" class="invalid-feedback d-block">{{ errors.phone }}</div>
          </div>

          <div class="row g-3 mb-3">
            <div class="col-md-6">
              <label for="password" class="form-label">Password</label>
              <input
                type="password"
                id="password"
                v-model="formData.password"
                placeholder="Create password"
                required
                minlength="8"
                autocomplete="new-password"
                class="form-control"
                :class="{ 'is-invalid': errors.password }"
                @blur="validatePasswordField"
                @input="clearError('password')"
              />
              <div v-if="errors.password" class="invalid-feedback d-block">{{ errors.password }}</div>
              <small class="form-text text-muted">Must be at least 8 characters with letters and numbers</small>
            </div>

            <div class="col-md-6">
              <label for="confirmPassword" class="form-label">Confirm Password</label>
              <input
                type="password"
                id="confirmPassword"
                v-model="formData.confirmPassword"
                placeholder="Confirm password"
                required
                autocomplete="new-password"
                class="form-control"
                :class="{ 'is-invalid': errors.confirmPassword }"
                @blur="validateConfirmPasswordField"
                @input="clearError('confirmPassword')"
              />
              <div v-if="errors.confirmPassword" class="invalid-feedback d-block">{{ errors.confirmPassword }}</div>
            </div>
          </div>

          <div class="mb-3">
            <label class="form-label d-block">Gender</label>
            <div class="d-flex gap-4 mt-2">
              <div class="form-check">
                <input type="radio" id="male" value="male" v-model="formData.gender" class="form-check-input" required />
                <label for="male" class="form-check-label">Male</label>
              </div>
              <div class="form-check">
                <input type="radio" id="female" value="female" v-model="formData.gender" class="form-check-input" required />
                <label for="female" class="form-check-label">Female</label>
              </div>
              <div class="form-check">
                <input type="radio" id="other" value="other" v-model="formData.gender" class="form-check-input" required />
                <label for="other" class="form-check-label">Other</label>
              </div>
            </div>
            <div v-if="errors.gender" class="text-danger small mt-1">{{ errors.gender }}</div>
          </div>

          <div class="mb-3">
            <label for="role" class="form-label">Role</label>
            <select id="role" v-model="formData.role" required class="form-select" :class="{ 'is-invalid': errors.role }" @change="clearError('role')">
              <option value="" disabled>Select your role</option>
              <option value="patient">Patient</option>
              <option value="doctor">Doctor</option>
            </select>
            <div v-if="errors.role" class="invalid-feedback d-block">{{ errors.role }}</div>
          </div>

          <div class="mb-3">
            <button type="submit" class="btn btn-primary w-100 py-2 fw-semibold" :disabled="loading">
              <span v-if="loading">Creating Account...</span>
              <span v-else>Register</span>
            </button>
          </div>
        </form>

        <p class="text-center text-secondary mt-4 small">
          Already have an account? <a href="#" @click.prevent="goToLogin" class="text-primary text-decoration-none fw-semibold">Login</a>
        </p>
      </div>
    </div>
  </div>
</template>

<script>
import { useRouter } from 'vue-router';
import { useStore } from 'vuex';
import { ref } from 'vue';
import authService from '../services/authService';
import { 
  validateEmail, 
  validatePassword, 
  validatePasswordMatch, 
  validateName, 
  validatePhone,
  validateRequired 
} from '../utils/validation';

export default {
  name: 'Register',
  setup() {
    const router = useRouter();
    const store = useStore();
    const error = ref('');
    const errors = ref({});
    const loading = ref(false);

    const formData = ref({
      name: '',
      email: '',
      phone: '',
      password: '',
      confirmPassword: '',
      gender: '',
      role: ''
    });

    const validateNameField = () => {
      const result = validateName(formData.value.name, 'Full Name');
      if (!result.valid) {
        errors.value.name = result.message;
      } else {
        delete errors.value.name;
      }
    };

    const validateEmailField = () => {
      const result = validateEmail(formData.value.email);
      if (!result.valid) {
        errors.value.email = result.message;
      } else {
        delete errors.value.email;
      }
    };

    const validatePhoneField = () => {
      const result = validatePhone(formData.value.phone, false);
      if (!result.valid) {
        errors.value.phone = result.message;
      } else {
        delete errors.value.phone;
      }
    };

    const validatePasswordField = () => {
      const result = validatePassword(formData.value.password);
      if (!result.valid) {
        errors.value.password = result.message;
      } else {
        delete errors.value.password;
        // Re-validate confirm password if it exists
        if (formData.value.confirmPassword) {
          validateConfirmPasswordField();
        }
      }
    };

    const validateConfirmPasswordField = () => {
      const result = validatePasswordMatch(formData.value.password, formData.value.confirmPassword);
      if (!result.valid) {
        errors.value.confirmPassword = result.message;
      } else {
        delete errors.value.confirmPassword;
      }
    };

    const validateGenderField = () => {
      const result = validateRequired(formData.value.gender, 'Gender');
      if (!result.valid) {
        errors.value.gender = result.message;
      } else {
        delete errors.value.gender;
      }
    };

    const validateRoleField = () => {
      const result = validateRequired(formData.value.role, 'Role');
      if (!result.valid) {
        errors.value.role = result.message;
      } else if (formData.value.role === 'admin') {
        errors.value.role = 'Admin registration is not allowed';
      } else {
        delete errors.value.role;
      }
    };

    const clearError = (field) => {
      delete errors.value[field];
    };

    const validateForm = () => {
      errors.value = {};
      validateNameField();
      validateEmailField();
      validatePhoneField();
      validatePasswordField();
      validateConfirmPasswordField();
      validateGenderField();
      validateRoleField();
      
      return Object.keys(errors.value).length === 0;
    };

    const handleRegister = async () => {
      if (!validateForm()) return;
      
      try {
        loading.value = true;
        error.value = '';
        
        const userData = {
          name: formData.value.name,
          email: formData.value.email,
          phone: formData.value.phone,
          password: formData.value.password,
          gender: formData.value.gender,
          role: formData.value.role.toLowerCase()
        };
        
        // Call the registration API
        const response = await authService.register(userData);
        
        // On successful registration, send the user to login
        if (response.data) {
          // Clear any residual auth state just in case
          store.commit('SET_TOKEN', '');
          store.commit('SET_USER', null);
          authService.removeAuthHeader?.();
          router.push({ path: '/login', query: { registered: 'true' } });
        }
      } catch (err) {
        console.error('Registration error:', err);
        
        // Handle specific error cases
        const errorData = err.response?.data
        if (err.response?.status === 409) {
          error.value = errorData?.message || 'This email is already registered. Please use a different email or try logging in.';
          formData.value.email = '';
          document.getElementById('email')?.focus();
        } else if (err.response?.status === 400) {
          error.value = errorData?.message || errorData?.error || 'Invalid registration data. Please check your information.';
        } else {
          error.value = errorData?.message || errorData?.error || 
                       err.message || 
                       'Registration failed. Please check your information and try again.';
        }
      } finally {
        loading.value = false;
      }
    };

    const goToLogin = () => {
      router.push('/login');
    };

    return {
      formData,
      error,
      errors,
      loading,
      handleRegister,
      goToLogin,
      validateNameField,
      validateEmailField,
      validatePhoneField,
      validatePasswordField,
      validateConfirmPasswordField,
      validateGenderField,
      validateRoleField,
      clearError
    };
  }
};
</script>

<style scoped>
.register-container {
  background: #E5F7FA;
}

.illustration-icon {
  font-size: 10rem;
}

.illustration {
  z-index: 1;
}

.wave {
  height: 120px;
}

@media (max-width: 991px) {
  .register-container {
    flex-direction: column-reverse;
  }

  .illustration-side {
    min-height: 250px;
  }

  .illustration-icon {
    font-size: 5rem;
  }
}
</style>