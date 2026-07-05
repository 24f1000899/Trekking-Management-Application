import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'

import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'






import AdminDashboard from '../views/admin/AdminDashboard.vue'

import CreateTrekView from '../views/admin/CreateTrekView.vue'

import CreateStaffView from '../views/admin/CreateStaffView.vue'

import ManageUsers from '../views/admin/ManageUsers.vue'

import ManageBookings from '../views/admin/ManageBookings.vue'



import StaffDashboard from '../views/staff/StaffDashboard.vue'
import StaffManageTrek from '../views/staff/StaffManageTrek.vue'
import TrekParticipants from '../views/staff/TrekParticipants.vue'




// User Views


import UserDashboard from '../views/user/UserDashboard.vue'
import AvailableTreks from '../views/user/AvailableTreks.vue'
import MyBookings from '../views/user/MyBookings.vue'
import UserProfile from '../views/user/UserProfile.vue'


// ----------------------------------------------------------------------------


import TrekHistory from '../views/admin/TrekHistory.vue'

import UserHistory from '../views/admin/UserHistory.vue'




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

    meta: {
        requiresAuth: true,
        role: 'admin'
    }
},

{
    path: '/admin/create-trek',

    component: CreateTrekView,

    meta: {
        requiresAuth: true,
        role: 'admin'
    }
},


{
    path: '/admin/manage-staff',

    component: CreateStaffView,

    meta: {
        requiresAuth: true,
        role: 'admin'
    }
},

{
    path:'/admin/manage-users',
    component:ManageUsers,
    meta:{
        requiresAuth:true,
        role:'admin'
    }
},

{
    path:'/admin/bookings',
    component:ManageBookings,
    meta:{
        requiresAuth:true,
        role:'admin'
    }
},

{
    path:'/admin/trek-history',

    component:TrekHistory,

    meta:{

        requiresAuth:true,

        role:'admin'
    }
},


{

    path:'/admin/user-history/:id',

    component:UserHistory,

    meta:{

        requiresAuth:true,

        role:'admin'

    }

},


    

    // User
    
    {
  path:'/user-dashboard',
  component:UserDashboard,
  meta:{
      requiresAuth:true,
      role:'user'
  }
},

{
  path:'/user/treks',
  component:AvailableTreks,
  meta:{
      requiresAuth:true,
      role:'user'
  }
},

{
  path:'/user/bookings',
  component:MyBookings,
  meta:{
      requiresAuth:true,
      role:'user'
  }
},

{
  path:'/user/profile',
  component:UserProfile,
  meta:{
      requiresAuth:true,
      role:'user'
  }
},



    // =========================
    // STAFF ROUTES
    // =========================

    {
      path: '/staff-dashboard',
      component: StaffDashboard,
      meta: {
        requiresAuth: true,
        role: 'staff'
      }
    },

    {
      path: '/staff/treks/:id',
      component: StaffManageTrek,
      meta: {
        requiresAuth: true,
        role: 'staff'
      }
    },

    {
      path: '/staff/participants/:id',
      component: TrekParticipants,
      meta: {
        requiresAuth: true,
        role: 'staff'
      }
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
