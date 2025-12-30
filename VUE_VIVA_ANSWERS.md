# Vue.js Viva Questions & Answers

## 1. What Vue directives have you used?

**Answer:**

In my Hospital Management System project, I've used the following Vue directives:

### **Core Directives:**

1. **`v-if` / `v-else`** - Conditional rendering
   - Example: `<div v-if="error">` - Shows error message only when error exists
   - Example: `<span v-if="loading">Logging in...</span><span v-else>Login</span>`

2. **`v-show`** - Toggle visibility (keeps element in DOM)
   - Used for modals and sidebars that need to be shown/hidden frequently

3. **`v-for`** - List rendering
   - Example: `v-for="doctor in doctors"` - Loops through doctors array
   - Example: `v-for="(apt, index) in appointments"` - With index

4. **`v-model`** - Two-way data binding
   - Example: `v-model="formData.email"` - Binds input to reactive data
   - Used extensively in forms (Login, Register, Appointment booking)

5. **`v-bind`** (shorthand `:`) - Bind attributes dynamically
   - Example: `:class="{ 'is-invalid': errors.email }"` - Dynamic CSS classes
   - Example: `:disabled="loading"` - Disable button when loading
   - Example: `:value="doctor.id"` - Bind value attribute

6. **`v-on`** (shorthand `@`) - Event handling
   - Example: `@click="handleLogin"` - Click event handler
   - Example: `@submit.prevent="handleRegister"` - Form submit with prevent default
   - Example: `@blur="validateEmailField"` - Input blur event
   - Example: `@input="clearError('email')"` - Input change event
   - Example: `@change="clearError('role')"` - Select change event

### **Special Directives:**

7. **`v-text`** / **`{{ }}`** - Text interpolation
   - Example: `{{ userName }}` - Display reactive data
   - Example: `{{ error }}` - Display error messages

8. **`.prevent`** modifier - Prevent default behavior
   - Example: `@submit.prevent` - Prevents form default submission

9. **`.stop`** modifier - Stop event propagation
   - Example: `@click.stop` - Prevents click from bubbling up

10. **`.self`** modifier - Only trigger if event target is the element itself
    - Example: `@click.self="closeModal"` - Only closes if clicking the modal backdrop

---

## 2. Difference between `v-if` and `v-show`

**Answer:**

### **`v-if`:**

- **Conditional Rendering:** Completely removes/adds the element from/to the DOM
- **Performance:** Better for elements that are rarely shown (saves memory)
- **Lazy Evaluation:** Only evaluates when condition is true
- **Use Case:** When you want to conditionally render something that doesn't need to be toggled frequently

**Example from my code:**
```vue
<div v-if="error" class="alert alert-danger">
  {{ error }}
</div>
```
- If `error` is falsy, the `<div>` is **completely removed** from DOM
- If `error` becomes truthy, the `<div>` is **created and inserted** into DOM

### **`v-show`:**

- **Toggle Visibility:** Element always exists in DOM, but CSS `display: none` is toggled
- **Performance:** Better for elements that are frequently toggled (no DOM manipulation overhead)
- **Always Evaluated:** Condition is always checked, element is always rendered
- **Use Case:** When you want to show/hide something frequently (modals, dropdowns, sidebars)

**Example from my code:**
```vue
<div v-show="sidebarOpen" class="sidebar">
  <!-- Sidebar content -->
</div>
```
- The sidebar `<div>` **always exists** in DOM
- When `sidebarOpen` is `false`, CSS `display: none` is applied
- When `sidebarOpen` is `true`, CSS `display: block` (or flex) is applied

### **Key Differences Summary:**

| Aspect | `v-if` | `v-show` |
|--------|--------|----------|
| **DOM** | Removes/adds element | Always in DOM, toggles CSS |
| **Performance** | Better for rare toggles | Better for frequent toggles |
| **Initial Render** | Only renders if true | Always renders |
| **Use When** | Conditional content | Toggle visibility |

**In my project:**
- I use **`v-if`** for error messages, loading states, and conditional form sections
- I use **`v-show`** for modals and sidebars that need smooth show/hide animations

---

## 3. Write a Vue method to call an API

**Answer:**

### **Method 1: Using Axios directly (from my `authService.js`)**

```javascript
// In a Vue component's setup() function
import api from '../services/api'

const handleLogin = async () => {
  try {
    loading.value = true
    error.value = ''
    
    const response = await api.post('/auth/login', {
      email: formData.value.email,
      password: formData.value.password
    })
    
    // Handle success
    const { access_token, user } = response.data
    store.commit('SET_TOKEN', access_token)
    store.commit('SET_USER', user)
    
    // Redirect based on role
    router.push(`/dashboard/${user.role}`)
    
  } catch (err) {
    // Handle error
    error.value = err.response?.data?.error || 'Login failed'
  } finally {
    loading.value = false
  }
}
```

