<template>

    <div class="dashboard-layout">

        <AdminSidebar />

        <main class="main-content">

            <h1 class="page-title">
                Booking Records
            </h1>

            <p class="subtitle">
                View all trek bookings
            </p>

            <div
                v-for="booking in bookings"
                :key="booking.booking_id"
                class="booking-card"
            >

                <h2>
                    Booking #{{ booking.booking_id }}
                </h2>

                <div class="info-grid">

                    <div class="info-box">
                        <strong>User:</strong>
                        {{ booking.user_name }}
                    </div>

                    <div class="info-box">
                        <strong>Email:</strong>
                        {{ booking.user_email }}
                    </div>

                    <div class="info-box">
                        <strong>Trek:</strong>
                        {{ booking.trek_name }}
                    </div>

                    <div class="info-box">
                        <strong>Date:</strong>
                        {{ booking.booking_date }}
                    </div>

                    <div class="info-box">
                        <strong>Status:</strong>
                        {{ booking.booking_status }}
                    </div>

                    <div class="info-box">
                        <strong>Payment:</strong>
                        {{ booking.payment_status }}
                    </div>

                    <div class="info-box">
                        <strong>Participants:</strong>
                        {{ booking.participants_count }}
                    </div>

                </div>

            </div>

        </main>

    </div>

</template>

<script setup>

import AdminSidebar from '@/components/AdminSidebar.vue'

import axios from 'axios'

import { ref, onMounted } from 'vue'

const token = localStorage.getItem('auth_token')

const bookings = ref([])

const fetchBookings = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/admin/bookings',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        bookings.value = response.data
    }

    catch(error){

        console.log(error)
    }
}

onMounted(() => {

    fetchBookings()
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
}

.subtitle{
    color:#3F5F4A;
    margin-bottom:30px;
}

.booking-card{
    background:white;
    padding:25px;
    border-radius:18px;
    margin-bottom:25px;
}

.booking-card h2{
    color:#173528;
    margin-bottom:20px;
}

.info-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
    gap:12px;
}

.info-box{
    background:#F5F5F5;
    padding:14px;
    border-radius:12px;
}

</style>