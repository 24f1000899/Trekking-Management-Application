<template>

<div class="dashboard-layout">

    <StaffSidebar />

    <main class="main-content">

        <h1 class="page-title">
            Trek Participants
        </h1>

        <p class="subtitle">
            {{ trekName }}
        </p>

        <div class="stats-card">

            <h3>
                Total Registered Participants
            </h3>

            <p>
                {{ totalParticipants }}
            </p>

        </div>

        <div
            v-if="participants.length"
            class="participants-container"
        >

            <div
                v-for="participant in participants"
                :key="participant.booking_id"
                class="participant-card"
            >

                <h2>
                    {{ participant.full_name }}
                </h2>

                <div class="info-grid">

                    <div class="info-box">

                        <strong>Email:</strong>

                        {{ participant.email }}

                    </div>

                    <div class="info-box">

                        <strong>Phone:</strong>

                        {{ participant.phone }}

                    </div>

                    <div class="info-box">

                        <strong>Booking ID:</strong>

                        {{ participant.booking_id }}

                    </div>

                    <div class="info-box">

                        <strong>Booking Date:</strong>

                        {{ participant.booking_date }}

                    </div>

                    <div class="info-box">

                        <strong>Status:</strong>

                        {{ participant.booking_status }}

                    </div>

                    <div class="info-box">

                        <strong>Payment:</strong>

                        {{ participant.payment_status }}

                    </div>

                    <div class="info-box">

                        <strong>Participants Count:</strong>

                        {{ participant.participants_count }}

                    </div>

                </div>

            </div>

        </div>

        <div
            v-else
            class="empty-card"
        >

            No participants registered yet.

        </div>

    </main>

</div>

</template>

<script setup>

import { ref, onMounted } from 'vue'

import axios from 'axios'

import { useRoute } from 'vue-router'

import StaffSidebar from '@/components/StaffSidebar.vue'

const route = useRoute()

const trekId = route.params.id

const token = localStorage.getItem(
    'auth_token'
)

const trekName = ref('')

const totalParticipants = ref(0)

const participants = ref([])

const fetchParticipants = async () => {

    try{

        const response = await axios.get(

            `http://127.0.0.1:5000/api/treks/${trekId}/participants`,

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        trekName.value =
        response.data.trek_name

        totalParticipants.value =
        response.data.total_participants

        participants.value =
        response.data.participants

    }

    catch(error){

        console.log(error)
    }
}

onMounted(() => {

    fetchParticipants()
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

    color:#45604D;

    margin-bottom:30px;
}

.stats-card{

    background:white;

    padding:25px;

    border-radius:18px;

    margin-bottom:30px;

    box-shadow:
    0 4px 10px rgba(0,0,0,.08);
}

.stats-card h3{

    color:#355845;
}

.stats-card p{

    font-size:2rem;

    font-weight:700;

    color:#173528;
}

.participants-container{

    display:flex;

    flex-direction:column;

    gap:25px;
}

.participant-card{

    background:white;

    padding:28px;

    border-radius:20px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.participant-card h2{

    color:#173528;

    margin-bottom:20px;
}

.info-grid{

    display:grid;

    grid-template-columns:
    repeat(auto-fit,minmax(220px,1fr));

    gap:15px;
}

.info-box{

    background:#F5F5F5;

    padding:15px;

    border-radius:12px;
}

.empty-card{

    background:white;

    padding:30px;

    border-radius:18px;

    text-align:center;
}

</style>