### **Method 2: Using a Service Layer (Better Practice)**

```javascript
// In component
import authService from '../services/authService'

const handleLogin = async () => {
  try {
    loading.value = true
    const response = await authService.login({
      email: formData.value.email,
      password: formData.value.password
    })
    
    const { access_token, user } = response.data
    // Handle success...
    
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
```

### **Method 3: GET Request Example**

```javascript
const fetchDoctors = async () => {
  try {
    isLoading.value = true
    const response = await api.get('/search/doctors', {
      params: { q: searchQuery.value }
    })
    doctors.value = response.data
  } catch (err) {
    console.error('Error fetching doctors:', err)
  } finally {
    isLoading.value = false
  }
}
```

### **Method 4: POST Request with Form Data**

```javascript
const bookAppointment = async () => {
  try {
    const response = await api.post('/appointments', {
      doctor_id: selectedDoctor.value.id,
      appointment_date: appointmentForm.value.date,
      appointment_time: appointmentForm.value.time,
      disease_category: appointmentForm.value.disease
    })
    
    if (response.status === 201) {
      alert('Appointment booked successfully!')
      // Refresh appointments list
      await fetchAppointments()
    }
  } catch (err) {
    error.value = err.response?.data?.error || 'Failed to book appointment'
  }
}
```

### **Complete Example from My Project:**

```javascript
// From Login.vue
const handleLogin = async () => {
  // Clear previous errors
  error.value = ''
  
  // Validate form
  if (!validateForm()) {
    error.value = 'Please fix the errors in the form'
    return
  }
  
  try {
    loading.value = true
    error.value = ''
    
    // Prepare data
    const loginCredentials = {
      email: formData.value.email.trim(),
      password: formData.value.password.trim()
    }
    
    // Call API
    const response = await authService.login(loginCredentials)
    
    // Extract response data
    const { access_token, user } = response.data
    
    // Validate role matches
    if (user.role !== formData.value.role) {
      error.value = `Please login as ${user.role}`
      return
    }
    
    // Save to Vuex store
    store.commit('SET_TOKEN', access_token)
    store.commit('SET_USER', user)
    authService.setAuthHeader(access_token)
    
    // Redirect based on role
    const role = user.role?.toLowerCase()
    switch(role) {
      case 'admin':
        router.push('/dashboard/admin')
        break
      case 'doctor':
        router.push('/dashboard/doctor')
        break
      case 'patient':
        router.push('/dashboard/patient')
        break
    }
  } catch (err) {
    console.error('Login error:', err)
    error.value = err.response?.data?.error || err.message || 'Login failed'
  } finally {
    loading.value = false
  }
}
```

**Key Points:**
- Use `async/await` for asynchronous operations
- Always handle errors with `try/catch`
- Show loading states during API calls
- Update reactive data after successful API calls
- Use service layer for reusability

---

## 4. Where are you handling form submission?

**Answer:**

### **Location 1: Template (Form Element)**

In my Vue templates, I handle form submission using the `@submit` directive:

**Example from `Login.vue`:**
```vue
<form @submit.prevent="handleLogin" novalidate>
  <!-- Form fields -->
  <button type="submit">Login</button>
</form>
```

**Example from `Register.vue`:**
```vue
<form @submit.prevent="handleRegister" novalidate>
  <!-- Form fields -->
  <button type="submit">Register</button>
</form>
```

**Key Points:**
- `@submit.prevent` - Prevents default form submission (page reload)
- `novalidate` - Disables HTML5 validation (we use custom validation)
- Form submission triggers the method specified (`handleLogin`, `handleRegister`)

### **Location 2: Component Methods (JavaScript)**

The actual form submission logic is handled in the component's `setup()` function:

**From `Login.vue`:**
```javascript
const handleLogin = async () => {
  // 1. Clear previous errors
  error.value = ''
  
  // 2. Validate form
  if (!validateForm()) {
    error.value = 'Please fix the errors in the form'
    return
  }
  
  // 3. Prepare data
  const loginCredentials = {
    email: formData.value.email.trim(),
    password: formData.value.password.trim()
  }
  
  // 4. Call API
  const response = await authService.login(loginCredentials)
  
  // 5. Handle response (save token, redirect, etc.)
  // ...
}
```

