<template>

```
<div class="dashboard-layout">

    <UserSidebar />

    <main class="main-content">

        <h1 class="page-title">
            Available Treks
        </h1>

        <p class="subtitle">
            Discover and book your next adventure
        </p>

        <!-- Filters -->

        <div class="filter-card">

            <input
                v-model="filters.location"
                type="text"
                placeholder="Search Location"
                class="filter-input"
            >

            <select
                v-model="filters.difficulty"
                class="filter-input"
            >

                <option value="">
                    All Difficulties
                </option>

                <option value="Easy">
                    Easy
                </option>

                <option value="Moderate">
                    Moderate
                </option>

                <option value="Hard">
                    Hard
                </option>

            </select>

            <input
                v-model="filters.duration"
                type="number"
                placeholder="Max Duration (Days)"
                class="filter-input"
            >

            <button
                class="search-btn"
                @click="fetchTreks"
            >
                Search
            </button>

        </div>

        <!-- Trek Cards -->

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

                    <div class="info-box">

                        <strong>End Date:</strong>

                        {{ trek.end_date }}

                    </div>

                </div>

                <button
                    class="book-btn"
                    @click="bookTrek(trek.id)"
                >
                    Book Trek
                </button>

            </div>

        </div>

        <div
            v-else
            class="empty-card"
        >

            No matching treks found.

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

const treks = ref([])

const filters = ref({

    location: '',

    difficulty: '',

    duration: ''
})


// ======================
// FETCH TREKS
// ======================

const fetchTreks = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/user/treks',

            {
                params: {

                    location:
                    filters.value.location,

                    difficulty:
                    filters.value.difficulty,

                    duration:
                    filters.value.duration
                },

                headers: {

                    'Authentication-Token':
                    token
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

                    'Authentication-Token':
                    token
                }
            }
        )

        alert(
            'Trek booked successfully!'
        )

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

    margin-bottom:25px;
}

.filter-card{

    background:white;

    padding:20px;

    border-radius:18px;

    display:grid;

    grid-template-columns:
    repeat(auto-fit,minmax(220px,1fr));

    gap:15px;

    margin-bottom:30px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.filter-input{

    padding:12px;

    border:1px solid #ddd;

    border-radius:10px;
}

.search-btn{

    border:none;

    background:#173528;

    color:white;

    border-radius:10px;

    font-weight:600;

    cursor:pointer;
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

    background:#2B5742;
}

.empty-card{

    background:white;

    padding:30px;

    border-radius:18px;

    text-align:center;
}

</style>
