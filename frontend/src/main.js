import { createApp } from 'vue'
import { createRouter, createWebHistory } from 'vue-router'
import App from './App.vue'
import './style.css'

import Login from './components/Login.vue'
import MenuList from './components/MenuList.vue'
import MenuForm from './components/MenuForm.vue'
import OrderList from './components/OrderList.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', component: Login },
  { path: '/menu', component: MenuList },
  { path: '/menu/add', component: MenuForm },
  { path: '/menu/edit/:id', component: MenuForm, props: true },
  { path: '/orders', component: OrderList }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// Navigation guard
router.beforeEach((to, from, next) => {
  const isAuthenticated = localStorage.getItem('authToken')
  
  if (to.path === '/login') {
    if (isAuthenticated) {
      next('/menu')
    } else {
      next()
    }
  } else {
    if (isAuthenticated) {
      next()
    } else {
      next('/login')
    }
  }
})

const app = createApp(App)
app.use(router)
app.mount('#app')

