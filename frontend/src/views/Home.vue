<template>
  <div class="min-vh-100" style="background: linear-gradient(to bottom, #ecfeff, #ffffff, #ecfeff);">
    <!-- Navbar -->
    <nav class="bg-white shadow-md sticky-top" style="z-index: 1050;">
      <div class="container px-4 py-3 d-flex justify-content-between align-items-center">
        <div class="d-flex align-items-center">
          <svg class="text-info" style="width: 2.5rem; height: 2.5rem;" fill="currentColor" viewBox="0 0 24 24">
            <path d="M19.5 8.5c0-1.38-1.12-2.5-2.5-2.5s-2.5 1.12-2.5 2.5c0 .37.08.72.24 1.03l-2.1 2.1c-.31-.16-.66-.24-1.03-.24-.37 0-.72.08-1.03.24l-2.1-2.1c.16-.31.24-.66.24-1.03 0-1.38-1.12-2.5-2.5-2.5s-2.5 1.12-2.5 2.5.12 2.5 2.5 2.5c.37 0 .72-.08 1.03-.24l2.1 2.1c-.16.31-.24.66-.24 1.03 0 1.38 1.12 2.5 2.5 2.5s2.5-1.12 2.5-2.5c0-.37-.08-.72-.24-1.03l2.1-2.1c.31.16.66.24 1.03.24 1.38 0 2.5-1.12 2.5-2.5z"/>
            <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm0 18c-4.41 0-8-3.59-8-8s3.59-8 8-8 8 3.59 8 8-3.59 8-8 8z"/>
          </svg>
          <span class="fs-3 fw-bold text-info ms-2">MedCare</span>
        </div>
        <div class="d-none d-md-flex align-items-center">
          <a href="#home" class="text-dark text-decoration-none nav-link-hover fw-medium me-4">Home</a>
          <a href="#services" class="text-dark text-decoration-none nav-link-hover fw-medium me-4">Services</a>
          <a href="#speciality" class="text-dark text-decoration-none nav-link-hover fw-medium me-4">Speciality</a>
          <a href="#doctors" class="text-dark text-decoration-none nav-link-hover fw-medium me-4">Doctors</a>
          <a href="#contact" class="text-dark text-decoration-none nav-link-hover fw-medium">Contact</a>
        </div>
        <div class="d-flex gap-4">
          <router-link :to="{ path: '/login', query: { force: 'true' } }" class="px-4 py-2 rounded-full text-info text-decoration-none login-btn-hover fw-semibold">Login</router-link>
          <router-link :to="{ path: '/register', query: { force: 'true' } }" class="px-4 py-2 rounded-full bg-info text-white text-decoration-none register-btn-hover fw-semibold shadow-lg">Register</router-link>
        </div>
      </div>
    </nav>

    <!-- Hero Section with Curved Background -->
    <section id="home" class="position-relative overflow-hidden">
      <div class="position-absolute top-0 end-0 h-100" style="width: 66.666%;">
        <div
          class="position-absolute top-0 start-0 end-0 bottom-0 opacity-90"
          style="background: linear-gradient(135deg, #22c1c3, #0ea5e9); border-bottom-left-radius: 200px;"
        ></div>
      </div>
      
      <div class="container px-4 py-5 position-relative" style="z-index: 10;">
        <div class="row g-5 align-items-center">
          <div class="col-md-6">
            <div class="mb-4">
              <h1 class="display-4 fw-bold lh-1 animate-fade-in">
                <span class="text-info">Healthcare</span><br />
                <span class="text-info">Solutions</span>
              </h1>
              <p class="fs-5 text-dark lh-lg mt-3">
                Experience top-quality medical care with our comprehensive healthcare services and expert medical professionals.
              </p>
              <router-link :to="{ path: '/register', query: { force: 'true' } }" class="d-inline-flex align-items-center px-4 py-3 bg-info text-white rounded-full text-decoration-none register-btn-hover shadow-lg mt-3">
                Get Started
                <svg xmlns="http://www.w3.org/2000/svg" class="ms-2" style="width: 1.25rem; height: 1.25rem; transition: transform 0.2s ease;" viewBox="0 0 20 20" fill="currentColor">
                  <path fill-rule="evenodd" d="M10.293 3.293a1 1 0 011.414 0l6 6a1 1 0 010 1.414l-6 6a1 1 0 01-1.414-1.414L14.586 11H3a1 1 0 110-2h11.586l-4.293-4.293a1 1 0 010-1.414z" clip-rule="evenodd" />
                </svg>
              </router-link>
            </div>
          </div>
          
          <div class="col-md-6 position-relative">
            <div class="bg-white rounded-3 shadow-lg p-4 position-relative">
              <div class="d-flex align-items-center justify-content-center gap-4">
                <div class="rounded-circle d-flex align-items-center justify-content-center bg-info bg-opacity-10" style="width: 10rem; height: 10rem;">
                  <i class="bi bi-person-heart" style="font-size: 4rem; color: #00b8d4;"></i>
                </div>
                <div class="rounded-circle d-flex align-items-center justify-content-center bg-info bg-opacity-10" style="width: 10rem; height: 10rem;">
                  <i class="bi bi-heart-pulse" style="font-size: 4rem; color: #00b8d4;"></i>
                </div>
              </div>
              
              <div class="position-absolute top-0 end-0 bg-info rounded-3 d-flex align-items-center justify-content-center shadow-lg animate-float m-3" style="width: 3rem; height: 3rem;">
                <svg class="text-white" style="width: 1.5rem; height: 1.5rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 3c1.93 0 3.5 1.57 3.5 3.5S13.93 13 12 13s-3.5-1.57-3.5-3.5S10.07 6 12 6zm7 13H5v-.23c0-.62.28-1.2.76-1.58C7.47 15.82 9.64 15 12 15s4.53.82 6.24 2.19c.48.38.76.97.76 1.58V19z"/>
                </svg>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Quick Info Cards -->
      <div class="container px-4 pb-5 position-relative" style="z-index: 10;">
        <div class="row g-4">
          <div class="col-md-6 col-lg-3">
            <div class="quick-card bg-white p-4 rounded-3 shadow-lg border border-info border-opacity-25">
              <div class="d-flex align-items-center mb-3">
                <svg class="me-2" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M11.99 2C6.47 2 2 6.48 2 12s4.47 10 9.99 10C17.52 22 22 17.52 22 12S17.52 2 11.99 2zM12 20c-4.42 0-8-3.58-8-8s3.58-8 8-8 8 3.58 8 8-3.58 8-8 8zm.5-13H11v6l5.25 3.15.75-1.23-4.5-2.67z"/>
                </svg>
                <h3 class="fs-5 fw-bold text-dark mb-0">Opening Hours</h3>
              </div>
              <p class="small mb-1 text-secondary">Monday - Friday</p>
              <p class="small fw-semibold text-dark">8:00 AM - 8:00 PM</p>
              <a href="#doctors" class="mt-3 d-inline-block bg-white text-info px-3 py-2 rounded-full small fw-semibold text-decoration-none more-info-hover">
                More Info
              </a>
            </div>
          </div>

          <div class="col-md-6 col-lg-3">
            <div class="quick-card bg-white p-4 rounded-3 shadow-lg border border-info border-opacity-25">
              <div class="d-flex align-items-center mb-3">
                <svg class="me-2" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>
                </svg>
                <h3 class="fs-5 fw-bold text-dark mb-0">Contact Us</h3>
              </div>
              <p class="small text-secondary mb-1">support@medcare.com</p>
              <p class="small text-secondary fw-semibold">+1 (555) 123-4567</p>
              <a href="#contact" class="mt-3 d-inline-block bg-white text-info px-3 py-2 rounded-full small fw-semibold text-decoration-none more-info-hover">
                Contact
              </a>
            </div>
          </div>

          <div class="col-md-6 col-lg-3">
            <div class="quick-card bg-white p-4 rounded-3 shadow-lg border border-info border-opacity-25">
              <div class="d-flex align-items-center mb-3">
                <svg class="me-2" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M9 11H7v2h2v-2zm4 0h-2v2h2v-2zm4 0h-2v2h2v-2zm2-7h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V9h14v11z"/>
                </svg>
                <h3 class="fs-5 fw-bold text-dark mb-0">Book Visit</h3>
              </div>
              <p class="small text-secondary mb-1">Schedule appointment</p>
              <p class="small text-secondary fw-semibold">with our experts</p>
              <a href="#appointments" class="mt-3 d-inline-block bg-white text-info px-3 py-2 rounded-full small fw-semibold text-decoration-none more-info-hover">
                Book Now
              </a>
            </div>
          </div>

          <div class="col-md-6 col-lg-3">
            <div class="quick-card bg-white p-4 rounded-3 shadow-lg border border-info border-opacity-25">
              <div class="d-flex align-items-center mb-3">
                <svg class="me-2" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M17 10.5V7c0-.55-.45-1-1-1H4c-.55 0-1 .45-1 1v10c0 .55.45 1 1 1h12c.55 0 1-.45 1-1v-3.5l4 4v-11l-4 4z"/>
                </svg>
                <h3 class="fs-5 fw-bold text-dark mb-0">Find Doctor</h3>
              </div>
              <p class="small text-secondary mb-1">Search for specialists</p>
              <p class="small text-secondary fw-semibold">in your area</p>
              <a href="#doctors" class="mt-3 d-inline-block bg-white text-info px-3 py-2 rounded-full small fw-semibold text-decoration-none more-info-hover">
                Search
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Medical Services Section -->
    <section id="services" class="py-5 bg-white">
      <div class="container px-4">
        <div class="text-center mb-5">
          <h2 class="fs-1 fw-bold text-dark mb-3">Our Medical Services</h2>
          <p class="fs-4 text-secondary">Comprehensive healthcare solutions for all your needs</p>
        </div>

        <div class="row g-5 align-items-center">
          <div class="col-md-6 position-relative">
            <div class="mx-auto rounded-3 d-flex align-items-center justify-content-center shadow-lg bg-info bg-opacity-10" style="width: 16rem; height: 16rem;">
              <i class="bi bi-hospital" style="font-size: 6rem; color: #00b8d4;"></i>
            </div>
            
            <div class="position-absolute top-0 start-0 bg-info rounded-circle d-flex align-items-center justify-content-center shadow-lg animate-float m-3" style="width: 4rem; height: 4rem; animation-delay: 0s;">
              <svg class="text-white" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2l-5.5 9h11z"/>
                <circle cx="17.5" cy="17.5" r="4.5"/>
                <circle cx="6.5" cy="17.5" r="4.5"/>
              </svg>
            </div>
            
            <div class="position-absolute top-0 end-0 bg-info bg-opacity-75 rounded-circle d-flex align-items-center justify-content-center shadow-lg animate-float m-3" style="width: 4rem; height: 4rem; animation-delay: 1s;">
              <svg class="text-white" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-7 14c-1.66 0-3-1.34-3-3s1.34-3 3-3 3 1.34 3 3-1.34 3-3 3z"/>
              </svg>
            </div>
            
            <div class="position-absolute bottom-0 start-0 bg-info rounded-circle d-flex align-items-center justify-content-center shadow-lg animate-float m-3" style="width: 4rem; height: 4rem; animation-delay: 2s;">
              <svg class="text-white" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
              </svg>
            </div>
            
            <div class="position-absolute bottom-0 end-0 bg-info bg-opacity-50 rounded-circle d-flex align-items-center justify-content-center shadow-lg animate-float m-3" style="width: 4rem; height: 4rem; animation-delay: 1.5s;">
              <svg class="text-white" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M20 6h-4V4c0-1.11-.89-2-2-2h-4c-1.11 0-2 .89-2 2v2H4c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2zm0 16H5V8h14v11z"/>
              </svg>
            </div>
          </div>

          <div class="col-md-6">
            <div class="mb-4">
              <div class="p-4 rounded-3 shadow-lg service-card-hover border-start border-4 border-info" style="background: linear-gradient(to right, #ecfeff, #ffffff);">
                <h3 class="fs-3 fw-bold text-dark mb-3">Dental Care Service</h3>
                <p class="text-secondary mb-4 lh-lg">
                  Professional dental care for your complete oral health needs. Our experienced dentists provide comprehensive treatments from routine checkups to advanced procedures.
                </p>
                <button class="bg-info text-white px-4 py-2 rounded-full btn-cyan-hover fw-semibold border-0">
                  Learn More
                </button>
              </div>
            </div>

            <div>
              <div class="p-4 rounded-3 shadow-lg service-card-hover" style="background: linear-gradient(to right, #ffffff, #ecfeff);">
                <h3 class="fs-3 fw-bold text-dark mb-3">Advanced Diagnostics</h3>
                <p class="text-secondary mb-4 lh-lg">
                  State-of-the-art diagnostic equipment and expert analysis for accurate health assessments and treatment planning.
                </p>
                <button class="bg-info text-white px-4 py-2 rounded-full btn-cyan-hover fw-semibold border-0">
                  Learn More
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Speciality Section -->
    <section id="speciality" class="py-5" style="background: linear-gradient(to bottom, #ecfeff, #ffffff);">
      <div class="container px-4">
        <div class="text-center mb-5">
          <h2 class="fs-1 fw-bold text-dark mb-3">Our Speciality</h2>
          <p class="fs-4 text-secondary">Expert care across multiple medical disciplines</p>
        </div>

        <div class="mx-auto" style="max-width: 56rem;">
          <div class="rounded-3 p-5 shadow-lg text-white position-relative overflow-hidden" style="background: linear-gradient(to right, #06b6d4, #0284c7);">
            <div class="position-absolute top-0 end-0 bg-white opacity-10 rounded-circle" style="width: 16rem; height: 16rem; margin-right: -8rem; margin-top: -8rem;"></div>
            <div class="position-absolute bottom-0 start-0 bg-white opacity-10 rounded-circle" style="width: 12rem; height: 12rem; margin-left: -6rem; margin-bottom: -6rem;"></div>
            
            <div class="row g-4 align-items-center position-relative" style="z-index: 10;">
              <div class="col-md-6">
                <div class="d-flex align-items-center mb-4">
                  <div class="bg-white rounded-3 d-flex align-items-center justify-content-center me-3" style="width: 4rem; height: 4rem;">
                    <svg class="text-info" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                      <path d="M9 11H7v2h2v-2zm4 0h-2v2h2v-2zm4 0h-2v2h2v-2zm2-7h-1V2h-2v2H8V2H6v2H5c-1.11 0-1.99.9-1.99 2L3 20c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 16H5V9h14v11z"/>
                    </svg>
                  </div>
                  <h3 class="fs-2 fw-bold mb-0">Online Appointment</h3>
                </div>
                <p class="fs-5 mb-4 lh-lg">
                  Book your consultation with our specialists quickly and easily through our online platform. Available 24/7 for your convenience.
                </p>
                <button @click="showBookingModal = true" class="bg-white text-info px-4 py-2 rounded-full btn-white-hover fw-semibold shadow-lg border-0">
                  Book Now
                </button>
              </div>
              
              <div class="col-md-6 d-flex justify-content-center">
                <div class="bg-white bg-opacity-25 rounded-3 d-flex align-items-center justify-content-center" style="width: 12rem; height: 12rem; backdrop-filter: blur(4px);">
                  <svg class="text-white" style="width: 6rem; height: 6rem;" fill="currentColor" viewBox="0 0 24 24">
                    <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
                  </svg>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Booking Modal -->
    <div v-if="showBookingModal" class="position-fixed top-0 start-0 w-100 h-100 bg-dark bg-opacity-50 d-flex align-items-center justify-content-center p-4" @click.self="showBookingModal = false" style="z-index: 1050;">
      <div class="bg-white rounded-3 shadow-lg w-100 overflow-hidden" style="max-width: 42rem;">
        <div class="px-4 py-3 border-bottom d-flex align-items-center justify-content-between">
          <h3 class="fs-4 fw-bold text-dark mb-0">Book Appointment</h3>
          <button class="text-danger border-0 bg-transparent close-btn-hover fs-4 lh-1" @click="showBookingModal = false">✕</button>
        </div>
        <form @submit.prevent="submitBooking" class="p-4">
          <div class="row g-3">
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Full Name</label>
              <input v-model="booking.name" type="text" class="form-control" required />
            </div>
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Phone Number</label>
              <input v-model="booking.phone" type="tel" class="form-control" required />
            </div>
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Age</label>
              <input v-model.number="booking.age" type="number" min="0" class="form-control" required />
            </div>
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Gender</label>
              <select v-model="booking.gender" class="form-select" required>
                <option disabled value="">Select gender</option>
                <option>Male</option>
                <option>Female</option>
                <option>Other</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Disease Category</label>
              <select v-model="booking.category" class="form-select" required>
                <option disabled value="">Select category</option>
                <option>Asthma</option>
                <option>Diabetic</option>
                <option>High BP</option>
                <option>General Checkup</option>
                <option>Cardiology</option>
                <option>Dermatology</option>
              </select>
            </div>
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Date</label>
              <input v-model="booking.date" type="date" class="form-control" required />
            </div>
            <div class="col-md-6">
              <label class="d-block small fw-medium text-dark mb-1">Time</label>
              <input v-model="booking.time" type="time" class="form-control" required />
            </div>
            <div class="col-12">
              <label class="d-block small fw-medium text-dark mb-1">Reason / Symptoms</label>
              <textarea v-model="booking.reason" rows="3" class="form-control" placeholder="Brief description"></textarea>
            </div>
            <div class="col-12 d-flex justify-content-end gap-3 pt-2">
              <button type="button" @click="showBookingModal = false" class="btn btn-outline-secondary">Cancel</button>
              <button type="submit" class="btn bg-info text-white btn-cyan-hover border-0">Confirm Booking</button>
            </div>
          </div>
        </form>
      </div>
    </div>

    <!-- Appointment Schedules -->
    <section id="appointments" class="py-5 bg-white">
      <div class="container px-4">
        <div class="row g-5 align-items-center">
          <div class="col-md-6">
            <h2 class="fs-1 fw-bold text-dark mb-4">
              Appointment<br />Schedules
            </h2>
            <p class="fs-4 text-secondary mb-4 lh-lg">
              Manage your healthcare appointments efficiently with our easy-to-use scheduling system. View available slots and book at your convenience.
            </p>
            <button class="bg-info text-white px-4 py-3 rounded-full btn-cyan-hover fw-semibold shadow-lg border-0">
              View Schedule
            </button>
          </div>
          
          <div class="col-md-6 position-relative">
            <div class="rounded-3 p-4 shadow-lg" style="background: linear-gradient(135deg, #22c1c3, #0ea5e9);">
              <svg class="w-100 text-white" style="height: 16rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M19 3h-1V1h-2v2H8V1H6v2H5c-1.11 0-1.99.9-1.99 2L3 19c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 16H5V8h14v11zM7 10h5v5H7z"/>
              </svg>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Our Doctors -->
    <section id="doctors" class="py-5" style="background: linear-gradient(to bottom, #ecfeff, #ffffff);">
      <div class="container px-4">
        <div class="text-center mb-5">
          <h2 class="fs-1 fw-bold text-dark mb-3">Our Doctors</h2>
          <p class="fs-4 text-secondary">Meet our team of experienced medical professionals</p>
        </div>

        <div class="row g-4">
          <div class="col-md-6 col-lg-4">
            <div class="doctor-card bg-white rounded-3 p-4 text-center text-dark shadow-lg border border-info border-opacity-50">
              <div class="rounded-circle mx-auto mb-4 d-flex align-items-center justify-content-center bg-info bg-opacity-10" style="width: 8rem; height: 8rem;">
                <i class="bi bi-person-badge" style="font-size: 3.5rem; color: #00b8d4;"></i>
              </div>
              <h3 class="h4 fw-bold text-dark mb-2">Dr. Sarah Johnson</h3>
              <p class="small text-secondary mb-3">Cardiologist Specialist</p>
              <div class="d-flex align-items-center justify-content-center mb-3 text-warning">
                <svg viewBox="0 0 24 24" style="width: 1.4rem; height: 1.4rem;">
                  <path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/>
                </svg>
                <span class="ms-1 fw-semibold text-dark">4.9</span>
              </div>
              <button class="btn btn-outline-info rounded-pill px-4 py-2 fw-semibold">
                View Profile
              </button>
            </div>
          </div>

          <div class="col-md-6 col-lg-4">
            <div class="doctor-card bg-white rounded-3 p-4 text-center text-dark shadow-lg border border-info border-opacity-50">
              <div class="rounded-circle mx-auto mb-4 d-flex align-items-center justify-content-center bg-info bg-opacity-10" style="width: 8rem; height: 8rem;">
                <i class="bi bi-person-badge" style="font-size: 3.5rem; color: #00b8d4;"></i>
              </div>
              <h3 class="h4 fw-bold text-dark mb-2">Dr. Michael Chen</h3>
              <p class="small text-secondary mb-3">Neurologist</p>
              <div class="d-flex align-items-center justify-content-center mb-3 text-warning">
                <svg viewBox="0 0 24 24" style="width: 1.4rem; height: 1.4rem;">
                  <path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/>
                </svg>
                <span class="ms-1 fw-semibold text-dark">4.8</span>
              </div>
              <button class="btn btn-outline-info rounded-pill px-4 py-2 fw-semibold">
                View Profile
              </button>
            </div>
          </div>

          <div class="col-md-6 col-lg-4">
            <div class="doctor-card bg-white rounded-3 p-4 text-center text-dark shadow-lg border border-info border-opacity-50">
              <div class="rounded-circle mx-auto mb-4 d-flex align-items-center justify-content-center bg-info bg-opacity-10" style="width: 8rem; height: 8rem;">
                <i class="bi bi-person-badge" style="font-size: 3.5rem; color: #00b8d4;"></i>
              </div>
              <h3 class="h4 fw-bold text-dark mb-2">Dr. Emily Davis</h3>
              <p class="small text-secondary mb-3">Pediatrician</p>
              <div class="d-flex align-items-center justify-content-center mb-3 text-warning">
                <svg viewBox="0 0 24 24" style="width: 1.4rem; height: 1.4rem;">
                  <path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/>
                </svg>
                <span class="ms-1 fw-semibold text-dark">4.7</span>
              </div>
              <button class="btn btn-outline-info rounded-pill px-4 py-2 fw-semibold">
                View Profile
              </button>
            </div>
          </div>
        </div>

        <div class="text-center mt-5">
          <button class="bg-info text-white px-4 py-3 rounded-full btn-cyan-hover fw-semibold shadow-lg border-0">
            View All Doctors
          </button>
        </div>
      </div>
    </section>

    <!-- Contact Us Section -->
    <section id="contact" class="py-5 bg-white">
      <div class="container px-4">
        <div class="text-center mb-5">
          <h2 class="fs-1 fw-bold text-dark mb-3">Contact Us</h2>
          <p class="fs-4 text-secondary">Get in touch with our team</p>
        </div>

        <div class="row g-5">
          <!-- Contact Form -->
          <div class="col-md-6">
            <div class="bg-white rounded-3 shadow-lg p-4 border border-info border-opacity-25">
              <div class="mb-4">
                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="d-block text-dark fw-semibold mb-2">Name</label>
                    <input 
                      type="text"
                      placeholder="Your name"
                      class="form-control"
                    />
                  </div>
                  <div class="col-md-6">
                    <label class="d-block text-dark fw-semibold mb-2">Email Address</label>
                    <input 
                      type="email"
                      placeholder="your.email@example.com"
                      class="form-control"
                    />
                  </div>
                </div>

                <div class="row g-3 mb-3">
                  <div class="col-md-6">
                    <label class="d-block text-dark fw-semibold mb-2">Subject</label>
                    <input 
                      type="text"
                      placeholder="Subject"
                      class="form-control"
                    />
                  </div>
                  <div class="col-md-6">
                    <label class="d-block text-dark fw-semibold mb-2">Phone Number</label>
                    <input 
                      type="tel"
                      placeholder="+1 (555) 000-0000"
                      class="form-control"
                    />
                  </div>
                </div>

                <div class="mb-3">
                  <label class="d-block text-dark fw-semibold mb-2">Message</label>
                  <textarea 
                    rows="4"
                    placeholder="Your message..."
                    class="form-control"
                  ></textarea>
                </div>

                <button class="w-100 bg-info text-white py-3 rounded-3 btn-cyan-hover fw-semibold shadow-lg border-0">
                  Send Message
                </button>
              </div>
            </div>
          </div>

          <!-- Contact Image with Doctor -->
          <div class="col-md-6 position-relative">
            <div class="position-absolute top-0 end-0 bg-info bg-opacity-50 rounded-circle opacity-30" style="width: 10rem; height: 10rem; filter: blur(40px);"></div>
            <div class="position-absolute bottom-0 start-0 bg-info bg-opacity-50 rounded-circle opacity-30" style="width: 8rem; height: 8rem; filter: blur(40px);"></div>
            
            <div class="position-relative rounded-3 p-4 shadow-lg h-100 d-flex align-items-center justify-content-center" style="background: linear-gradient(135deg, #ecfeff, #ffffff);">
              <div class="text-center">
                <div class="rounded-circle mx-auto mb-4 d-flex align-items-center justify-content-center bg-info bg-opacity-10 shadow-lg" style="width: 12rem; height: 12rem;">
                  <i class="bi bi-telephone-inbound" style="font-size: 5rem; color: #00b8d4;"></i>
                </div>
                <div class="d-flex flex-column gap-3">
                  <div class="bg-white rounded-3 p-3 shadow-lg mb-3">
                    <div class="d-flex align-items-center">
                      <svg class="text-info me-3" style="width: 1.5rem; height: 1.5rem;" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>
                      </svg>
                      <div class="text-start">
                        <p class="small text-secondary mb-0">Phone</p>
                        <p class="fw-semibold text-dark mb-0">+1 (555) 123-4567</p>
                      </div>
                    </div>
                  </div>

                  <div class="bg-white rounded-3 p-3 shadow-lg">
                    <div class="d-flex align-items-center">
                      <svg class="text-info me-3" style="width: 1.5rem; height: 1.5rem;" fill="currentColor" viewBox="0 0 24 24">
                        <path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>
                      </svg>
                      <div class="text-start">
                        <p class="small text-secondary mb-0">Email</p>
                        <p class="fw-semibold text-dark mb-0">support@medcare.com</p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Find Us Here (Map Section) -->
    <section class="py-5" style="background: linear-gradient(to bottom, #ecfeff, #ffffff);">
      <div class="container px-4">
        <div class="text-center mb-5">
          <h2 class="fs-1 fw-bold text-dark mb-3">Find Us Here</h2>
          <p class="fs-4 text-secondary">Visit our medical center</p>
        </div>

        <div class="row g-4 mb-5">
          <div class="col-md-4">
            <div class="bg-white rounded-3 p-4 shadow-lg text-center">
              <div class="bg-info bg-opacity-10 rounded-circle d-flex align-items-center justify-content-center mx-auto mb-3" style="width: 4rem; height: 4rem;">
                <svg class="text-info" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>
                </svg>
              </div>
              <h3 class="fw-bold text-dark mb-2">Phone</h3>
              <p class="text-secondary mb-0">+1 (555) 123-4567</p>
            </div>
          </div>

          <div class="col-md-4">
            <div class="bg-white rounded-3 p-4 shadow-lg text-center">
              <div class="bg-info bg-opacity-10 rounded-circle d-flex align-items-center justify-content-center mx-auto mb-3" style="width: 4rem; height: 4rem;">
                <svg class="text-info" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>
                </svg>
              </div>
              <h3 class="fw-bold text-dark mb-2">Email</h3>
              <p class="text-secondary mb-0">contact@medcare.com</p>
            </div>
          </div>

          <div class="col-md-4">
            <div class="bg-white rounded-3 p-4 shadow-lg text-center">
              <div class="bg-info bg-opacity-10 rounded-circle d-flex align-items-center justify-content-center mx-auto mb-3" style="width: 4rem; height: 4rem;">
                <svg class="text-info" style="width: 2rem; height: 2rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/>
                </svg>
              </div>
              <h3 class="fw-bold text-dark mb-2">Location</h3>
              <p class="text-secondary mb-0">123 Medical Center Blvd</p>
            </div>
          </div>
        </div>

        <div class="rounded-3 shadow-lg overflow-hidden position-relative">
          <iframe
            title="India Map"
            src="https://www.google.com/maps?q=India&output=embed"
            class="w-100"
            style="border:0; height: 400px;"
            loading="lazy"
            referrerpolicy="no-referrer-when-downgrade"
            allowfullscreen
          ></iframe>
        </div>
      </div>
    </section>

    <!-- CTA Section - Be Our Subscriber -->
    <section class="py-5 bg-white position-relative overflow-hidden">
      <div class="position-absolute bottom-0 start-0 w-100 opacity-20" style="height: 8rem; background: linear-gradient(to top, #0ea5e9, transparent);"></div>
      
      <div class="container px-4 position-relative" style="z-index: 10;">
        <div class="mx-auto" style="max-width: 56rem;">
          <div class="rounded-3 p-5 shadow-lg text-center text-white position-relative overflow-hidden" style="background: linear-gradient(135deg, #0ea5e9, #0369a1);">
            <div class="position-absolute top-0 end-0 bg-white opacity-10 rounded-circle" style="width: 16rem; height: 16rem; margin-right: -8rem; margin-top: -8rem;"></div>
            <div class="position-absolute bottom-0 start-0 bg-white opacity-10 rounded-circle" style="width: 12rem; height: 12rem; margin-left: -6rem; margin-bottom: -6rem;"></div>
            
            <div class="position-relative" style="z-index: 10;">
              <div class="bg-white bg-opacity-25 rounded-circle d-flex align-items-center justify-content-center mx-auto mb-4" style="width: 6rem; height: 6rem; backdrop-filter: blur(4px);">
                <svg class="text-white" style="width: 3rem; height: 3rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/>
                </svg>
              </div>
              
              <h2 class="fs-1 fw-bold mb-3">Be Our Subscriber</h2>
              <p class="fs-4 mb-4 opacity-90">
                Stay updated with the latest health tips, news, and exclusive offers from MedCare
              </p>
              
              <div class="d-flex gap-3 mx-auto" style="max-width: 28rem;">
                <input 
                  type="email"
                  placeholder="Enter your email"
                  class="flex-fill px-4 py-3 rounded-full text-dark border-0"
                />
                <button class="bg-white text-info px-4 py-3 rounded-full btn-white-hover fw-semibold shadow-lg text-nowrap border-0">
                  Subscribe
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Footer -->
    <footer class="text-white py-5" style="background-color: #0e7490;">
      <div class="container px-4">
        <div class="row g-5 mb-5">
          <div class="col-md-6 col-lg-3">
            <div class="d-flex align-items-center mb-4">
              <svg class="text-white opacity-75" style="width: 2.2rem; height: 2.2rem;" fill="currentColor" viewBox="0 0 24 24">
                <path d="M19.5 8.5c0-1.38-1.12-2.5-2.5-2.5s-2.5 1.12-2.5 2.5c0 .37.08.72.24 1.03l-2.1 2.1c-.31-.16-.66-.24-1.03-.24-.37 0-.72.08-1.03.24l-2.1-2.1c.16-.31.24-.66.24-1.03 0-1.38-1.12-2.5-2.5-2.5s-2.5 1.12-2.5 2.5.12 2.5 2.5 2.5c.37 0 .72-.08 1.03-.24l2.1 2.1c-.16.31-.24.66-.24 1.03 0 1.38 1.12 2.5 2.5 2.5s2.5-1.12 2.5-2.5c0-.37-.08-.72-.24-1.03l2.1-2.1c.31.16.66.24 1.03.24 1.38 0 2.5-1.12 2.5-2.5z"/>
              </svg>
              <span class="fs-3 fw-bold ms-3">MedCare</span>
            </div>
            <p class="text-white opacity-90 lh-lg mb-0">
              Providing quality healthcare services with compassion and excellence since 2023.
            </p>
          </div>

          <div class="col-md-6 col-lg-3">
            <h4 class="fs-4 fw-bold mb-4">Quick Links</h4>
            <ul class="list-unstyled d-flex flex-column gap-2">
              <li><a href="#home" class="text-white opacity-90 text-decoration-none footer-link-hover">Home</a></li>
              <li><a href="#services" class="text-white opacity-90 text-decoration-none footer-link-hover">Services</a></li>
              <li><a href="#speciality" class="text-white opacity-90 text-decoration-none footer-link-hover">Speciality</a></li>
              <li><a href="#doctors" class="text-white opacity-90 text-decoration-none footer-link-hover">Doctors</a></li>
              <li><a href="#contact" class="text-white opacity-90 text-decoration-none footer-link-hover">Contact</a></li>
            </ul>
          </div>

          <div class="col-md-6 col-lg-3">
            <h4 class="fs-4 fw-bold mb-4">Services</h4>
            <ul class="list-unstyled d-flex flex-column gap-2">
              <li><a href="#" class="text-white opacity-90 text-decoration-none footer-link-hover">Emergency Care</a></li>
              <li><a href="#" class="text-white opacity-90 text-decoration-none footer-link-hover">Online Consultation</a></li>
              <li><a href="#" class="text-white opacity-90 text-decoration-none footer-link-hover">Dental Services</a></li>
              <li><a href="#" class="text-white opacity-90 text-decoration-none footer-link-hover">Diagnostics</a></li>
              <li><a href="#" class="text-white opacity-90 text-decoration-none footer-link-hover">Appointments</a></li>
            </ul>
          </div>

          <div class="col-md-6 col-lg-3">
            <h4 class="fs-4 fw-bold mb-4">Contact Info</h4>
            <ul class="list-unstyled d-flex flex-column gap-3">
              <li class="d-flex align-items-start">
                <svg class="me-3 mt-1 flex-shrink-0" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/>
                </svg>
                <span class="text-white opacity-90">123 Medical Center Blvd,<br/>Healthcare District</span>
              </li>
              <li class="d-flex align-items-center">
                <svg class="me-3" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/>
                </svg>
                <span class="text-white opacity-90">+1 (555) 123-4567</span>
              </li>
              <li class="d-flex align-items-center">
                <svg class="me-3" style="width: 1.25rem; height: 1.25rem;" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>
                </svg>
                <span class="text-white opacity-90">support@medcare.com</span>
              </li>
            </ul>
          </div>
        </div>

        <div class="border-top border-white border-opacity-25 pt-4">
          <div class="d-flex flex-column flex-md-row justify-content-between align-items-center">
            <p class="text-white opacity-90 mb-3 mb-md-0">
              &copy; 2025 MedCare. All rights reserved.
            </p>
            <div class="d-flex gap-3">
              <a href="#" class="social-icon rounded-circle d-flex align-items-center justify-content-center text-decoration-none text-white" style="width: 2.5rem; height: 2.5rem; background-color: #0e7490;">
                <span class="fw-bold">f</span>
              </a>
              <a href="#" class="social-icon rounded-circle d-flex align-items-center justify-content-center text-decoration-none text-white" style="width: 2.5rem; height: 2.5rem; background-color: #0e7490;">
                <span class="fw-bold">in</span>
              </a>
              <a href="#" class="social-icon rounded-circle d-flex align-items-center justify-content-center text-decoration-none text-white" style="width: 2.5rem; height: 2.5rem; background-color: #0e7490;">
                <span class="fw-bold">tw</span>
              </a>
              <a href="#" class="social-icon rounded-circle d-flex align-items-center justify-content-center text-decoration-none text-white" style="width: 2.5rem; height: 2.5rem; background-color: #0e7490;">
                <span class="fw-bold">ig</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const showBookingModal = ref(false)
