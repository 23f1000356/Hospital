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
        <h1 class="fs-2 fw-bold text-dark mb-0">Contact Us</h1>
        <p class="text-secondary mt-2 mb-0">We're here to help you. Reach out for appointments, support, or inquiries.</p>
      </div>

      <!-- Hero Section -->
      <div class="mb-4 p-4 rounded-3 bg-primary bg-opacity-10 border border-primary">
        <div class="d-flex align-items-center gap-3">
          <div class="fs-1">👨‍⚕️</div>
          <div>
            <h2 class="fs-4 fw-bold text-dark mb-0">Need Assistance?</h2>
            <p class="text-dark mt-1 mb-0">Our team is available 24/7 to help you with your healthcare needs</p>
          </div>
        </div>
      </div>

      <!-- Contact Information Cards -->
      <div class="row g-3 mb-4">
        <div class="col-md-6 col-lg-4">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100 contact-card">
            <div class="p-4">
              <div class="d-flex flex-column align-items-center text-center">
                <div class="rounded-circle bg-primary d-flex align-items-center justify-content-center mb-3" style="width: 4rem; height: 4rem;">
                  <span class="text-white fs-3">📞</span>
                </div>
                <h3 class="fw-bold fs-5 text-dark mb-2">Phone Support</h3>
                <p class="text-primary fw-semibold fs-5 mb-2">(+91) 98765 43210</p>
                <p class="small text-secondary mb-0">Available 24/7 for emergencies</p>
              </div>
            </div>
          </div>
        </div>

        <div class="col-md-6 col-lg-4">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100 contact-card">
            <div class="p-4">
              <div class="d-flex flex-column align-items-center text-center">
                <div class="rounded-circle bg-info bg-opacity-10 d-flex align-items-center justify-content-center mb-3" style="width: 4rem; height: 4rem;">
                  <span class="text-info fs-3">✉️</span>
                </div>
                <h3 class="fw-bold fs-5 text-dark mb-2">Email Support</h3>
                <p class="text-primary fw-semibold fs-5 mb-2">support@medcare.com</p>
                <p class="small text-secondary mb-0">We respond within 24 hours</p>
              </div>
            </div>
          </div>
        </div>

        <div class="col-md-6 col-lg-4">
          <div class="border-0 shadow-sm rounded-3 bg-white h-100 contact-card">
            <div class="p-4">
              <div class="d-flex flex-column align-items-center text-center">
                <div class="rounded-circle bg-success bg-opacity-10 d-flex align-items-center justify-content-center mb-3" style="width: 4rem; height: 4rem;">
                  <span class="text-success fs-3">📍</span>
                </div>
                <h3 class="fw-bold fs-5 text-dark mb-2">Hospital Address</h3>
                <p class="text-dark fw-semibold mb-2">221 MG Road, Pune</p>
                <p class="small text-secondary mb-0">Find us on the map below</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="row g-3 mb-4">
        <!-- Contact Form -->
        <div class="col-lg-8">
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">Send us a Message</h2>
            </div>
            <div class="p-4">
              <form @submit.prevent="handleSubmit">
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label for="name" class="small fw-medium d-block mb-2">Full Name *</label>
                    <input
                      id="name"
                      type="text"
                      placeholder="Enter your name"
                      class="form-control"
                    v-model="formData.name"
                    required
                  />
                </div>
                <div class="col-md-6">
                  <label for="email" class="small fw-medium d-block mb-2">Email Address *</label>
                  <input
                    id="email"
                    type="email"
                    placeholder="your.email@example.com"
                    class="form-control"
                    v-model="formData.email"
                    required
                  />
                </div>
              </div>
              
              <div class="mb-3">
                <label for="phone" class="small fw-medium d-block mb-2">Phone Number</label>
                <input
                  id="phone"
                  type="tel"
                  placeholder="+91 98765 43210"
                  class="form-control"
                  v-model="formData.phone"
                />
              </div>
              
              <div class="mb-3">
                <label for="message" class="small fw-medium d-block mb-2">Message *</label>
                <textarea
                  id="message"
                  placeholder="Enter your message here..."
                  class="form-control"
                  style="min-height: 150px; resize: none;"
                  v-model="formData.message"
                  required
                ></textarea>
              </div>
              
              <button type="submit" class="w-100 bg-primary text-white border-0 py-3 fs-6 rounded-2">
                <span class="d-flex align-items-center justify-content-center gap-2">
                  <span>📤</span>
                  Send Message
                </span>
              </button>
              </form>
            </div>
          </div>
        </div>

        <!-- Side Info -->
        <div class="col-lg-4">
          <!-- Newsletter -->
          <div class="border-0 shadow-sm rounded-3 bg-white mb-4">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold mb-0">Subscribe to Our Newsletter</h2>
            </div>
            <div class="p-4">
              <p class="small text-secondary mb-3">
                Get health tips, appointment reminders, and updates directly to your inbox.
              </p>
              <form @submit.prevent="handleSubscribe">
                <input
                  type="email"
                  placeholder="Enter your email"
                  class="form-control mb-2"
                  required
                />
                <button type="submit" class="w-100 bg-primary text-white border-0 py-2 rounded-2">
                  Subscribe
                </button>
              </form>
            </div>
          </div>

          <!-- Working Hours -->
          <div class="border-0 shadow-sm rounded-3 bg-white">
            <div class="border-bottom p-4">
              <h2 class="fs-5 fw-bold d-flex align-items-center gap-2 mb-0">
                <span class="text-primary">🕐</span>
                Working Hours
              </h2>
            </div>
            <div class="p-4">
              <div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="small fw-medium text-dark">Monday - Friday</span>
                  <span class="small text-secondary">8:00 AM - 8:00 PM</span>
                </div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="small fw-medium text-dark">Saturday</span>
                  <span class="small text-secondary">9:00 AM - 5:00 PM</span>
                </div>
                <div class="d-flex justify-content-between align-items-center mb-2">
                  <span class="small fw-medium text-dark">Sunday</span>
                  <span class="small text-secondary">Emergency Only</span>
                </div>
                <div class="mt-3 p-3 rounded-2 bg-primary bg-opacity-10 border border-primary border-opacity-20">
                  <p class="small fw-medium text-primary mb-0">Emergency services available 24/7</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Map Section -->
      <div class="mt-4 border-0 shadow-sm rounded-3 bg-white overflow-hidden">
        <div class="border-bottom p-4">
          <h2 class="fs-5 fw-bold mb-0">Find Us on Map</h2>
          <p class="small text-secondary mt-1 mb-0">221 MG Road, Pune, Maharashtra, India</p>
        </div>
        <div class="p-0">
          <div class="w-100 position-relative" style="height: 500px; min-height: 400px;">
            <!-- Google Maps Embed -->
            <iframe
              src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3782.265476789!2d73.856743!3d18.520430!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bc2c04e8c8b8b8b%3A0x8b8b8b8b8b8b8b8b!2sMG%20Road%2C%20Pune%2C%20Maharashtra%2C%20India!5e0!3m2!1sen!2sin!4v1699123456789!5m2!1sen!2sin"
              width="100%"
              height="100%"
              style="border:0;"
              allowfullscreen=""
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              title="Hospital Location - 221 MG Road, Pune, Maharashtra, India"
            ></iframe>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import Sidebar from './sidebar.vue'

export default {
  name: 'Contact',
  components: {
    Sidebar
  },
  data() {
    return {
      sidebarOpen: false,
      formData: {
        name: '',
        email: '',
        phone: '',
        message: '',
      }
    }
  },
  computed: {
    userRole() {
      return this.$store.getters.userRole || 'patient'
    }
  },
  methods: {
    handleSubmit() {
      alert('Message sent successfully! We\'ll get back to you soon.')
      this.formData = { name: '', email: '', phone: '', message: '' }
    },
    handleSubscribe() {
      alert('Successfully subscribed to our newsletter!')
    },
    closeSidebar() {
      this.sidebarOpen = false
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

/* Hover effect for contact cards */
.contact-card {
  transition: box-shadow 0.3s ease, transform 0.2s ease;
}

.contact-card:hover {
  box-shadow: 0 0.5rem 1rem rgba(0, 0, 0, 0.15) !important;
  transform: translateY(-2px);
}
</style>