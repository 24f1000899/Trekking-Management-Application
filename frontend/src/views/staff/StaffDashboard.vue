<template>

```
<div class="dashboard-layout">

    <StaffSidebar />

    <main class="main-content">

        <h1 class="page-title">
            Staff Dashboard
        </h1>

        <p class="subtitle">
            Manage your assigned treks and participants
        </p>

        <!-- Statistics -->

        <div class="stats-grid">

            <div class="stat-card">

                <h3>
                    Assigned Treks
                </h3>

                <p>
                    {{ stats.assigned_treks }}
                </p>

            </div>

            <div class="stat-card">

                <h3>
                    Total Participants
                </h3>

                <p>
                    {{ stats.participants }}
                </p>

            </div>

        </div>

        <!-- Assigned Treks -->

        <h2 class="section-title">
            My Assigned Treks
        </h2>

        <div
            v-if="treks.length"
            class="treks-container"
        >

            <div
                v-for="trek in treks"
                :key="trek.id"
                class="trek-card"
            >

                <h2 class="trek-title">
                    {{ trek.trek_name }}
                </h2>

                <p class="trek-location">
                    📍 {{ trek.location }}
                </p>

                <p class="trek-description">

                    <strong>Description:</strong>

                    {{ trek.description }}

                </p>

                <div class="info-grid">

                    <div class="info-box">

                        <strong>Difficulty:</strong>

                        {{ trek.difficulty }}

                    </div>

                    <div class="info-box">

                        <strong>Duration:</strong>

                        {{ trek.duration_days }} days

                    </div>

                    <div class="info-box">

                        <strong>Available Slots:</strong>

                        {{ trek.available_slots }}

                    </div>

                    <div class="info-box">

                        <strong>Booked Slots:</strong>

                        {{ trek.booked_slots }}

                    </div>

                    <div class="info-box">

                        <strong>Price:</strong>

                        ₹ {{ trek.price }}

                    </div>

                    <div class="info-box">

                        <strong>Status:</strong>

                        {{ trek.status }}

                    </div>

                    <div class="info-box">

                        <strong>Start Date:</strong>

                        {{ trek.start_date }}

                    </div>

                    <div class="info-box">

                        <strong>End Date:</strong>

                        {{ trek.end_date }}

                    </div>

                    <div class="info-box">

                        <strong>Assigned Staff:</strong>

                        {{
                            trek.assigned_staff
                            ? trek.assigned_staff.full_name
                            : 'Not Assigned'
                        }}

                    </div>

                    <div class="info-box">

                        <strong>Created At:</strong>

                        {{ trek.created_at }}

                    </div>

                </div>

                <div class="button-row">

                    <button
                        class="manage-btn"
                        @click="manageTrek(trek.id)"
                    >
                        Manage Trek
                    </button>

                    <button
                        class="participants-btn"
                        @click="viewParticipants(trek.id)"
                    >
                        Participants
                    </button>

                </div>

            </div>

        </div>

        <div
            v-else
            class="empty-card"
        >

            No treks assigned yet.

        </div>

    </main>

</div>
```

</template>

<script setup>

import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'
import StaffSidebar from '@/components/StaffSidebar.vue'

const router = useRouter()

const token = localStorage.getItem(
    'auth_token'
)

const stats = ref({

    assigned_treks: 0,

    participants: 0
})

const treks = ref([])


// ======================
// FETCH DASHBOARD STATS
// ======================

const fetchStats = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/staff/dashboard',

            {
                headers:{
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


// ======================
// FETCH ASSIGNED TREKS
// ======================

const fetchTreks = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/staff/treks',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        treks.value = response.data

        console.log(
            'Assigned Treks:',
            response.data
        )
    }

    catch(error){

        console.log(error)
    }
}


// ======================
// NAVIGATION
// ======================

const manageTrek = (trekId) => {

    router.push(

        `/staff/treks/${trekId}`
    )
}

const viewParticipants = (trekId) => {

    router.push(

        `/staff/participants/${trekId}`
    )
}


// ======================

onMounted(() => {

    fetchStats()

    fetchTreks()
})

</script>

<style scoped>

.dashboard-layout{

    display:flex;

    min-height:100vh;

    background:#E7E1D3;
}

.main-content{

    flex:1;

    margin-left:220px;

    padding:40px;
}

.page-title{

    color:#173528;

    font-size:48px;

    font-weight:700;

    margin-bottom:10px;
}

.subtitle{

    color:#3F5F4A;

    margin-bottom:30px;
}

.stats-grid{

    display:grid;

    grid-template-columns:
    repeat(auto-fit,minmax(250px,1fr));

    gap:25px;

    margin-bottom:40px;
}

.stat-card{

    background:white;

    padding:28px;

    border-radius:18px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.stat-card h3{

    color:#355845;

    margin-bottom:15px;
}

.stat-card p{

    font-size:2rem;

    font-weight:700;

    color:#173D2B;
}

.section-title{

    color:#173528;

    font-size:2.3rem;

    font-weight:700;

    margin-bottom:20px;
}

.treks-container{

    display:flex;

    flex-direction:column;

    gap:30px;
}

.trek-card{

    background:white;

    padding:30px;

    border-radius:20px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.trek-title{

    color:#173528;

    font-size:3rem;

    font-weight:700;

    margin-bottom:8px;
}

.trek-location{

    color:#355845;

    font-size:1.5rem;

    margin-bottom:15px;
}

.trek-description{

    color:#355845;

    margin-bottom:20px;

    line-height:1.6;
}

.info-grid{

    display:grid;

    grid-template-columns:
    repeat(auto-fit,minmax(280px,1fr));

    gap:15px;

    margin-bottom:25px;
}

.info-box{

    background:#F5F5F5;

    padding:16px;

    border-radius:12px;

    color:#355845;
}

.info-box strong{

    color:#173528;
}

.button-row{

    display:flex;

    gap:15px;
}

.manage-btn{

    flex:1;

    border:none;

    padding:16px;

    border-radius:12px;

    background:#496F52;

    color:white;

    font-size:1.1rem;

    font-weight:600;

    cursor:pointer;
}

.participants-btn{

    flex:1;

    border:none;

    padding:16px;

    border-radius:12px;

    background:#0E3B2A;

    color:white;

    font-size:1.1rem;

    font-weight:600;

    cursor:pointer;
}

.empty-card{

    background:white;

    padding:30px;

    border-radius:18px;

    text-align:center;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

</style>
