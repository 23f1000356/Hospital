import api from './api';

export const appointmentService = {
  async bookAppointment(doctorId, appointmentData) {
    try {
      // Validate doctor ID
      const doctorIdInt = parseInt(doctorId);
      if (!doctorIdInt || isNaN(doctorIdInt)) {
        throw new Error('Invalid doctor ID');
      }
      
      // Convert date to YYYY-MM-DD format if it's a string
      let formattedDate = appointmentData.appointment_date || appointmentData.date;
      
      if (!formattedDate || formattedDate.trim() === '') {
        throw new Error('Appointment date is required');
      }
      
      // If date doesn't match YYYY-MM-DD format, try to convert it
      if (typeof formattedDate === 'string' && !formattedDate.match(/^\d{4}-\d{2}-\d{2}$/)) {
        const dateObj = new Date(formattedDate);
        if (isNaN(dateObj.getTime())) {
          throw new Error(`Invalid date format: ${formattedDate}`);
        }
        formattedDate = dateObj.toISOString().split('T')[0];
      }
      
      // Format time as HH:MM if needed
      let formattedTime = appointmentData.appointment_time || appointmentData.time;
      
      if (!formattedTime || formattedTime.trim() === '') {
        throw new Error('Appointment time is required');
      }
      
      if (typeof formattedTime === 'string' && !formattedTime.match(/^\d{2}:\d{2}$/)) {
        // Try to extract HH:MM from the string
        const timeMatch = formattedTime.match(/(\d{1,2}):(\d{2})/);
        if (!timeMatch) {
          throw new Error(`Invalid time format: ${formattedTime}`);
        }
        formattedTime = `${String(parseInt(timeMatch[1])).padStart(2, '0')}:${timeMatch[2]}`;
      }
      
      // Prioritize disease_category over reason - this is what the user selected
      const diseaseCategory = appointmentData.disease_category || appointmentData.reason || '';
      const reason = appointmentData.reason || appointmentData.disease_category || 'General Consultation';
      
      const payload = {
        doctor_id: doctorIdInt,
        appointment_date: formattedDate,
        appointment_time: formattedTime,
        reason: diseaseCategory || reason,  // Use disease_category as reason if provided
        disease_category: diseaseCategory  // Include disease_category from frontend
      };
      
      console.log('Appointment payload - disease_category:', diseaseCategory, 'reason:', reason);
      
      console.log('Booking appointment with payload:', payload);
      
      const response = await api.post('/appointments/', payload);
      return response.data;
    } catch (error) {
      console.error('Appointment booking error:', {
        status: error.response?.status,
        data: error.response?.data,
        message: error.message,
        fullError: error
      });
      throw error.response?.data?.error || error.message || 'Failed to book appointment';
    }
  },

  async cancelAppointment(appointmentId) {
    try {
      const response = await api.put(`/appointments/${appointmentId}/cancel`);
      return response.data;
    } catch (error) {
      throw error.response?.data?.error || 'Failed to cancel appointment';
    }
  },

  async getDoctorAppointments(doctorId) {
    try {
      const response = await api.get(`/appointments/doctor/${doctorId}`);
      return response.data;
    } catch (error) {
      console.error('Error fetching appointments:', error);
      return [];
    }
  },

  async getPatientAppointments(patientId) {
    try {
      // Use the patient endpoint which returns current user's appointments
      const response = await api.get('/patient/appointments');
      return response.data;
    } catch (error) {
      console.error('Error fetching patient appointments:', error);
      return [];
    }
  },

  async getAvailableTimeSlots(doctorId, date) {
    try {
      const response = await api.get('/appointments/available-time-slots', {
        params: {
          doctor_id: doctorId,
          date: date
        }
      });
      
      // Filter out past time slots on the client side as well (for today)
      const data = response.data;
      const today = new Date().toISOString().split('T')[0];
      const now = new Date();
      const currentHour = now.getHours();
      const currentMinute = now.getMinutes();
      
      if (date === today && data.available_slots) {
        // Filter out past time slots for today
        data.available_slots = data.available_slots.filter(slot => {
          const [hour, minute] = slot.split(':').map(Number);
          const slotTime = new Date();
          slotTime.setHours(hour, minute || 0, 0, 0);
          return slotTime >= now;
        });
      }
      
      return data;
    } catch (error) {
      console.error('Error fetching available time slots:', error);
      // Return default time slots if API fails, but filter past times for today
      const today = new Date().toISOString().split('T')[0];
      const now = new Date();
      const defaultSlots = [];
      for (let hour = 9; hour < 21; hour++) {
        const slotStr = `${hour.toString().padStart(2, '0')}:00`;
        if (date === today) {
          const [slotHour] = slotStr.split(':').map(Number);
          const slotTime = new Date();
          slotTime.setHours(slotHour, 0, 0, 0);
          if (slotTime >= now) {
            defaultSlots.push(slotStr);
          }
        } else {
          defaultSlots.push(slotStr);
        }
      }
      return {
        availability_set: false,
        available_slots: defaultSlots
      };
    }
  }
};

export default appointmentService;
