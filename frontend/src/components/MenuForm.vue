<template>
  <div class="min-h-screen bg-gray-100">
    <!-- Header -->
    <div class="bg-white shadow-md">
      <div class="max-w-4xl mx-auto px-4 py-4 flex justify-between items-center">
        <h1 class="text-2xl font-bold text-gray-800">
          {{ isEdit ? 'Edit Menu' : 'Add New Menu' }}
        </h1>
        <button
          @click="$router.push('/menu')"
          class="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700"
        >
          Back to Menu
        </button>
      </div>
    </div>

    <div class="max-w-4xl mx-auto px-4 py-8">
      <div class="bg-white rounded-lg shadow-md p-6">
        <form @submit.prevent="handleSubmit" class="space-y-6">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Menu Name *</label>
            <input
              v-model="form.nama"
              type="text"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter menu name"
            />
            <span v-if="errors.nama" class="text-red-500 text-sm">{{ errors.nama }}</span>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Description *</label>
            <textarea
              v-model="form.deskripsi"
              required
              rows="4"
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              placeholder="Enter menu description"
            ></textarea>
            <span v-if="errors.deskripsi" class="text-red-500 text-sm">{{ errors.deskripsi }}</span>
          </div>

          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Price (Rupiah) *</label>
              <div class="relative">
                <span class="absolute left-4 top-1/2 transform -translate-y-1/2 text-gray-600 font-medium">Rp</span>
                <input
                  v-model="hargaDisplay"
                  type="text"
                  @input="handlePriceInput"
                  @blur="formatPriceDisplay"
                  required
                  class="w-full pl-12 pr-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  placeholder="25.000"
                />
              </div>
              <span v-if="errors.harga" class="text-red-500 text-sm">{{ errors.harga }}</span>
              <p class="text-xs text-gray-500 mt-1">Contoh: 25.000 atau 25000</p>
            </div>

            <div>
              <label class="block text-sm font-medium text-gray-700 mb-2">Category *</label>
              <select
                v-model="form.kategori"
                required
                class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Select category</option>
                <option value="Makanan">Makanan</option>
                <option value="Minuman">Minuman</option>
                <option value="Dessert">Dessert</option>
                <option value="Snack">Snack</option>
              </select>
              <span v-if="errors.kategori" class="text-red-500 text-sm">{{ errors.kategori }}</span>
            </div>
          </div>

          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Image (Optional)</label>
            <div>
              <label class="block text-xs text-gray-600 mb-2">Upload Image File</label>
              <div class="border-2 border-dashed border-gray-300 rounded-lg p-6 text-center hover:border-blue-500 transition">
                <input
                  ref="fileInput"
                  type="file"
                  accept="image/png,image/jpeg,image/jpg,image/gif,image/webp"
                  @change="handleFileUpload"
                  class="hidden"
                  id="image-upload"
                />
                <label
                  for="image-upload"
                  class="cursor-pointer flex flex-col items-center"
                >
                  <svg class="w-12 h-12 text-gray-400 mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"></path>
                  </svg>
                  <span class="text-sm text-gray-600">
                    <span class="text-blue-600 font-medium">Click to upload</span> or drag and drop
                  </span>
                  <span class="text-xs text-gray-500 mt-1">PNG, JPG, GIF, WEBP (Max 5MB)</span>
                </label>
              </div>
              <div v-if="uploading" class="mt-2">
                <div class="flex items-center text-blue-500 text-sm">
                  <svg class="animate-spin -ml-1 mr-2 h-4 w-4" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Uploading...
                </div>
              </div>
              <div v-if="errors.upload" class="mt-2">
                <span class="text-red-500 text-sm">{{ errors.upload }}</span>
              </div>
              <div v-if="uploadedFileName" class="mt-2">
                <span class="text-green-600 text-sm">✓ {{ uploadedFileName }}</span>
              </div>
            </div>
          </div>

          <div v-if="form.gambar" class="mt-4">
            <label class="block text-sm font-medium text-gray-700 mb-2">Preview</label>
            <div class="relative w-full max-w-md h-64 bg-gradient-to-br from-gray-100 to-gray-200 rounded-lg border border-gray-300 flex items-center justify-center overflow-hidden">
              <img 
                :src="getImageUrl(form.gambar)" 
                :alt="form.nama" 
                class="w-full h-full object-contain p-4"
                @error="handleImageError"
              />
            </div>
          </div>

          <div class="flex gap-4 pt-4">
            <button
              type="submit"
              :disabled="loading"
              class="flex-1 px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 font-medium disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {{ loading ? 'Saving...' : (isEdit ? 'Update Menu' : 'Add Menu') }}
            </button>
            <button
              type="button"
              @click="$router.push('/menu')"
              class="flex-1 px-6 py-3 bg-gray-600 text-white rounded-lg hover:bg-gray-700 font-medium"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api/api.js'
