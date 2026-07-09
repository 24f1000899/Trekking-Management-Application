<template>

    <div class="dashboard-layout">

        <AdminSidebar />

        <main class="main-content">

            <!-- =========================== -->
            <!-- PAGE HEADER -->
            <!-- =========================== -->

            <h1 class="page-title">

                User Trek History

            </h1>

            <p class="subtitle">

                Complete trekking history and booking records

            </p>

            <!-- =========================== -->
            <!-- USER PROFILE -->
            <!-- =========================== -->

            <div class="profile-card">

                <div class="profile-header">

                    <div>

                        <h1 class="user-name">

                            {{ user.full_name }}

                        </h1>

                        <p class="user-email">

                            {{ user.email }}

                        </p>

                    </div>

                    <span
                        class="status-badge"
                        :class="user.active ? 'open' : 'closed'"
                    >

                        {{ user.active ? "ACTIVE" : "INACTIVE" }}

                    </span>

                </div>

                <div class="profile-grid">

                    <div class="info-box">

                        <strong>User ID:</strong>

                        {{ user.id }}

                    </div>

                    <div class="info-box">

                        <strong>Phone:</strong>

                        {{ user.phone }}

                    </div>

                    <div class="info-box">

                        <strong>Joined:</strong>

                        {{ user.joined }}

                    </div>

                    <div class="info-box">

                        <strong>Blacklisted:</strong>

                        {{ user.blacklisted ? "YES" : "NO" }}

                    </div>

                    <div class="info-box">

                        <strong>Total Bookings:</strong>

                        {{ statistics.total_bookings }}

                    </div>

                </div>

            </div>

            <!-- =========================== -->
            <!-- STATISTICS -->
            <!-- =========================== -->

            <div class="stats-grid">

                <div class="stat-card">

                    <h3>

                        Total Bookings

                    </h3>

                    <p>

                        {{ statistics.total_bookings }}

                    </p>

                </div>

                <div class="stat-card">

                    <h3>

                        Booked

                    </h3>

                    <p>

                        {{ statistics.booked }}

                    </p>

                </div>

                <div class="stat-card">

                    <h3>

                        Completed

                    </h3>

                    <p>

                        {{ statistics.completed }}

                    </p>

                </div>

                <div class="stat-card">

                    <h3>

                        Cancelled

                    </h3>

                    <p>

                        {{ statistics.cancelled }}

                    </p>

                </div>

            </div>

            <!-- =========================== -->
            <!-- HISTORY -->
            <!-- =========================== -->

            <h2 class="section-title">

                Trekking History

            </h2>

            <div
                v-if="history.length"
                class="history-grid"
            >

                <div

                    v-for="booking in history"

                    :key="booking.booking_id"

                    class="trek-card"

                >

                    <div class="trek-header">

                        <div>

                            <h2>

                                {{ booking.trek.trek_name }}

                            </h2>

                            <p class="location">

                                📍 {{ booking.trek.location }}

                            </p>

                        </div>

                        <span

                            class="status-badge"

                            :class="{

                                open: booking.trek.status==='OPEN',

                                completed: booking.trek.status==='COMPLETED',

                                pending: booking.trek.status==='PENDING',

                                closed: booking.trek.status==='CLOSED'

                            }"

                        >

                            {{ booking.trek.status }}

                        </span>

                    </div>

                    <p class="description">

                        <strong>Description:</strong>

                        {{ booking.trek.description }}

                    </p>

                    <div class="trek-grid">

                        <div class="info-box">

                            <strong>Difficulty:</strong>

                            {{ booking.trek.difficulty }}

                        </div>

                        <div class="info-box">

                            <strong>Duration:</strong>

                            {{ booking.trek.duration_days }} Days

                        </div>

                        <div class="info-box">

                            <strong>Available Slots:</strong>

                            {{ booking.trek.available_slots }}

                        </div>

                        <div class="info-box">

                            <strong>Booked Slots:</strong>

                            {{ booking.trek.booked_slots }}

                        </div>

                        <div class="info-box">

                            <strong>Price:</strong>

                            ₹ {{ booking.trek.price }}

                        </div>

                        <div class="info-box">

                            <strong>Booking Status:</strong>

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

                        <div class="info-box">

                            <strong>Start Date:</strong>

                            {{ booking.trek.start_date }}

                        </div>

                        <div class="info-box">

                            <strong>End Date:</strong>

                            {{ booking.trek.end_date }}

                        </div>

                        <div class="info-box">

                            <strong>Assigned Staff:</strong>

                            {{ booking.trek.assigned_staff }}

                        </div>

                        <div class="info-box">

                            <strong>Booking Date:</strong>

                            {{ booking.booking_date }}

                        </div>

                    </div>

                </div>

            </div>

            <div
                v-else
                class="empty-card"
            >

                <h3>

                    No Trek History

                </h3>

                <p>

                    This user hasn't booked any trek.

                </p>

            </div>

        </main>

    </div>

</template>



<script setup>

import AdminSidebar from '@/components/AdminSidebar.vue'

import axios from 'axios'

import {

    ref,

    onMounted

} from 'vue'

import {

    useRoute

} from 'vue-router'

const route = useRoute()

const token = localStorage.getItem(
    'auth_token'
)

const loading = ref(true)

const user = ref({

    id: '',

    full_name: '',

    email: '',

    phone: '',

    joined: '',

    active: false,

    blacklisted: false

})

