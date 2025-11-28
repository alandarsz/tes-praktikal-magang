<template>
  <div class="min-h-screen bg-gray-100">
    <!-- Header -->
    <div class="bg-white shadow-md">
      <div class="max-w-7xl mx-auto px-4 py-4 flex justify-between items-center">
        <h1 class="text-2xl font-bold text-gray-800">Order Management</h1>
        <div class="flex gap-4 items-center">
          <button
            @click="$router.push('/menu')"
            class="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
          >
            Menu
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
      <!-- Filter and Add Button -->
      <div class="mb-6 flex gap-4 items-center">
        <select
          v-model="statusFilter"
          @change="fetchOrders"
          class="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        >
          <option value="">All Orders</option>
          <option value="pending">Pending</option>
          <option value="selesai">Selesai</option>
        </select>
        <button
          @click="showAddOrderModal = true"
          class="px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 font-medium"
        >
          + Add Order
        </button>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="text-center py-12">
        <p class="text-gray-600">Loading...</p>
      </div>

      <!-- Orders Table -->
      <div v-else-if="orders.length > 0" class="bg-white rounded-lg shadow-md overflow-hidden">
        <table class="w-full">
          <thead class="bg-gray-50">
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Order ID</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Customer</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Menu</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Quantity</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Total Price</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Status</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Actions</th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-gray-200">
            <tr v-for="order in orders" :key="order.id" class="hover:bg-gray-50">
              <td class="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">#{{ order.id }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ order.customer_name }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ order.menu_nama }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ order.quantity }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">Rp {{ formatPrice(order.total_price) }}</td>
              <td class="px-6 py-4 whitespace-nowrap">
                <span
                  :class="order.status === 'selesai' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'"
                  class="px-3 py-1 rounded-full text-xs font-medium"
                >
                  {{ order.status }}
                </span>
              </td>
              <td class="px-6 py-4 whitespace-nowrap text-sm font-medium space-x-2">
                <button
                  v-if="order.status === 'pending'"
                  @click="updateOrderStatus(order.id, 'selesai')"
                  class="text-green-600 hover:text-green-900"
                >
                  Mark Complete
                </button>
                <button
                  @click="deleteOrder(order.id)"
                  class="text-red-600 hover:text-red-900"
                >
                  Delete
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- Empty State -->
      <div v-else class="text-center py-12 bg-white rounded-lg">
        <p class="text-gray-600 text-lg">No orders found</p>
      </div>

      <!-- Pagination -->
      <div v-if="totalPages > 1" class="mt-6 flex justify-center gap-2">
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

    <!-- Add Order Modal -->
    <div v-if="showAddOrderModal" class="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
      <div class="bg-white rounded-lg p-6 w-full max-w-md">
        <h2 class="text-2xl font-bold mb-4">Add New Order</h2>
        <form @submit.prevent="handleAddOrder" class="space-y-4">
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Customer Name *</label>
            <input
              v-model="orderForm.customer_name"
              type="text"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              placeholder="Enter customer name"
            />
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Menu *</label>
            <select
              v-model="orderForm.menu_id"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
            >
              <option value="">Select menu</option>
              <option v-for="menu in menuList" :key="menu.id" :value="menu.id">
                {{ menu.nama }} - Rp {{ formatPrice(menu.harga) }}
              </option>
            </select>
          </div>
          <div>
            <label class="block text-sm font-medium text-gray-700 mb-2">Quantity *</label>
            <input
              v-model.number="orderForm.quantity"
              type="number"
              min="1"
              required
              class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
              placeholder="Enter quantity"
            />
            <span v-if="orderErrors.quantity" class="text-red-500 text-sm">{{ orderErrors.quantity }}</span>
          </div>
          <div class="flex gap-4 pt-4">
            <button
              type="submit"
              :disabled="orderLoading"
              class="flex-1 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 disabled:opacity-50"
            >
              {{ orderLoading ? 'Adding...' : 'Add Order' }}
            </button>
            <button
              type="button"
              @click="showAddOrderModal = false"
              class="flex-1 px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700"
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

export default {
  name: 'OrderList',
  data() {
    return {
      orders: [],
      menuList: [],
      loading: false,
      statusFilter: '',
      currentPage: 1,
      perPage: 10,
      total: 0,
      showAddOrderModal: false,
      orderForm: {
        customer_name: '',
        menu_id: '',
        quantity: 1
      },
      orderErrors: {},
      orderLoading: false
    }
  },
  computed: {
    totalPages() {
      return Math.ceil(this.total / this.perPage)
    }
  },
  mounted() {
    this.fetchOrders()
    this.fetchMenuList()
  },
  methods: {
    async fetchOrders() {
      this.loading = true
      try {
        const params = {
          page: this.currentPage,
          per_page: this.perPage
        }
        if (this.statusFilter) {
          params.status = this.statusFilter
        }
        
        const response = await api.get('/orders', { params })
        this.orders = response.data.data
        this.total = response.data.total
      } catch (error) {
        showToast('Failed to fetch orders', 'error')
      } finally {
        this.loading = false
      }
    },
    async fetchMenuList() {
      try {
        const response = await api.get('/menu', { params: { per_page: 100 } })
        this.menuList = response.data.data
      } catch (error) {
        showToast('Failed to fetch menu list', 'error')
      }
    },
    validateOrderForm() {
      this.orderErrors = {}
      let isValid = true

      if (!this.orderForm.customer_name || this.orderForm.customer_name.trim() === '') {
        this.orderErrors.customer_name = 'Customer name is required'
        isValid = false
      }

      if (!this.orderForm.menu_id) {
        this.orderErrors.menu_id = 'Menu is required'
        isValid = false
      }

      if (!this.orderForm.quantity || this.orderForm.quantity <= 0) {
        this.orderErrors.quantity = 'Quantity must be greater than 0'
        isValid = false
      }

      return isValid
    },
    async handleAddOrder() {
      if (!this.validateOrderForm()) {
        showToast('Please fix the form errors', 'error')
        return
      }

      this.orderLoading = true
      try {
        await api.post('/orders', this.orderForm)
        showToast('Order created successfully', 'success')
        this.showAddOrderModal = false
        this.orderForm = { customer_name: '', menu_id: '', quantity: 1 }
        this.fetchOrders()
      } catch (error) {
        showToast(error.response?.data?.message || 'Failed to create order', 'error')
      } finally {
        this.orderLoading = false
      }
    },
    async updateOrderStatus(orderId, status) {
      try {
        await api.put(`/orders/${orderId}`, { status })
        showToast('Order status updated successfully', 'success')
        this.fetchOrders()
      } catch (error) {
        showToast(error.response?.data?.message || 'Failed to update order status', 'error')
      }
    },
    async deleteOrder(orderId) {
      if (!confirm('Are you sure you want to delete this order?')) {
        return
      }
      
      try {
        await api.delete(`/orders/${orderId}`)
        showToast('Order deleted successfully', 'success')
        this.fetchOrders()
      } catch (error) {
        showToast(error.response?.data?.message || 'Failed to delete order', 'error')
      }
    },
    changePage(page) {
      this.currentPage = page
      this.fetchOrders()
    },
    formatPrice(price) {
      return new Intl.NumberFormat('id-ID').format(price)
    },
    handleLogout() {
      localStorage.removeItem('authToken')
      this.$router.push('/login')
    }
  }
}
</script>