import { showToast } from '../utils/toast.js'
import axios from 'axios'

export default {
  name: 'MenuForm',
  props: {
    id: {
      type: String,
      default: null
    }
  },
  data() {
    return {
      form: {
        nama: '',
        deskripsi: '',
        harga: 0,
        kategori: '',
        gambar: ''
      },
      hargaDisplay: '',
      errors: {},
      loading: false,
      isEdit: false,
      uploading: false,
      uploadedFileName: ''
    }
  },
  mounted() {
    if (this.id) {
      this.isEdit = true
      this.fetchMenu()
    }
  },
  methods: {
    validateForm() {
      this.errors = {}
      let isValid = true

      if (!this.form.nama || this.form.nama.trim() === '') {
        this.errors.nama = 'Menu name is required'
        isValid = false
      }

      if (!this.form.deskripsi || this.form.deskripsi.trim() === '') {
        this.errors.deskripsi = 'Description is required'
        isValid = false
      }

      // Ensure harga is a number
      const hargaNum = typeof this.form.harga === 'string' ? this.parseRupiah(this.form.harga) : this.form.harga
      if (!hargaNum || hargaNum <= 0) {
        this.errors.harga = 'Price must be greater than 0'
        isValid = false
      } else {
        this.form.harga = hargaNum
      }

      if (!this.form.kategori) {
        this.errors.kategori = 'Category is required'
        isValid = false
      }

      return isValid
    },
    async handleFileUpload(event) {
      const file = event.target.files[0]
      if (!file) {
        this.uploadedFileName = ''
        return
      }
      
      // Validate file type
      const allowedTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/gif', 'image/webp']
      const fileExtension = file.name.split('.').pop().toLowerCase()
      const allowedExtensions = ['png', 'jpg', 'jpeg', 'gif', 'webp']
      
      if (!allowedTypes.includes(file.type) && !allowedExtensions.includes(fileExtension)) {
        this.errors.upload = 'Invalid file type. Allowed: PNG, JPG, JPEG, GIF, WEBP'
        this.uploadedFileName = ''
        event.target.value = ''
        showToast(this.errors.upload, 'error')
        return
      }
      
      // Validate file size (max 5MB)
      if (file.size > 5 * 1024 * 1024) {
        this.errors.upload = 'File size must be less than 5MB'
        this.uploadedFileName = ''
        event.target.value = ''
        showToast(this.errors.upload, 'error')
        return
      }
      
      this.uploading = true
      this.errors.upload = ''
      this.uploadedFileName = file.name
      
      try {
        const formData = new FormData()
        formData.append('image', file)
        
        console.log('Uploading file:', file.name, 'Size:', file.size, 'Type:', file.type)
        
        // Get token for manual header
        const token = localStorage.getItem('authToken')
        
        // Create axios instance for upload without default headers
        const uploadAxios = axios.create({
          baseURL: '/api',
          timeout: 30000
        })
        
        // Make upload request with proper headers
        const response = await uploadAxios.post('/menu/upload', formData, {
          headers: {
            'Authorization': token ? `Bearer ${token}` : '',
            // Don't set Content-Type - browser will set it with boundary
          }
        })
        
        console.log('Upload response:', response.data)
        
        // Set the uploaded image URL
        if (response.data && response.data.url) {
          this.form.gambar = response.data.url
          showToast('Image uploaded successfully', 'success')
        } else {
          throw new Error('Invalid response from server: ' + JSON.stringify(response.data))
        }
      } catch (error) {
        console.error('Upload error details:', {
          message: error.message,
          response: error.response?.data,
          status: error.response?.status,
          headers: error.response?.headers
        })
        
        let errorMsg = 'Failed to upload image'
        if (error.response?.data?.message) {
          errorMsg = error.response.data.message
        } else if (error.message) {
          errorMsg = error.message
        }
        
        this.errors.upload = errorMsg
        this.uploadedFileName = ''
        showToast(errorMsg, 'error')
        
        // Reset file input on error
        if (this.$refs.fileInput) {
          this.$refs.fileInput.value = ''
        }
      } finally {
        this.uploading = false
      }
    },
    handlePriceInput(event) {
      // Remove all non-digit characters
      let value = event.target.value.replace(/[^\d]/g, '')
      
      // Convert to number
      if (value === '') {
        this.form.harga = 0
        this.hargaDisplay = ''
      } else {
        this.form.harga = parseInt(value, 10)
        // Format with thousand separators
        this.hargaDisplay = this.formatRupiah(this.form.harga)
      }
    },
    formatPriceDisplay() {
      if (this.form.harga > 0) {
        this.hargaDisplay = this.formatRupiah(this.form.harga)
      }
    },
    formatRupiah(value) {
      if (!value || value === 0) return ''
      return new Intl.NumberFormat('id-ID').format(value)
    },
    parseRupiah(value) {
      // Remove all non-digit characters and parse
      const cleaned = value.toString().replace(/[^\d]/g, '')
      return cleaned === '' ? 0 : parseInt(cleaned, 10)
    },
    getImageUrl(url) {
      // If URL starts with /api/, it's a local upload, prepend base URL
      if (url && url.startsWith('/api/')) {
        return `http://localhost:5000${url}`
      }
      return url
    },
    handleImageError(event) {
      event.target.src = 'data:image/svg+xml,%3Csvg xmlns="http://www.w3.org/2000/svg" width="200" height="200"%3E%3Crect fill="%23ddd" width="200" height="200"/%3E%3Ctext fill="%23999" font-family="sans-serif" font-size="14" x="50%25" y="50%25" text-anchor="middle" dy=".3em"%3EImage not found%3C/text%3E%3C/svg%3E'
    },
    async fetchMenu() {
      this.loading = true
      try {
        const response = await api.get(`/menu/${this.id}`)
        this.form = response.data
        // Format harga for display
        if (this.form.harga) {
          this.hargaDisplay = this.formatRupiah(this.form.harga)
        }
      } catch (error) {
        showToast('Failed to fetch menu item', 'error')
        this.$router.push('/menu')
      } finally {
        this.loading = false
      }
    },
    async handleSubmit() {
      // Ensure harga is properly formatted as number before validation
      if (this.hargaDisplay) {
        this.form.harga = this.parseRupiah(this.hargaDisplay)
      }
      
      if (!this.validateForm()) {
        showToast('Please fix the form errors', 'error')
        return
      }

      // Ensure harga is a number (not string)
      const submitData = {
        ...this.form,
        harga: parseFloat(this.form.harga)
      }

      this.loading = true
      try {
        if (this.isEdit) {
          await api.put(`/menu/${this.id}`, submitData)
          showToast('Menu updated successfully', 'success')
        } else {
          await api.post('/menu', submitData)
          showToast('Menu created successfully', 'success')
        }
        this.$router.push('/menu')
      } catch (error) {
        console.error('Submit error:', error)
        showToast(error.response?.data?.message || 'Failed to save menu', 'error')
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

