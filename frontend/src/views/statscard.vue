<template>
  <div :class="[
    'border-0 shadow-sm rounded-3 p-4 stats-card',
    variantClasses[variant]
  ]">
    <div class="d-flex align-items-start justify-content-between">
      <div class="flex-fill">
        <p :class="[
          'small fw-medium mb-2',
          variant === 'primary' ? 'text-white' : 'text-secondary'
        ]"
        :style="variant === 'primary' ? 'opacity: 0.8;' : ''"
        >
          {{ title }}
        </p>
        <h3 :class="[
          'mt-2 fs-2 fw-bold mb-0',
          variant === 'primary' ? 'text-white' : 'text-dark'
        ]">
          {{ value }}
        </h3>
        <p v-if="trend" :class="[
          'mt-2 small fw-medium mb-0',
          trend === 'up' ? 'text-success' : 'text-danger',
          variant === 'primary' && 'text-white'
        ]"
        :style="variant === 'primary' ? 'opacity: 0.9;' : ''"
        >
          {{ trend === 'up' ? '↑' : '↓' }} {{ trendValue }}
        </p>
      </div>
      <div
        v-if="icon"
        :class="[
          'd-flex align-items-center justify-content-center rounded-3',
          variant === 'primary' ? 'bg-white bg-opacity-20' : 'bg-primary bg-opacity-10'
        ]"
        style="width: 3rem; height: 3rem;"
      >
        <span :class="[
          'fs-3',
          variant === 'primary' ? 'text-white' : 'text-primary'
        ]">
          {{ icon }}
        </span>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'StatsCard',
  props: {
    title: {
      type: String,
      required: true
    },
    value: {
      type: [String, Number],
      required: true
    },
    icon: {
      type: String,
      default: null
    },
    trend: {
      type: String,
      default: null
    },
    trendValue: {
      type: String,
      default: ''
    },
    variant: {
      type: String,
      default: 'default',
      validator: (value) => ['default', 'primary', 'accent', 'success'].includes(value)
    }
  },
  computed: {
    variantClasses() {
      return {
        default: 'bg-white',
        primary: 'bg-primary text-white',
        accent: 'bg-info bg-opacity-10 border border-info',
        success: 'bg-success bg-opacity-10 border border-success',
      }
    }
  }
}
</script>

<style scoped>
.stats-card {
  min-height: 9.5rem; /* ensures all stats cards have the same visual height */
}
</style>