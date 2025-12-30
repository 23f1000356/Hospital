/**
 * Frontend Validation Utility
 * Reusable validation functions for form fields
 */

// Email validation
export const validateEmail = (email) => {
  if (!email || email.trim() === '') {
    return { valid: false, message: 'Email is required' };
  }
  
  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (!emailRegex.test(email.trim())) {
    return { valid: false, message: 'Please enter a valid email address' };
  }
  
  return { valid: true, message: '' };
};

// Password validation
export const validatePassword = (password, minLength = 8) => {
  if (!password || password.trim() === '') {
    return { valid: false, message: 'Password is required' };
  }
  
  if (password.length < minLength) {
    return { valid: false, message: `Password must be at least ${minLength} characters long` };
  }
  
  // Check for at least one letter and one number
  const hasLetter = /[a-zA-Z]/.test(password);
  const hasNumber = /[0-9]/.test(password);
  
  if (!hasLetter || !hasNumber) {
    return { valid: false, message: 'Password must contain at least one letter and one number' };
  }
  
  return { valid: true, message: '' };
};

// Password confirmation validation
export const validatePasswordMatch = (password, confirmPassword) => {
  if (!confirmPassword || confirmPassword.trim() === '') {
    return { valid: false, message: 'Please confirm your password' };
  }
  
  if (password !== confirmPassword) {
    return { valid: false, message: 'Passwords do not match' };
  }
  
  return { valid: true, message: '' };
};

// Name validation
export const validateName = (name, fieldName = 'Name') => {
  if (!name || name.trim() === '') {
    return { valid: false, message: `${fieldName} is required` };
  }
  
  if (name.trim().length < 2) {
    return { valid: false, message: `${fieldName} must be at least 2 characters long` };
  }
  
  if (name.trim().length > 100) {
    return { valid: false, message: `${fieldName} must be less than 100 characters` };
  }
  
  // Allow letters, spaces, hyphens, and apostrophes
  const nameRegex = /^[a-zA-Z\s'-]+$/;
  if (!nameRegex.test(name.trim())) {
    return { valid: false, message: `${fieldName} can only contain letters, spaces, hyphens, and apostrophes` };
  }
  
  return { valid: true, message: '' };
};

// Phone number validation
export const validatePhone = (phone, required = false) => {
  if (!phone || phone.trim() === '') {
    if (required) {
      return { valid: false, message: 'Phone number is required' };
    }
    return { valid: true, message: '' }; // Optional field
  }
  
  // Remove spaces, dashes, and parentheses
  const cleanedPhone = phone.replace(/[\s\-\(\)]/g, '');
  
  // Check if it's a valid phone number (10-15 digits, optionally starting with +)
  const phoneRegex = /^(\+?\d{1,3})?\d{10,15}$/;
  if (!phoneRegex.test(cleanedPhone)) {
    return { valid: false, message: 'Please enter a valid phone number (10-15 digits)' };
  }
  
  return { valid: true, message: '' };
};

// Age validation
export const validateAge = (age, minAge = 0, maxAge = 150) => {
  if (age === null || age === undefined || age === '') {
    return { valid: false, message: 'Age is required' };
  }
  
  const ageNum = parseInt(age);
  if (isNaN(ageNum)) {
    return { valid: false, message: 'Age must be a valid number' };
  }
  
  if (ageNum < minAge || ageNum > maxAge) {
    return { valid: false, message: `Age must be between ${minAge} and ${maxAge}` };
  }
  
  return { valid: true, message: '' };
};

// Date validation
export const validateDate = (date, minDate = null, maxDate = null) => {
  if (!date || date.trim() === '') {
    return { valid: false, message: 'Date is required' };
  }
  
  const dateObj = new Date(date);
  if (isNaN(dateObj.getTime())) {
    return { valid: false, message: 'Please enter a valid date' };
  }
  
  if (minDate) {
    const minDateObj = new Date(minDate);
    if (dateObj < minDateObj) {
      return { valid: false, message: `Date must be on or after ${minDateObj.toLocaleDateString()}` };
    }
  }
  
  if (maxDate) {
    const maxDateObj = new Date(maxDate);
    if (dateObj > maxDateObj) {
      return { valid: false, message: `Date must be on or before ${maxDateObj.toLocaleDateString()}` };
    }
  }
  
  return { valid: true, message: '' };
};

// Time validation
export const validateTime = (time) => {
  if (!time || time.trim() === '') {
    return { valid: false, message: 'Time is required' };
  }
  
  // Check HH:MM format
  const timeRegex = /^([0-1]?[0-9]|2[0-3]):[0-5][0-9]$/;
  if (!timeRegex.test(time)) {
    return { valid: false, message: 'Please enter a valid time in HH:MM format' };
  }
  
  return { valid: true, message: '' };
};

// Required field validation
export const validateRequired = (value, fieldName) => {
  if (value === null || value === undefined || value === '' || (typeof value === 'string' && value.trim() === '')) {
    return { valid: false, message: `${fieldName} is required` };
  }
  
  return { valid: true, message: '' };
};

// Text length validation
export const validateLength = (text, minLength = 0, maxLength = Infinity, fieldName = 'Field') => {
  if (!text && minLength > 0) {
    return { valid: false, message: `${fieldName} is required` };
  }
  
  const textLength = text ? text.trim().length : 0;
  
  if (textLength < minLength) {
    return { valid: false, message: `${fieldName} must be at least ${minLength} characters long` };
  }
  
  if (textLength > maxLength) {
    return { valid: false, message: `${fieldName} must be less than ${maxLength} characters long` };
  }
  
  return { valid: true, message: '' };
};

// Number validation
export const validateNumber = (value, min = null, max = null, fieldName = 'Number') => {
  if (value === null || value === undefined || value === '') {
    return { valid: false, message: `${fieldName} is required` };
  }
  
  const num = parseFloat(value);
  if (isNaN(num)) {
    return { valid: false, message: `${fieldName} must be a valid number` };
  }
  
  if (min !== null && num < min) {
    return { valid: false, message: `${fieldName} must be at least ${min}` };
  }
  
  if (max !== null && num > max) {
    return { valid: false, message: `${fieldName} must be at most ${max}` };
  }
  
  return { valid: true, message: '' };
};

// Validate form object
export const validateForm = (formData, validationRules) => {
  const errors = {};
  let isValid = true;
  
  for (const [field, rules] of Object.entries(validationRules)) {
    const value = formData[field];
    
    for (const rule of rules) {
      const result = rule(value, formData);
      if (!result.valid) {
        errors[field] = result.message;
        isValid = false;
        break; // Stop at first error for this field
      }
    }
  }
  
  return { isValid, errors };
};