const statistics = ref({

    total_bookings: 0,

    booked: 0,

    completed: 0,

    cancelled: 0

})

const history = ref([])


// ======================================
// FETCH USER HISTORY
// ======================================

const fetchHistory = async () => {

    loading.value = true

    try{

        const response = await axios.get(

            `http://127.0.0.1:5000/api/admin/users/${route.params.id}/history`,

            {

                headers:{

                    'Authentication-Token':token

                }

            }

        )

        user.value = response.data.user

        statistics.value = response.data.statistics

        history.value = response.data.history

    }

    catch(error){

        console.error(

            "Failed to fetch user history",

            error

        )

    }

    finally{

        loading.value = false

    }

}


onMounted(() => {

    fetchHistory()

})

</script>



<style scoped>

.dashboard-layout{

    display:flex;

    background:#E7E1D3;

    min-height:100vh;

}

.main-content{

    flex:1;

    margin-left:220px;

    width:calc(100% - 220px);

    padding:40px;

    overflow-x:hidden;

}

/* ===========================
   PAGE HEADER
=========================== */

.page-title{

    color:#173528;

    font-size:54px;

    font-weight:700;

    margin-bottom:10px;

}

.subtitle{

    color:#47604F;

    font-size:18px;

    margin-bottom:35px;

}

/* ===========================
   PROFILE CARD
=========================== */

.profile-card{

    background:white;

    border-radius:24px;

    padding:35px;

    margin-bottom:35px;

    box-shadow:0 6px 20px rgba(0,0,0,.08);

}

.profile-header{

    display:flex;

    justify-content:space-between;

    align-items:flex-start;

    margin-bottom:30px;

}

.user-name{

    color:#173528;

    font-size:52px;

    font-weight:700;

    margin:0;

}

.user-email{

    font-size:22px;

    color:#47604F;

    margin-top:10px;

}

.profile-grid{

    display:grid;

    grid-template-columns:repeat(auto-fit,minmax(250px,1fr));

    gap:18px;

}

/* ===========================
   STATS
=========================== */

.stats-grid{

    display:grid;

    grid-template-columns:repeat(4,1fr);

    gap:22px;

    margin-bottom:40px;

}

.stat-card{

    background:white;

    border-radius:20px;

    padding:30px;

    text-align:center;

    box-shadow:0 4px 15px rgba(0,0,0,.08);

}

.stat-card h3{

    color:#36553D;

    margin-bottom:15px;

}

.stat-card p{

    font-size:38px;

    font-weight:700;

    color:#173528;

}

/* ===========================
   HISTORY TITLE
=========================== */

.section-title{

    font-size:42px;

    color:#173528;

    margin-bottom:30px;

}

/* ===========================
   HISTORY GRID
=========================== */

.history-grid{

    display: flex;

    flex-direction: column;

    gap: 30px;

}

/* ===========================
   TREK CARD
=========================== */

.trek-card{

    width: 100%;

    background: white;

    padding: 32px;

    border-radius: 22px;

    box-shadow: 0 4px 12px rgba(0,0,0,.08);

    margin: 0;
}

.trek-header{

    display:flex;

    justify-content:space-between;

    align-items:flex-start;

    margin-bottom:20px;

}

.trek-header h2{

    color:#173528;

    font-size:52px;

    margin:0;

}

.location{

    color:#47604F;

    font-size:22px;

    margin-top:10px;

}

.description{

    font-size:18px;

    color:#36553D;

    margin-bottom:22px;

}

/* ===========================
   INFO GRID
=========================== */

.trek-grid{

    display:grid;

    grid-template-columns:repeat(4,1fr);

    gap:18px;

    margin-top:25px;
}

.info-box{

    background:#F3F3F3;

    border-radius:16px;

    padding:18px;

    font-size:20px;

    color:#274534;

    line-height:1.7;

}

.info-box strong{

    color:#36553D;

}

/* ===========================
   STATUS BADGES
=========================== */

.status-badge{

    padding:10px 22px;

    border-radius:30px;

    color:white;

    font-weight:700;

    font-size:15px;

    text-transform:uppercase;

}

.open{

    background:#2CB457;

}

.completed{

    background:#2563EB;

}

.pending{

    background:#E7A600;

}

.closed{

    background:#C0392B;

}

/* ===========================
   EMPTY STATE
=========================== */

.empty-card{

    background:white;

    border-radius:24px;

    padding:60px;

    text-align:center;

    box-shadow:0 6px 18px rgba(0,0,0,.08);

}

.empty-card h3{

    color:#173528;

    margin-bottom:12px;

}

.empty-card p{

    color:#47604F;

}

/* ===========================
   RESPONSIVE
=========================== */

@media(max-width:1200px){

    .history-grid{

        grid-template-columns:1fr;

    }

    .stats-grid{

        grid-template-columns:repeat(2,1fr);

    }

}

@media(max-width:768px){

    .main-content{

        margin-left:0;

        width:100%;

        padding:20px;

    }

    .page-title{

        font-size:38px;

    }

    .user-name{

        font-size:38px;

    }

    .trek-header{

        flex-direction:column;

        gap:15px;

    }

    .trek-header h2{

        font-size:38px;

    }

    .trek-grid{

        grid-template-columns:1fr;

    }

    .stats-grid{

        grid-template-columns:1fr;

    }

    .profile-grid{

        grid-template-columns:1fr;

    }

}

</style>