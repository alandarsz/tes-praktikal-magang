<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-500 to-purple-600">
    <div class="bg-white p-8 rounded-lg shadow-xl w-full max-w-md">
      <h1 class="text-3xl font-bold text-center mb-6 text-gray-800">Restaurant Management</h1>
      <h2 class="text-xl text-center mb-8 text-gray-600">Admin Login</h2>
      
      <form @submit.prevent="handleLogin" class="space-y-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Username</label>
          <input
            v-model="form.username"
            type="text"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="Enter username"
          />
        </div>
        
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Password</label>
          <input
            v-model="form.password"
            type="password"
            required
            class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
            placeholder="Enter password"
          />
        </div>
        
        <button
          type="submit"
          :disabled="loading"
          class="w-full bg-blue-600 text-white py-2 px-4 rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition"
        >
          {{ loading ? 'Logging in...' : 'Login' }}
        </button>
      </form>
      
      <div v-if="error" class="mt-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded">
        {{ error }}
      </div>
      
      <div class="mt-6 text-center text-sm text-gray-600">
        <p>Default credentials:</p>
        <p class="font-mono">Username: admin</p>
        <p class="font-mono">Password: admin123</p>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api/api.js'
import { showToast } from '../utils/toast.js'

export default {
  name: 'Login',
  data() {
    return {
      form: {
        username: '',
        password: ''
      },
      loading: false,
      error: ''
    }
  },
  methods: {
    async handleLogin() {
      this.loading = true
      this.error = ''
      
      try {
        const response = await api.post('/auth/login', this.form)
        
        if (response.data.token) {
          localStorage.setItem('authToken', response.data.token)
          showToast('Login successful!', 'success')
          this.$router.push('/menu')
        }
      } catch (error) {
        this.error = error.response?.data?.message || 'Login failed. Please check your credentials.'
        showToast(this.error, 'error')
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