const booking = ref({
  name: '',
  phone: '',
  age: null,
  gender: '',
  category: '',
  date: '',
  time: '',
  reason: ''
})

const submitBooking = () => {
  // Placeholder: integrate with backend when ready
  console.log('Booking submitted:', booking.value)
  showBookingModal.value = false
  // reset form
  booking.value = { name: '', phone: '', age: null, gender: '', category: '', date: '', time: '', reason: '' }
}
</script>

<style scoped>
.animate-float {
  animation: float 6s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-20px); }
}

.animate-fade-in {
  animation: fadeIn 1s ease-in;
}

@keyframes fadeIn {
  from { 
    opacity: 0; 
    transform: translateY(20px); 
  }
  to { 
    opacity: 1; 
    transform: translateY(0); 
  }
}

/* Smooth scrolling */
html {
  scroll-behavior: smooth;
}

/* Hover effect for doctor cards */
.doctor-card {
  transition: background-color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
}

.doctor-card:hover {
  background-color: #e0f7fa;
  transform: translateY(-4px);
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.15);
}

/* Hover effect for quick action cards */
.quick-card {
  transition: background-color 0.25s ease, color 0.25s ease, transform 0.25s ease, box-shadow 0.25s ease;
}

.quick-card:hover {
  background-color: #06b6d4; /* teal/blue */
  transform: translateY(-4px);
  box-shadow: 0 12px 30px rgba(6, 182, 212, 0.35);
}

/* Hover effects for navigation and buttons */
.nav-link-hover:hover {
  color: #06b6d4 !important;
}

.login-btn-hover:hover {
  background-color: #ecfeff !important;
}

.register-btn-hover:hover {
  background-color: #0891b2 !important;
}

.more-info-hover:hover {
  background-color: #ecfeff !important;
}

.service-card-hover:hover {
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04) !important;
}

.btn-cyan-hover:hover {
  background-color: #0891b2 !important;
}

.btn-white-hover:hover {
  background-color: #ecfeff !important;
}

.close-btn-hover:hover {
  opacity: 0.8;
}

.footer-link-hover:hover {
  color: #ffffff !important;
}

.social-icon:hover {
  background-color: #0891b2 !important;
}
</style>