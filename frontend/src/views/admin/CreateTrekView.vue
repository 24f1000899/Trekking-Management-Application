
<template>

    <div class="dashboard-layout">

        <!-- Sidebar -->
        <AdminSidebar />

        <!-- Main Content -->
        <main class="main-content">

            <h1 class="page-title">
                Trek Management
            </h1>

            <p class="subtitle">
                Create and manage trekking routes
            </p>

            <!-- Create Trek Form -->
            <div class="form-card">

                <h3 class="form-title">
                    Create New Trek
                </h3>

                <form @submit.prevent="createTrek">

                    <div class="row">

                        <!-- Trek Name -->
                        <div class="col-md-6 mb-4">

                            <label class="form-label">
                                Trek Name
                            </label>

                            <input
                                type="text"
                                class="form-control custom-input"
                                v-model="newTrek.trek_name"
                                placeholder="Enter trek name"
                                required
                            />

                        </div>

                        <!-- Location -->
                        <div class="col-md-6 mb-4">

                            <label class="form-label">
                                Location
                            </label>

                            <input
                                type="text"
                                class="form-control custom-input"
                                v-model="newTrek.location"
                                placeholder="Enter trek location"
                                required
                            />

                        </div>

                        <!-- Description -->
                        <div class="col-md-12 mb-4">

                            <label class="form-label">
                                Description
                            </label>

                            <textarea
                                rows="4"
                                class="form-control custom-textarea"
                                v-model="newTrek.description"
                                placeholder="Enter trek description"
                            ></textarea>

                        </div>

                        <!-- Difficulty -->
                        <div class="col-md-4 mb-4">

                            <label class="form-label">
                                Difficulty
                            </label>

                            <select
                                class="form-select custom-input"
                                v-model="newTrek.difficulty"
                                required
                            >

                                <option value="">
                                    Select Difficulty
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

                        </div>

                        <!-- Duration -->
                        <div class="col-md-4 mb-4">

                            <label class="form-label">
                                Duration (Days)
                            </label>

                            <input
                                type="number"
                                class="form-control custom-input"
                                v-model="newTrek.duration_days"
                                placeholder="Duration"
                                required
                            />

                        </div>

                        <!-- Slots -->
                        <div class="col-md-4 mb-4">

                            <label class="form-label">
                                Available Slots
                            </label>

                            <input
                                type="number"
                                class="form-control custom-input"
                                v-model="newTrek.available_slots"
                                placeholder="Available slots"
                                required
                            />

                        </div>

                        <!-- Price -->
                        <div class="col-md-4 mb-4">

                            <label class="form-label">
                                Price
                            </label>

                            <input
                                type="number"
                                class="form-control custom-input"
                                v-model="newTrek.price"
                                placeholder="Price"
                                required
                            />

                        </div>

                        <!-- Start Date -->
                        <div class="col-md-4 mb-4">

                            <label class="form-label">
                                Start Date
                            </label>

                            <input
                                type="date"
                                class="form-control custom-input"
                                v-model="newTrek.start_date"
                                required
                            />

                        </div>

                        <!-- End Date -->
                        <div class="col-md-4 mb-4">

                            <label class="form-label">
                                End Date
                            </label>

                            <input
                                type="date"
                                class="form-control custom-input"
                                v-model="newTrek.end_date"
                                required
                            />

                        </div>

                        <!-- Status -->
                        <div class="col-md-6 mb-4">

                            <label class="form-label">
                                Trek Status
                            </label>

                            <select
                                class="form-select custom-input"
                                v-model="newTrek.status"
                            >

                                <option value="PENDING">
                                    Pending
                                </option>

                                <option value="OPEN">
                                    Open
                                </option>

                                <option value="CLOSED">
                                    Closed
                                </option>

                            </select>

                        </div>

                        <!-- Assign Staff -->
                        <div class="col-md-6 mb-4">

                            <label class="form-label">
                                Assign Staff
                            </label>

                            <select
                                class="form-select custom-input"
                                v-model="newTrek.assigned_staff_id"
                            >

                                <option value="">
                                    Select Staff
                                </option>

                                <option
                                    v-for="staff in staffList"
                                    :key="staff.id"
                                    :value="staff.id"
                                >

                                    {{ staff.full_name }}

                                </option>

                            </select>

                        </div>

                    </div>

                    <!-- Error -->
                    <div
                        v-if="errorMessage"
                        class="alert alert-danger"
                    >

                        {{ errorMessage }}

                    </div>

                    <!-- Success -->
                    <div
                        v-if="successMessage"
                        class="alert alert-success"
                    >

                        {{ successMessage }}

                    </div>

                    <!-- Button -->
                    <button
                        type="submit"
                        class="btn create-btn"
                    >
                        Create Trek
                    </button>

                </form>

            </div>

            <!-- Trek List -->
            <div class="trek-section">

                <h3 class="section-title">
                    All Treks
                </h3>

                <div class="trek-grid">



                <!-- ===================================== -->
