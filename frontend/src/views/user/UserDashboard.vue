<template>

```
<div class="dashboard-layout">

    <UserSidebar />

    <main class="main-content">

        <h1 class="page-title">
            User Dashboard
        </h1>

        <p class="subtitle">
            Explore and book amazing trekking adventures
        </p>

        <!-- Statistics -->

        <div class="stats-grid">

            <div class="stat-card">

                <h3>
                    Available Treks
                </h3>

                <p>
                    {{ stats.available_treks }}
                </p>

            </div>

            <div class="stat-card">

                <h3>
                    My Bookings
                </h3>

                <p>
                    {{ stats.my_bookings }}
                </p>

            </div>

            <div class="stat-card">

                <h3>
                    Completed Treks
                </h3>

                <p>
                    {{ stats.completed_treks }}
                </p>

            </div>

        </div>

        <!-- Available Treks -->

        <h2 class="section-title">
            Available Treks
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

                        {{ trek.duration_days }} Days

                    </div>

                    <div class="info-box">

                        <strong>Price:</strong>

                        ₹ {{ trek.price }}

                    </div>

                    <div class="info-box">

                        <strong>Available Slots:</strong>

                        {{
                            trek.available_slots -
                            trek.booked_slots
                        }}

                    </div>

                    <div class="info-box">

                        <strong>Status:</strong>

                        {{ trek.status }}

                    </div>

                    <div class="info-box">

                        <strong>Start Date:</strong>

                        {{ trek.start_date }}

                    </div>

                </div>

                <div class="button-row">

                    <button
                        class="book-btn"
                        @click="bookTrek(trek.id)"
                    >
                        Book Trek
                    </button>

                </div>

            </div>

        </div>

        <div
            v-else
            class="empty-card"
        >

            No treks available currently.

        </div>

    </main>

</div>
```

</template>

<script setup>

import { ref, onMounted } from 'vue'
import axios from 'axios'

import UserSidebar from '@/components/UserSidebar.vue'

const token = localStorage.getItem(
    'auth_token'
)

const stats = ref({

    available_treks: 0,

    my_bookings: 0,

    completed_treks: 0
})

const treks = ref([])


// ======================
// FETCH DASHBOARD STATS
// ======================

const fetchStats = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/user/dashboard',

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
// FETCH AVAILABLE TREKS
// ======================

const fetchTreks = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/user/treks',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        treks.value = response.data
    }

    catch(error){

        console.log(error)
    }
}


// ======================
// BOOK TREK
// ======================

const bookTrek = async (trekId) => {

    try{

        await axios.post(

            'http://127.0.0.1:5000/api/bookings',

            {
                trek_id: trekId
            },

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        alert(
            'Trek booked successfully!'
        )

        fetchStats()

        fetchTreks()
    }

    catch(error){

        alert(

            error.response?.data?.message ||

            'Booking failed'
        )
    }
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

    font-size:2rem;

    font-weight:700;

    margin-bottom:20px;
}

.treks-container{

    display:flex;

    flex-direction:column;

    gap:25px;
}

.trek-card{

    background:white;

    padding:28px;

    border-radius:20px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.trek-title{

    color:#173528;

    font-size:28px;

    font-weight:700;
}

.trek-location{

    color:#355845;

    margin-top:8px;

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
    repeat(auto-fit,minmax(220px,1fr));

    gap:12px;

    margin-bottom:20px;
}

.info-box{

    background:#F5F5F5;

    padding:15px;

    border-radius:12px;
}

.button-row{

    display:flex;
}

.book-btn{

    width:100%;

    border:none;

    padding:14px;

    border-radius:12px;

    background:#173528;

    color:white;

    font-weight:600;

    cursor:pointer;
}

.book-btn:hover{

    background:#274B39;
}

.empty-card{

    background:white;

    padding:30px;

    border-radius:18px;

    text-align:center;
}

</style>
