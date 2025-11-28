<template>
  <div class="min-h-screen bg-gray-100">
    <!-- Header -->
    <div class="bg-white shadow-md">
      <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
        <h1 class="text-2xl font-bold text-gray-800">Menu Management</h1>
        <div class="flex gap-4 items-center">
          <button
            @click="$router.push('/orders')"
            class="px-4 py-2 bg-purple-600 text-white rounded-lg hover:bg-purple-700"
          >
            Orders
          </button>
          <button
            @click="handleLogout"
            class="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700"
          >
            Logout
          </button>
        </div>
      </div>
    </div>

    <div class="max-w-7xl mx-auto px-4 py-8">
      <!-- Search, Filter and Add Button -->
      <div class="mb-6 flex flex-wrap gap-4 items-center">
        <input
          v-model="searchQuery"
          @input="fetchMenu"
          type="text"
          placeholder="Search menu..."
          class="flex-1 min-w-[200px] px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        />
        <select
          v-model="categoryFilter"
          @change="fetchMenu"
          class="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent bg-white font-medium"
        >
          <option value="">📋 Semua Kategori</option>
          <option value="Makanan">🍽️ Makanan</option>
          <option value="Minuman">🥤 Minuman</option>
          <option value="Dessert">🍰 Dessert</option>
          <option value="Snack">🍿 Snack</option>
        </select>
        <button
          @click="$router.push('/menu/add')"
          class="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 font-medium shadow-md hover:shadow-lg transition"
        >
          + Add Menu
        </button>
      </div>
      
      <!-- Category Filter Info -->
      <div v-if="categoryFilter" class="mb-4 px-4 py-2 bg-blue-50 border border-blue-200 rounded-lg">
        <p class="text-sm text-blue-800">
          <span class="font-semibold">Filter Aktif:</span> Menampilkan menu kategori <span class="font-bold">{{ categoryFilter }}</span>
          <button 
            @click="categoryFilter = ''; fetchMenu()" 
            class="ml-2 text-blue-600 hover:text-blue-800 underline"
          >
            Hapus filter
          </button>
        </p>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="text-center py-12">
        <div class="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
        <p class="text-gray-600 mt-4">Memuat menu...</p>
      </div>

      <!-- Menu Grouped by Category -->
      <div v-else-if="groupedMenu.length > 0" class="space-y-10">
        <div
          v-for="(group, index) in groupedMenu"
          :key="group.kategori"
          class="category-section"
        >
          <!-- Visual Separator (except for first category) -->
          <div v-if="index > 0" class="mb-6 border-t-2 border-gray-300"></div>
          
          <!-- Category Header -->
          <div 
            :class="getCategoryHeaderClass(group.kategori)"
            class="mb-6 px-6 py-5 rounded-lg shadow-md border-l-4 sticky top-0 z-10 backdrop-blur-sm bg-opacity-95"
          >
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-4">
                <span class="text-4xl">{{ getCategoryIcon(group.kategori) }}</span>
                <div>
                  <h2 class="text-2xl font-bold tracking-wide">{{ group.kategori }}</h2>
                  <p class="text-sm opacity-90 mt-1 font-medium">{{ group.items.length }} {{ group.items.length === 1 ? 'item' : 'items' }}</p>
                </div>
              </div>
            </div>
          </div>

          <!-- Menu Grid for This Category -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6 mb-6">
            <div
              v-for="item in group.items"
              :key="item.id"
              class="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-xl transition-all duration-300 transform hover:-translate-y-1"
            >
              <div class="relative w-full h-64 bg-gradient-to-br from-gray-100 to-gray-200 flex items-center justify-center overflow-hidden">
                <span v-if="!item.gambar" class="text-gray-400 text-6xl">🍽️</span>
                <img 
                  v-else 
                  :src="getImageUrl(item.gambar)" 
                  :alt="item.nama" 
                  class="w-full h-full object-contain p-2"
                  @error="handleImageError"
                />
              </div>
              <div class="p-4">
                <h3 class="text-xl font-bold text-gray-800 mb-2">{{ item.nama }}</h3>
                <p class="text-gray-600 text-sm mb-2 line-clamp-2">{{ item.deskripsi }}</p>
                <div class="flex justify-between items-center mb-4">
                  <span class="text-lg font-bold text-green-600">Rp {{ formatPrice(item.harga) }}</span>
                  <span 
                    :class="getCategoryClass(item.kategori)"
                    class="px-3 py-1 rounded-full text-sm font-semibold"
                  >
                    {{ item.kategori }}
                  </span>
                </div>
                <div class="flex gap-2">
                  <button
                    @click="editMenu(item.id)"
                    class="flex-1 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
                  >
                    Edit
                  </button>
                  <button
                    @click="deleteMenu(item.id)"
                    class="flex-1 px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition"
                  >
                    Delete
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Empty State -->
      <div v-else class="text-center py-12 bg-white rounded-lg shadow-sm">
        <div class="text-6xl mb-4">🍽️</div>
        <p class="text-gray-600 text-lg font-semibold mb-2">
          {{ categoryFilter ? `Tidak ada menu dalam kategori "${categoryFilter}"` : 'Belum ada menu' }}
        </p>
        <p class="text-gray-500 text-sm mb-4">
          {{ categoryFilter ? 'Coba pilih kategori lain atau hapus filter' : 'Mulai dengan menambahkan menu pertama Anda' }}
        </p>
        <button
          v-if="!categoryFilter"
          @click="$router.push('/menu/add')"
          class="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 font-medium"
        >
          + Tambah Menu Pertama
        </button>
      </div>

      <!-- Pagination (Only show if we have many items) -->
      <div v-if="totalPages > 1 && total > 100" class="mt-6 flex justify-center gap-2">
        <button
          @click="changePage(currentPage - 1)"
          :disabled="currentPage === 1"
          class="px-4 py-2 border border-gray-300 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed hover:bg-gray-50"
        >
          Previous
        </button>
        <span class="px-4 py-2 text-gray-700">
          Page {{ currentPage }} of {{ totalPages }}
        </span>
        <button
          @click="changePage(currentPage + 1)"
          :disabled="currentPage === totalPages"
          class="px-4 py-2 border border-gray-300 rounded-lg disabled:opacity-50 disabled:cursor-not-allowed hover:bg-gray-50"
        >
          Next
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import api from '../api/api.js'
import { showToast } from '../utils/toast.js'

