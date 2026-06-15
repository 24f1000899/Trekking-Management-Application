<template>
    <div class="dashboard-layout">

        <StaffSidebar />

        <main class="main-content">

            <h1 class="page-title">
                Manage Trek
            </h1>

            <p class="subtitle">
                Update trek details and monitor participants
            </p>

            <div
                v-if="trek"
                class="trek-card"
            >
                <h2 class="trek-name">
                    {{ trek.trek_name }}
                </h2>

                <p class="location">
                    📍 {{ trek.location }}
                </p>

                <p class="description">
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
                        <strong>Booked Slots:</strong>
                        {{ trek.booked_slots }}
                    </div>

                </div>

                <div class="form-grid">

                    <div class="form-group">

                        <label>
                            Available Slots
                        </label>

                        <input
                            type="number"
                            min="0"
                            v-model="trek.available_slots"
                        />

                    </div>

                    <div class="form-group">

                        <label>
                            Trek Status
                        </label>

                        <select v-model="trek.status">

                            <option value="OPEN">
                                OPEN
                            </option>

                            <option value="CLOSED">
                                CLOSED
                            </option>

                            <option value="ONGOING">
                                ONGOING
                            </option>

                            <option value="COMPLETED">
                                COMPLETED
                            </option>

                        </select>

                    </div>

                </div>

                <div class="button-row">

                    <button
                        class="save-btn"
                        @click="updateTrek"
                    >
                        Save Changes
                    </button>

                    <button
                        class="participants-btn"
                        @click="viewParticipants"
                    >
                        View Participants
                    </button>

                </div>

            </div>

        </main>

    </div>
</template>

<script setup>

import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'

import StaffSidebar from '@/components/StaffSidebar.vue'

const route = useRoute()
const router = useRouter()

const token = localStorage.getItem(
    'auth_token'
)

const trek = ref(null)

const fetchTrek = async () => {

    try {

        const response = await axios.get(
            'http://127.0.0.1:5000/api/staff/treks',
            {
                headers: {
                    'Authentication-Token': token
                }
            }
        )

        trek.value = response.data.find(
            item => item.id == route.params.id
        )

    }

    catch (error) {

        console.log(error)

        alert(
            'Failed to load trek details'
        )
    }
}

const updateTrek = async () => {

    try {

        await axios.put(

            `http://127.0.0.1:5000/api/staff/treks/${trek.value.id}`,

            {
                available_slots:
                    trek.value.available_slots,

                status:
                    trek.value.status
            },

            {
                headers: {
                    'Authentication-Token': token
                }
            }
        )

        alert(
            'Trek updated successfully'
        )

    }

    catch (error) {

        console.log(error)

        alert(
            'Failed to update trek'
        )
    }
}

const viewParticipants = () => {

    router.push(
        `/staff/participants/${trek.value.id}`
    )
}

onMounted(() => {

    fetchTrek()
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

    color:#12372A;

    font-size:3rem;

    font-weight:700;

    margin-bottom:10px;
}

.subtitle{

    color:#3F5F4A;

    margin-bottom:30px;

    font-size:1.1rem;
}

.trek-card{

    background:white;

    padding:30px;

    border-radius:20px;

    box-shadow:0 4px 12px rgba(0,0,0,0.08);
}

.trek-name{

    color:#12372A;

    font-size:2rem;

    margin-bottom:10px;
}

.location{

    color:#3F5F4A;

    margin-bottom:15px;
}

.description{

    margin-bottom:25px;

    color:#444;
}

.info-grid{

    display:grid;

    grid-template-columns:repeat(
        auto-fit,
        minmax(220px,1fr)
    );

    gap:15px;

    margin-bottom:30px;
}

.info-box{

    background:#f7f7f7;

    padding:15px;

    border-radius:12px;
}

.form-grid{

    display:grid;

    grid-template-columns:1fr 1fr;

    gap:20px;

    margin-bottom:25px;
}

.form-group{

    display:flex;

    flex-direction:column;
}

.form-group label{

    margin-bottom:8px;

    font-weight:600;

    color:#12372A;
}

.form-group input,
.form-group select{

    padding:14px;

    border:1px solid #cbd5cb;

    border-radius:12px;

    font-size:1rem;
}

.button-row{

    display:flex;

    gap:15px;
}

.save-btn{

    flex:1;

    padding:14px;

    border:none;

    border-radius:12px;

    background:#496D53;

    color:white;

    font-weight:600;

    cursor:pointer;
}

.participants-btn{

    flex:1;

    padding:14px;

    border:none;

    border-radius:12px;

    background:#12372A;

    color:white;

    font-weight:600;

    cursor:pointer;
}

.save-btn:hover{

    opacity:0.9;
}

.participants-btn:hover{

    opacity:0.9;
}

@media(max-width:768px){

    .main-content{

        margin-left:0;

        padding:20px;
    }

    .form-grid{

        grid-template-columns:1fr;
    }

    .button-row{

        flex-direction:column;
    }
}

</style>