**From `Register.vue`:**
```javascript
const handleRegister = async () => {
  // 1. Validate form
  if (!validateForm()) return
  
  try {
    loading.value = true
    error.value = ''
    
    // 2. Prepare user data
    const userData = {
      name: formData.value.name,
      email: formData.value.email,
      password: formData.value.password,
      role: formData.value.role.toLowerCase()
    }
    
    // 3. Call registration API
    const response = await authService.register(userData)
    
    // 4. Redirect to login on success
    if (response.data) {
      router.push({ path: '/login', query: { registered: 'true' } })
    }
  } catch (err) {
    // 5. Handle errors
    error.value = err.response?.data?.message || 'Registration failed'
  } finally {
    loading.value = false
  }
}
```

### **Location 3: Field-Level Validation**

I also handle validation on individual fields using event handlers:

```vue
<input
  v-model="formData.email"
  @blur="validateEmailField"
  @input="clearError('email')"
/>
```

**Flow:**
1. User types → `@input` clears error
2. User leaves field → `@blur` validates field
3. User submits form → `@submit.prevent` calls `handleLogin`/`handleRegister`
4. Method validates entire form → Calls API → Handles response

### **Summary:**

- **Template:** `@submit.prevent="methodName"` on `<form>` element
- **Methods:** `handleLogin()`, `handleRegister()`, etc. in component's `setup()`
- **Validation:** Field-level (`@blur`) and form-level (before API call)
- **API Call:** Inside the submit handler method using `authService` or `api`

---

## 5. Can this issue be fixed from frontend? Why / Why not?

**Answer:**

This depends on **what type of issue** we're talking about. Let me explain both scenarios:

### **Issues That CAN Be Fixed from Frontend:**

1. **UI/UX Issues:**
   - Button colors, layouts, spacing
   - Form validation messages
   - Loading states, error displays
   - Responsive design problems
   - **Why:** These are purely presentational and don't require backend changes

2. **Client-Side Validation:**
   - Email format validation
   - Password strength checks
   - Required field checks
   - **Why:** Can be done with JavaScript/Vue before sending to backend

3. **Frontend Logic:**
   - Conditional rendering (`v-if`, `v-show`)
   - Data filtering/sorting on client side
   - Local state management
   - **Why:** These are frontend-only operations

4. **API Call Errors (Display):**
   - Showing error messages from backend
   - Retry logic for failed requests
   - **Why:** Frontend controls how errors are displayed to users

### **Issues That CANNOT Be Fixed from Frontend:**

1. **Backend Validation:**
   - Server-side business rules (e.g., preventing duplicate appointments)
   - Database constraints
   - **Why:** Frontend can be bypassed; backend must enforce rules

2. **Authentication/Authorization:**
   - JWT token validation
   - Role-based access control
   - **Why:** Security must be enforced on the server

3. **Data Integrity:**
   - Foreign key constraints
   - Unique constraints (e.g., unique email)
   - **Why:** Database enforces these; frontend can't change database rules

4. **Business Logic:**
   - Appointment conflict detection
   - Availability checking
   - **Why:** Must be validated on backend to prevent manipulation

5. **API Endpoint Issues:**
   - Missing endpoints
   - Wrong response format
   - **Why:** Backend controls API structure

### **Example from My Project:**

**Issue: "Duplicate appointments are being created"**

**Can frontend fix it?** 
- **Partially:** Frontend can add client-side checks to prevent duplicate submissions
- **But:** Cannot fully prevent it because:
  - User can disable JavaScript
  - User can call API directly (bypassing frontend)
  - Multiple users might book simultaneously
  - **Solution:** Must be fixed in backend with database queries and validation

**Issue: "Error message is not showing properly"**

**Can frontend fix it?**
- **Yes:** This is purely a frontend display issue
- Can fix by:
  - Checking error handling in `catch` block
  - Ensuring error message is bound to template with `v-if`
  - Checking CSS/styling of error display

**Issue: "Appointment booking fails with 400 error"**

**Can frontend fix it?**
- **Depends:**
  - If error is due to **invalid data format** → Can fix frontend validation
  - If error is due to **backend business rule** (e.g., time slot already booked) → Must fix backend logic
  - Frontend can only **handle the error better** (show clearer message)

### **General Rule:**

- **Frontend fixes:** Presentation, user experience, client-side validation, error display
- **Backend fixes:** Security, data integrity, business logic, server-side validation

**For viva:** "Most UI issues can be fixed from frontend, but security, data integrity, and business logic must be enforced on the backend. Frontend validation is for user experience, but backend validation is for security and correctness."

---

## Summary

All answers are based on actual code from your Hospital Management System project. You can reference specific files and line numbers during your viva:

- **Directives:** Used in `Login.vue`, `Register.vue`, `PatientDashboard.vue`
- **API Methods:** Defined in `authService.js` and used in components
- **Form Submission:** Handled in component `setup()` functions
- **Frontend vs Backend:** Depends on the type of issue

