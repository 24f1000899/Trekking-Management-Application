<template>

    <div class="dashboard-layout">

        <AdminSidebar />

        <main class="main-content">

            <h1 class="page-title">
                Trek History
            </h1>

            <p class="subtitle">
                View all current and historical trekking records
            </p>

            <!-- ========================= -->
            <!-- Statistics -->
            <!-- ========================= -->

            <div class="stats-grid">

                <div class="stat-card">

                    <h3>Total Treks</h3>

                    <p>{{ treks.length }}</p>

                </div>

                <div class="stat-card">

                    <h3>Pending</h3>

                    <p>{{ pendingCount }}</p>

                </div>

                <div class="stat-card">

                    <h3>Open</h3>

                    <p>{{ openCount }}</p>

                </div>

                <div class="stat-card">

                    <h3>Closed</h3>

                    <p>{{ closedCount }}</p>

                </div>

                <div class="stat-card">

                    <h3>Completed</h3>

                    <p>{{ completedCount }}</p>

                </div>

            </div>

            <!-- ========================= -->
            <!-- Search + Filter -->
            <!-- ========================= -->

            <div class="toolbar">

                <input

                    v-model="search"

                    class="search-box"

                    placeholder="Search Trek by Name, ID or Location"

                />

                <select

                    v-model="selectedStatus"

                    class="status-filter"
                >

                    <option value="ALL">
                        All Status
                    </option>

                    <option value="PENDING">
                        Pending
                    </option>

                    <option value="APPROVED">
                        Approved
                    </option>

                    <option value="OPEN">
                        Open
                    </option>

                    <option value="CLOSED">
                        Closed
                    </option>

                    <option value="COMPLETED">
                        Completed
                    </option>

                </select>

            </div>

            <!-- ========================= -->
            <!-- Trek Cards -->
            <!-- ========================= -->

            <div
                v-if="filteredTreks.length"
                class="trek-container"
            >

                <div

                    v-for="trek in filteredTreks"

                    :key="trek.id"

                    class="trek-card"

                >

                    <h2 class="trek-title">

    {{ trek.trek_name }}

</h2>

<p class="location">

    📍 {{ trek.location }}

</p>

<p class="description">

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

        {{ trek.assigned_staff }}

    </div>

    <div class="info-box">

        <strong>Created At:</strong>

        {{ trek.created_at }}

    </div>

</div>
                   
                        

                </div>

            </div>

            <div
                v-else
                class="empty-card"
            >

                No Trek Records Found.

            </div>

        </main>

    </div>

</template>

<script setup>

import AdminSidebar from '@/components/AdminSidebar.vue'

import axios from 'axios'

import {

    ref,

    computed,

    onMounted

} from 'vue'

const token = localStorage.getItem(

    'auth_token'

)

const treks = ref([])

const search = ref('')

const selectedStatus = ref('ALL')

const fetchTreks = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/admin/trek-history',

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

const filteredTreks = computed(() => {

    return treks.value.filter(trek => {

        const keyword = search.value.toLowerCase()

        const matchesSearch =

            trek.trek_name.toLowerCase().includes(keyword)

            ||

            trek.location.toLowerCase().includes(keyword)

            ||

            trek.id.toString().includes(keyword)

        const matchesStatus =

            selectedStatus.value === 'ALL'

            ||

            trek.status === selectedStatus.value

        return (

            matchesSearch

            &&

            matchesStatus

        )

    })

})

const pendingCount = computed(() =>

    treks.value.filter(

        t => t.status === 'PENDING'

    ).length

)

const openCount = computed(() =>

    treks.value.filter(

        t => t.status === 'OPEN'

    ).length

)

const closedCount = computed(() =>

    treks.value.filter(

        t => t.status === 'CLOSED'

    ).length

)

const completedCount = computed(() =>

    treks.value.filter(

        t => t.status === 'COMPLETED'

    ).length

)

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


/* =========================
   Main Content
========================= */