<!-- EDIT TREK MODAL -->
<!-- ===================================== -->

<div
    v-if="showEditModal"
    class="modal-overlay"
>

    <div class="edit-modal">

        <h2 class="mb-4">
            Edit Trek
        </h2>

        <div class="row">

            <div class="col-md-6 mb-3">

                <label class="form-label">
                    Trek Name
                </label>

                <input
                    type="text"
                    class="form-control custom-input"
                    v-model="editingTrek.trek_name"
                />

            </div>

            <div class="col-md-6 mb-3">

                <label class="form-label">
                    Location
                </label>

                <input
                    type="text"
                    class="form-control custom-input"
                    v-model="editingTrek.location"
                />

            </div>

            <div class="col-md-12 mb-3">

                <label class="form-label">
                    Description
                </label>

                <textarea
                    class="form-control custom-input"
                    v-model="editingTrek.description"
                ></textarea>

            </div>

            <div class="col-md-4 mb-3">

                <label class="form-label">
                    Difficulty
                </label>

                <select
                    class="form-control custom-input"
                    v-model="editingTrek.difficulty"
                >

                    <option>Easy</option>
                    <option>Moderate</option>
                    <option>Difficult</option>

                </select>

            </div>

            <div class="col-md-4 mb-3">

                <label class="form-label">
                    Duration
                </label>

                <input
                    type="number"
                    class="form-control custom-input"
                    v-model="editingTrek.duration_days"
                />

            </div>

            <div class="col-md-4 mb-3">

                <label class="form-label">
                    Slots
                </label>

                <input
                    type="number"
                    class="form-control custom-input"
                    v-model="editingTrek.available_slots"
                />

            </div>

            <div class="col-md-4 mb-3">

                <label class="form-label">
                    Price
                </label>

                <input
                    type="number"
                    class="form-control custom-input"
                    v-model="editingTrek.price"
                />

            </div>

            <div class="col-md-4 mb-3">

                <label class="form-label">
                    Start Date
                </label>

                <input
                    type="date"
                    class="form-control custom-input"
                    v-model="editingTrek.start_date"
                />

            </div>

            <div class="col-md-4 mb-3">

                <label class="form-label">
                    End Date
                </label>

                <input
                    type="date"
                    class="form-control custom-input"
                    v-model="editingTrek.end_date"
                />

            </div>

        </div>

        <div class="modal-actions">

            <button
                class="btn save-btn"
                @click="updateTrek"
            >
                Save Changes
            </button>

            <button
                class="btn cancel-btn"
                @click="showEditModal = false"
            >
                Cancel
            </button>

        </div>

    </div>

</div>

                    
<div
    class="trek-card"
    v-for="trek in treks"
    :key="trek.id"