export default {
  name: 'MenuList',
  data() {
    return {
      menuItems: [],
      loading: false,
      searchQuery: '',
      categoryFilter: '',
      currentPage: 1,
      perPage: 1000, // Increased to get all items for proper grouping
      total: 0
    }
  },
  computed: {
    totalPages() {
      return Math.ceil(this.total / this.perPage)
    },
    groupedMenu() {
      if (!this.menuItems || this.menuItems.length === 0) {
        return []
      }

      // Use all menu items - backend already filters by category if filter is active
      const itemsToGroup = this.menuItems
      
      // Define category order
      const categoryOrder = ['Makanan', 'Minuman', 'Dessert', 'Snack']
      
      // Group items by category - don't filter here, backend already did it
      const grouped = {}
      itemsToGroup.forEach(item => {
        const kategori = item.kategori || 'Lainnya'
        
        // Add all items to their respective categories
        if (!grouped[kategori]) {
          grouped[kategori] = {
            kategori: kategori,
            items: []
          }
        }
        grouped[kategori].items.push(item)
      })

      // Convert to array and sort by category order
      const result = Object.values(grouped)
      
      // Sort categories by predefined order, then alphabetically for others
      result.sort((a, b) => {
        const indexA = categoryOrder.indexOf(a.kategori)
        const indexB = categoryOrder.indexOf(b.kategori)
        
        if (indexA !== -1 && indexB !== -1) {
          return indexA - indexB
        }
        if (indexA !== -1) return -1
        if (indexB !== -1) return 1
        return a.kategori.localeCompare(b.kategori)
      })

      // Sort items within each category by created_at (newest first)
      result.forEach(group => {
        group.items.sort((a, b) => {
          const dateA = new Date(a.created_at || 0)
          const dateB = new Date(b.created_at || 0)
          return dateB - dateA
        })
      })

      return result
    }
  },
  mounted() {
    this.fetchMenu()
  },
  methods: {
    async fetchMenu() {
      this.loading = true
      // Reset to page 1 when filter changes
      this.currentPage = 1
      try {
        const params = {
          page: this.currentPage,
          per_page: this.perPage // 1000 items should be enough for most restaurants
        }
        if (this.searchQuery && this.searchQuery.trim()) {
          params.search = this.searchQuery.trim()
        }
        if (this.categoryFilter && this.categoryFilter.trim()) {
          params.category = this.categoryFilter.trim()
        }
        
        const response = await api.get('/menu', { params })
        this.menuItems = response.data.data || []
        this.total = response.data.total || 0
        
        // Debug: Log received data
        console.log('Fetched menu items:', this.menuItems.length)
        console.log('Categories found:', [...new Set(this.menuItems.map(item => item.kategori))])
      } catch (error) {
        console.error('Error fetching menu:', error)
        showToast('Failed to fetch menu items', 'error')
        this.menuItems = []
        this.total = 0
      } finally {
        this.loading = false
      }
    },
    editMenu(id) {
      this.$router.push(`/menu/edit/${id}`)
    },
    async deleteMenu(id) {
      if (!confirm('Are you sure you want to delete this menu item?')) {
        return
      }
      
      try {
        const response = await api.delete(`/menu/${id}`)
        showToast('Menu deleted successfully', 'success')
        this.fetchMenu()
      } catch (error) {
        console.error('Delete error:', error)
        console.error('Error response:', error.response)
        
        // Get error message
        let errorMessage = 'Failed to delete menu'
        if (error.response?.data) {
          errorMessage = error.response.data.message || errorMessage
        } else if (error.message) {
          errorMessage = error.message
        }
        
        showToast(errorMessage, 'error')
        
        // Handle authentication errors (401 or 422 for JWT)
        if (error.response?.status === 401 || error.response?.status === 422) {
          const errorData = error.response?.data
          if (errorData?.error && (
            errorData.error === 'token_expired' || 
            errorData.error === 'invalid_token' || 
            errorData.error === 'missing_token'
          )) {
            showToast('Session expired. Please login again.', 'error')
            setTimeout(() => {
              this.$router.push('/login')
            }, 2000)
          }
        }
      }
    },
    changePage(page) {
      this.currentPage = page
      this.fetchMenu()
    },
    formatPrice(price) {
      return new Intl.NumberFormat('id-ID').format(price)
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
    handleLogout() {
      localStorage.removeItem('authToken')
      this.$router.push('/login')
    },
    getCategoryClass(kategori) {
      const categoryStyles = {
        'Makanan': 'bg-orange-100 text-orange-800 border border-orange-200',
        'Minuman': 'bg-blue-100 text-blue-800 border border-blue-200',
        'Dessert': 'bg-pink-100 text-pink-800 border border-pink-200',
        'Snack': 'bg-yellow-100 text-yellow-800 border border-yellow-200'
      }
      return categoryStyles[kategori] || 'bg-gray-100 text-gray-800 border border-gray-200'
    },
    getCategoryHeaderClass(kategori) {
      const headerStyles = {
        'Makanan': 'bg-orange-50 border-orange-400 text-orange-900',
        'Minuman': 'bg-blue-50 border-blue-400 text-blue-900',
        'Dessert': 'bg-pink-50 border-pink-400 text-pink-900',
        'Snack': 'bg-yellow-50 border-yellow-400 text-yellow-900'
      }
      return headerStyles[kategori] || 'bg-gray-50 border-gray-400 text-gray-900'
    },
    getCategoryIcon(kategori) {
      const icons = {
        'Makanan': '🍽️',
        'Minuman': '🥤',
        'Dessert': '🍰',
        'Snack': '🍿'
      }
      return icons[kategori] || '📦'
    }
  }
}
</script>

