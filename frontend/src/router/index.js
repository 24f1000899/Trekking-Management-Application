import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'

import AdminDashboard from '../views/AdminDashboard.vue'
import StaffDashboard from '../views/StaffDashboard.vue'
import UserDashboard from '../views/UserDashboard.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [

{
    path: '/',
    redirect: '/login'
},


    {
      path: '/login',
      name: 'login',
      component: () => import('../views/LoginView.vue'),
    },

    {
      path: '/register',
      component: RegisterView,
    },

    // Admin
    {
      path: '/admin-dashboard',
      component: AdminDashboard,
      meta: { requiresAuth: true, role: 'admin' },
    },

    // Staff
    {
      path: '/staff-dashboard',
      component: StaffDashboard,
      meta: { requiresAuth: true, role: 'staff' },
    },

    // User
    {
      path: '/user-dashboard',
      component: UserDashboard,
      meta: { requiresAuth: true, role: 'user' },
    },
  ],
})

// =============================== // ROUTE GUARD // =============================== 
router.beforeEach((to, from, next) => { 
  const token = localStorage.getItem( 'auth_token' ) 
  const userRole = localStorage.getItem( 'user_role' ) 
  
// Protected Route 
if(to.meta.requiresAuth){ 
  // Not logged in 
  if(!token){ return next('/login') } 
  // Wrong role 
  if(to.meta.role !== userRole){ return next('/login') } } 
  next() }) 

export default router