>

    <!-- Trek Name -->
    <h3 class="trek-name">
        {{ trek.trek_name }}
    </h3>

    <!-- Location -->
    <p class="trek-location">
        📍 {{ trek.location }}
    </p>

    <!-- Description -->
    <p class="trek-description">

        <strong>Description:</strong>

        {{ trek.description }}

    </p>

    <!-- Trek Details -->

    <div class="trek-details">

        <p>
            <strong>Difficulty:</strong>

            {{ trek.difficulty }}
        </p>

        <p>
            <strong>Duration:</strong>

            {{ trek.duration_days }} days
        </p>

        <p>
            <strong>Available Slots:</strong>

            {{ trek.available_slots }}
        </p>

        <p>
            <strong>Booked Slots:</strong>

            {{ trek.booked_slots }}
        </p>

        <p>
            <strong>Price:</strong>

            ₹ {{ trek.price }}
        </p>

        <p>
            <strong>Status:</strong>

            {{ trek.status }}
        </p>

        <p>
            <strong>Start Date:</strong>

            {{ trek.start_date }}
        </p>

        <p>
            <strong>End Date:</strong>

            {{ trek.end_date }}
        </p>

        <p>
            <strong>Assigned Staff:</strong>

            <span
                v-if="trek.assigned_staff"
            >
                {{ trek.assigned_staff.full_name }}
            </span>

            <span
                v-else
            >
                Not Assigned
            </span>

        </p>

        <p>
            <strong>Created At:</strong>

            {{ trek.created_at }}
        </p>

    </div>

    <!-- Delete Button -->

    <div class="action-buttons">

    <button
        class="edit-btn"
        @click="openEditModal(trek)"
    >
        Edit
    </button>

    <button
        class="delete-btn"
        @click="deleteTrek(trek.id)"
    >
        Delete
    </button>

</div>

</div>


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

const token = localStorage.getItem(
    'auth_token'
)

const treks = ref([])

const staffList = ref([])

const errorMessage = ref('')

const successMessage = ref('')

const newTrek = ref({

    trek_name: '',

    location: '',

    description: '',

    difficulty: '',

    duration_days: '',

    available_slots: '',

    price: '',

    start_date: '',

    end_date: '',

    status: 'OPEN',

    assigned_staff_id: ''
})


// =========================
// FETCH TREKS
// =========================

const fetchTreks = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/treks',

            {
                headers: {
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


// =========================
// FETCH STAFF
// =========================

const fetchStaff = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/staff-list',

            {
                headers: {
                    'Authentication-Token': token
                }
            }
        )

        staffList.value = response.data
    }

    catch(error){

        console.log(error)
    }
}


// =========================
// CREATE TREK
// =========================

const createTrek = async () => {

    errorMessage.value = ''

    successMessage.value = ''

    try{

        await axios.post(

            'http://127.0.0.1:5000/api/treks',

            newTrek.value,

            {
                headers: {
                    'Authentication-Token': token
                }
            }
        )

        successMessage.value =
            'Trek created successfully.'

        fetchTreks()

        // Reset Form
        newTrek.value = {

            trek_name: '',

            location: '',

            description: '',

            difficulty: '',

            duration_days: '',

            available_slots: '',

            price: '',

            start_date: '',

            end_date: '',

            status: 'OPEN',

            assigned_staff_id: ''
        }
    }

    catch(error){

        console.log(error)

        if(error.response){

            errorMessage.value =
                error.response.data.message
        }

        else{

            errorMessage.value =
                'Failed to create trek.'
        }
    }
}


// =========================
// DELETE TREK
// =========================

const deleteTrek = async (trekId) => {

    try{

        await axios.delete(

            `http://127.0.0.1:5000/api/treks/${trekId}`,

            {
                headers: {
                    'Authentication-Token': token
                }
            }
        )

        fetchTreks()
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

    fetchTreks()

    fetchStaff()
})



const editingTrek = ref(null)

const showEditModal = ref(false)



const openEditModal = (trek) => {

    editingTrek.value = {

        ...trek,

        assigned_staff_id:
            trek.assigned_staff
            ? trek.assigned_staff.id
            : '',

        start_date:
            trek.start_date,

        end_date:
            trek.end_date
    }

    showEditModal.value = true
}



const updateTrek = async () => {

    try{

        await axios.put(

            `http://127.0.0.1:5000/api/treks/${editingTrek.value.id}`,

            editingTrek.value,

            {
                headers: {
                    'Authentication-Token': token
                }
            }
        )

        showEditModal.value = false

        fetchTreks()

    }

    catch(error){

        console.log(error)
    }
}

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

