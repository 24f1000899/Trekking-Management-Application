
<template>

    <div class="dashboard-layout">

        <!-- Sidebar -->
        <AdminSidebar />

        <!-- Main Content -->
        <main class="main-content">

            <h1 class="page-title">
                Admin Dashboard
            </h1>

            <p class="subtitle">
                Overview of trekking platform statistics
            </p>

            <!-- Stats -->
            <div class="stats-grid">

                <div class="stat-card">

                    <h3>
                        Total Treks
                    </h3>

                    <p>
                        {{ stats.total_treks }}
                    </p>

                </div>

                <div class="stat-card">

                    <h3>
                        Total Users
                    </h3>

                    <p>
                        {{ stats.total_users }}
                    </p>

                </div>

                <div class="stat-card">

                    <h3>
                        Total Staff
                    </h3>

                    <p>
                        {{ stats.total_staff }}
                    </p>

                </div>

                <div class="stat-card">

                    <h3>
                        Total Bookings
                    </h3>

                    <p>
                        {{ stats.total_bookings }}
                    </p>

                </div>

            </div>

        </main>

    </div>

</template>

<script setup>

import AdminSidebar from '@/components/AdminSidebar.vue'

import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()

const stats = ref({

    total_treks: 0,

    total_users: 0,

    total_staff: 0,

    total_bookings: 0
})

const token = localStorage.getItem(
    'auth_token'
)


// =========================
// FETCH STATS
// =========================

const fetchStats = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/admin/stats',

            {
                headers: {

                    'Authentication-Token': token
                }
            }
        )

        stats.value = response.data
    }

    catch(error){

        console.log(error)
    }
}


// =========================
// NAVIGATION
// =========================

const goToDashboard = () => {

    router.push('/admin-dashboard')
}

const goToCreateTrek = () => {

    router.push('/admin/create-trek')
}


const goToManageStaff = () => {

    router.push('/admin/manage-staff')
}



// =========================
// LOGOUT
// =========================

const logout = () => {

    localStorage.clear()

    router.push('/login')
}

onMounted(() => {

    fetchStats()
})

</script>

<style scoped>

.dashboard-layout{

    display: flex;

    background-color: #E7E1D3;

    min-height: 100vh;
}

/* Sidebar */

.sidebar{

    position: fixed;

    top: 0;

    left: 0;

    width: 220px;

    height: 100vh;

    background: #0F2D23;

    padding: 24px 20px;

    display: flex;

    flex-direction: column;

    justify-content: space-between;

    z-index: 1000;
}

.logo{

    margin-bottom: 40px;

    font-weight: 700;
}

.menu{

    list-style: none;

    padding: 0;

    flex: 1;
}

.menu li{

    margin-bottom: 20px;

    cursor: pointer;

    font-weight: 500;

    transition: 0.2s;
}

.menu li:hover{

    color: #D6C6BA;
}

.logout-btn{

    background-color: #D6C6BA;

    border: none;

    color: #1F3A2E;

    font-weight: 600;
}

/* Main */

.main-content{

    flex: 1;

    margin-left: 220px;

    width: calc(100% - 220px);

    padding: 40px;

    min-height: 100vh;

    overflow-x: hidden;
}

.page-title{

    color: #1F3A2E;

    font-weight: 700;

    margin-bottom: 10px;
}

.subtitle{

    color: #3F5F4A;

    margin-bottom: 35px;
}

/* Stats */

.stats-grid{

    display: grid;

    grid-template-columns: repeat(
        auto-fit,
        minmax(220px, 1fr)
    );

    gap: 25px;
}

.stat-card{

    background-color: white;

    padding: 30px;

    border-radius: 18px;

    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

.stat-card h3{

    color: #3F5F4A;

    margin-bottom: 15px;
}

.stat-card p{

    font-size: 2rem;

    font-weight: 700;

    color: #1F3A2E;
}

</style>