.main-content{

    flex:1;

    margin-left:220px;

    padding:40px;

    min-height:100vh;

    overflow-x:hidden;
}

.page-title{

    color:#173528;

    font-size:48px;

    font-weight:700;

    margin-bottom:10px;
}

.subtitle{

    color:#3F5F4A;

    font-size:18px;

    margin-bottom:35px;
}


/* =========================
   Statistics Cards
========================= */

.stats-grid{

    display:grid;

    grid-template-columns:repeat(auto-fit,minmax(220px,1fr));

    gap:25px;

    margin-bottom:35px;
}

.stat-card{

    background:white;

    padding:28px;

    border-radius:18px;

    box-shadow:0 4px 12px rgba(0,0,0,.08);

    transition:.25s;
}

.stat-card:hover{

    transform:translateY(-4px);
}

.stat-card h3{

    color:#355845;

    font-size:18px;

    margin-bottom:12px;
}

.stat-card p{

    color:#173528;

    font-size:2rem;

    font-weight:700;
}


/* =========================
   Toolbar
========================= */

.toolbar{

    display:flex;

    gap:20px;

    margin-bottom:35px;

    flex-wrap:wrap;
}

.search-box{

    flex:1;

    min-width:300px;

    padding:15px 18px;

    border:none;

    outline:none;

    border-radius:12px;

    background:white;

    font-size:16px;

    box-shadow:0 3px 8px rgba(0,0,0,.08);
}

.status-filter{

    width:220px;

    padding:15px;

    border:none;

    outline:none;

    border-radius:12px;

    background:white;

    font-size:15px;

    box-shadow:0 3px 8px rgba(0,0,0,.08);
}


/* =========================
   Trek Cards
========================= */

.trek-container{

    display:flex;

    flex-direction:column;

    gap:30px;

    margin-top:20px;
}

.trek-card{

    width:100%;

    background:white;

    padding:34px;

    border-radius:22px;

    box-shadow:0 6px 15px rgba(0,0,0,.08);

    transition:.25s;
}

.trek-card:hover{

    transform:translateY(-4px);
}

.trek-card:hover{

    transform:translateY(-4px);
}


/* =========================
   Trek Title
========================= */

.trek-title{

    color:#173528;

    font-size:36px;

    font-weight:700;

    margin-bottom:12px;
}

.location{

    display:flex;

    align-items:center;

    gap:10px;

    font-size:18px;

    color:#355845;

    margin-bottom:18px;
}

.description{

    color:#355845;

    font-size:17px;

    line-height:1.6;

    margin-bottom:24px;
}

.description strong{

    color:#234133;
}


/* =========================
   Information Grid
========================= */

.info-grid{

    display:grid;

    grid-template-columns:repeat(4,1fr);

    gap:16px;

    margin-top:25px;
}

.info-box{

    background:#F7F7F7;

    padding:18px;

    border-radius:14px;

    font-size:16px;

    color:#355845;

    transition:.2s;
}

.info-box:hover{

    background:#F1F1F1;
}

.info-box strong{

    color:#234133;

    font-weight:700;
}


/* =========================
   Empty State
========================= */

.empty-card{

    background:white;

    padding:50px;

    text-align:center;

    border-radius:18px;

    font-size:18px;

    color:#666;

    box-shadow:0 4px 12px rgba(0,0,0,.08);
}


/* =========================
   Responsive
========================= */

@media (max-width:1200px){

    .trek-container{

        grid-template-columns:1fr;
    }
}

@media (max-width:900px){

    .main-content{

        margin-left:0;

        padding:20px;
    }

    .toolbar{

        flex-direction:column;
    }

    .search-box{

        min-width:100%;
    }

    .status-filter{

        width:100%;
    }

    .page-title{

        font-size:36px;
    }

    .trek-title{

        font-size:36px;
    }

    .info-grid{

        grid-template-columns:1fr;
    }
}

</style>