.active-menu{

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

    margin-bottom: 8px;
}

.subtitle{

    color: #3F5F4A;

    margin-bottom: 30px;
}

/* Form */

.form-card{

    background-color: white;

    padding: 30px;

    border-radius: 20px;

    margin-bottom: 35px;
}

.form-title{

    color: #1F3A2E;

    margin-bottom: 25px;
}

.form-label{

    color: #1F3A2E;

    font-weight: 600;

    margin-bottom: 8px;
}

.custom-input{

    height: 48px;

    border-radius: 12px;

    border: 1px solid #A7B7A6;
}

.custom-textarea{

    border-radius: 12px;

    border: 1px solid #A7B7A6;
}

.custom-input:focus,
.custom-textarea:focus{

    border-color: #3F5F4A;

    box-shadow: 0 0 0 0.15rem rgba(63,95,74,0.25);
}

.create-btn{

    background-color: #3F5F4A;

    color: white;

    border: none;

    padding: 12px 24px;

    border-radius: 12px;

    font-weight: 600;
}

.create-btn:hover{

    background-color: #1F3A2E;
}

/* Trek Cards */

.section-title{

    color: #1F3A2E;

    margin-bottom: 25px;
}

.trek-grid{

    display: grid;

    grid-template-columns: repeat(
        auto-fit,
        minmax(280px, 1fr)
    );

    gap: 25px;
}

.trek-card{

    background-color: white;

    padding: 25px;

    border-radius: 18px;

    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
}

.trek-card h3{

    color: #1F3A2E;

    margin-bottom: 12px;
}

.trek-card p{

    color: #3F5F4A;

    margin-bottom: 8px;
}

.delete-btn{

    margin-top: 15px;

    background-color: #842029;

    color: white;

    border: none;

    border-radius: 10px;

    width: 100%;
}

.delete-btn:hover{

    background-color: #6a1a21;
}



.trek-name{

    color: #1F3A2E;

    font-size: 32px;

    font-weight: 700;

    margin-bottom: 10px;
}

.trek-location{

    color: #3F5F4A;

    font-size: 18px;

    margin-bottom: 18px;
}

.trek-description{

    margin-bottom: 20px;

    color: #4b4b4b;

    line-height: 1.6;
}

.trek-details{

    display: grid;

    grid-template-columns:
        repeat(auto-fit, minmax(240px, 1fr));

    gap: 10px;

    margin-bottom: 25px;
}

.trek-details p{

    background-color: #F8F8F8;

    padding: 12px;

    border-radius: 10px;

    margin: 0;
}






.action-buttons{

    display: flex;

    align-items: center;

    gap: 16px;

    margin-top: 20px;

    width: 100%;
}


/* COMMON BUTTON STYLE */

.edit-btn,
.delete-btn{

    flex: 1;

    height: 58px;

    margin: 0;

    padding: 0;

    border: none;

    border-radius: 12px;

    font-size: 18px;

    font-weight: 600;

    color: white;

    display: flex;

    justify-content: center;

    align-items: center;

    line-height: 1;

    vertical-align: middle;
}


/* EDIT */

.edit-btn{

    background-color: #3F5F4A;
}

.edit-btn:hover{

    background-color: #2E4737;
}


/* DELETE */

.delete-btn{

    background-color: #842029;
}

.delete-btn:hover{

    background-color: #6a1a21;
}








.modal-overlay{

    position: fixed;

    inset: 0;

    background-color: rgba(0,0,0,0.5);

    display: flex;

    justify-content: center;

    align-items: center;

    z-index: 1000;
}

.edit-modal{

    width: 900px;

    max-height: 90vh;

    overflow-y: auto;

    background-color: white;

    padding: 35px;

    border-radius: 20px;
}

.modal-actions{

    display: flex;

    gap: 15px;

    margin-top: 25px;
}

.save-btn{

    background-color: #3F5F4A;

    color: white;
}

.cancel-btn{

    background-color: #842029;

    color: white;
}


</style>
