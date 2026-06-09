<template>

    <div class="staff-page">

        <!-- SIDEBAR -->

        <AdminSidebar />



        <!-- MAIN CONTENT -->

        <main class="main-content">

            <h1 class="page-title">
                Staff Management
            </h1>

            <p class="page-subtitle">
                Create and manage trek staff
            </p>



            <!-- CREATE STAFF -->

            <div class="form-card">

                <h2 class="section-title">
                    Create Staff
                </h2>

                <div class="row">

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Full Name
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="form.full_name"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Email
                        </label>

                        <input
                            type="email"
                            class="form-control custom-input"
                            v-model="form.email"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Phone
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="form.phone"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Password
                        </label>

                        <input
                            type="password"
                            class="form-control custom-input"
                            v-model="form.password"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Experience (Years)
                        </label>

                        <input
                            type="number"
                            class="form-control custom-input"
                            v-model="form.experience_years"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Emergency Contact
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="form.emergency_contact"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Specialization
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="form.specialization"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Status
                        </label>

                        <select
                            class="form-control custom-input"
                            v-model="form.status"
                        >

                            <option value="AVAILABLE">
                                AVAILABLE
                            </option>

                            <option value="ON_TREK">
                                ON_TREK
                            </option>

                            <option value="INACTIVE">
                                INACTIVE
                            </option>

                        </select>

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Joined On
                        </label>

                        <input
                            type="date"
                            class="form-control custom-input"
                            v-model="form.joined_on"
                        />

                    </div>

                </div>

                <div
                    v-if="errorMessage"
                    class="alert alert-danger"
                >
                    {{ errorMessage }}
                </div>

                <div
                    v-if="successMessage"
                    class="alert alert-success"
                >
                    {{ successMessage }}
                </div>

                <button
                    class="create-btn"
                    @click="createStaff"
                >
                    Create Staff
                </button>

            </div>



            <!-- ALL STAFF -->

            <div class="staff-section">

                <h2 class="all-staff-title">
                    All Staff
                </h2>

                <div
                    v-for="staff in staffList"
                    :key="staff.id"
                    class="staff-card"
                >

                    <h3 class="staff-name">
                        {{ staff.full_name }}
                    </h3>

                    <p class="staff-email">
                        📧 {{ staff.email }}
                    </p>

                    <div class="staff-grid">

                        <div class="info-box">

                            <strong>Phone:</strong>

                            {{ staff.phone || 'N/A' }}

                        </div>

                        <div class="info-box">

                            <strong>Status:</strong>

                            {{ staff.active ? 'Active' : 'Inactive' }}

                        </div>

                        <div class="info-box">

                            <strong>Blacklisted:</strong>

                            {{ staff.is_blacklisted ? 'Yes' : 'No' }}

                        </div>

                        <div class="info-box">

                            <strong>Experience:</strong>

                            {{
                                staff.staff_profile?.experience_years || 0
                            }} years

                        </div>

                        <div class="info-box">

                            <strong>Emergency Contact:</strong>

                            {{
                                staff.staff_profile?.emergency_contact || 'N/A'
                            }}

                        </div>

                        <div class="info-box">

                            <strong>Specialization:</strong>

                            {{
                                staff.staff_profile?.specialization || 'N/A'
                            }}

                        </div>

                        <div class="info-box">

                            <strong>Availability:</strong>

                            {{
                                staff.staff_profile?.status || 'AVAILABLE'
                            }}

                        </div>

                        <div class="info-box">

                            <strong>Joined On:</strong>

                            {{
                                staff.staff_profile?.joined_on || 'N/A'
                            }}

                        </div>

                        <div class="info-box">

                            <strong>Created At:</strong>

                            {{ formatDate(staff.created_at) }}

                        </div>

                    </div>



                    <!-- BUTTONS -->

                    <div class="button-row">

                        <button
                            class="edit-btn"
                            @click="openEditModal(staff)"
                        >
                            Edit
                        </button>

                        <button
                            class="delete-btn"
                            @click="deleteStaff(staff.id)"
                        >
                            Delete
                        </button>

                    </div>

                </div>

            </div>

        </main>



        <!-- EDIT STAFF MODAL -->

        <div
            v-if="showEditModal"
            class="modal-overlay"
        >

            <div class="edit-modal">

                <h2 class="modal-title">
                    Edit Staff
                </h2>

                <div class="row">

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Full Name
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="editForm.full_name"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Email
                        </label>

                        <input
                            type="email"
                            class="form-control custom-input"
                            v-model="editForm.email"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Phone
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="editForm.phone"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Password
                        </label>

                        <input
                            type="password"
                            class="form-control custom-input"
                            v-model="editForm.password"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Experience
                        </label>

                        <input
                            type="number"
                            class="form-control custom-input"
                            v-model="editForm.experience_years"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Emergency Contact
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="editForm.emergency_contact"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Specialization
                        </label>

                        <input
                            type="text"
                            class="form-control custom-input"
                            v-model="editForm.specialization"
                        />

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Status
                        </label>

                        <select
                            class="form-control custom-input"
                            v-model="editForm.status"
                        >

                            <option value="AVAILABLE">
                                AVAILABLE
                            </option>

                            <option value="ON_TREK">
                                ON_TREK
                            </option>

                            <option value="INACTIVE">
                                INACTIVE
                            </option>

                        </select>

                    </div>

                    <div class="col-md-6 mb-4">

                        <label class="form-label">
                            Joined On
                        </label>

                        <input
                            type="date"
                            class="form-control custom-input"
                            v-model="editForm.joined_on"
                        />

                    </div>

                </div>

                <div class="modal-buttons">

                    <button
                        class="save-btn"
                        @click="updateStaff"
                    >
                        Save Changes
                    </button>

                    <button
                        class="cancel-btn"
                        @click="showEditModal = false"
                    >
                        Cancel
                    </button>

                </div>

            </div>

        </div>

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

const errorMessage = ref('')

const successMessage = ref('')

const editingStaffId = ref(null)

const showEditModal = ref(false)

const staffList = ref([])



const form = ref({

    full_name: '',

    email: '',

    phone: '',

    password: '',

    experience_years: '',

    emergency_contact: '',

    specialization: '',

    status: 'AVAILABLE',

    joined_on: ''
})



const editForm = ref({

    full_name: '',

    email: '',

    password: '',

    phone: '',

    experience_years: '',

    emergency_contact: '',

    specialization: '',

    status: 'AVAILABLE',

    joined_on: '',

    active: true,

    is_blacklisted: false
})



const fetchStaff = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/manage-staff',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        staffList.value = response.data

    }catch(error){

        console.log(error)
    }
}



const createStaff = async () => {

    errorMessage.value = ''

    successMessage.value = ''

    try{

        await axios.post(

            'http://127.0.0.1:5000/api/manage-staff',

            form.value,

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        successMessage.value =
            'Staff created successfully.'

        form.value = {

            full_name: '',

            email: '',

            phone: '',

            password: '',

            experience_years: '',

            emergency_contact: '',

            specialization: '',

            status: 'AVAILABLE',

            joined_on: ''
        }

        fetchStaff()

    }catch(error){

        console.log(error)

        errorMessage.value =
            'Failed to create staff.'
    }
}



const openEditModal = (staff) => {

    editingStaffId.value = staff.id

    editForm.value = {

        full_name: staff.full_name,

        email: staff.email,

        password: '',

        phone: staff.phone,

        experience_years:
            staff.staff_profile?.experience_years || '',

        emergency_contact:
            staff.staff_profile?.emergency_contact || '',

        specialization:
            staff.staff_profile?.specialization || '',

        status:
            staff.staff_profile?.status || 'AVAILABLE',

        joined_on:
            staff.staff_profile?.joined_on || '',

        active: staff.active,

        is_blacklisted:
            staff.is_blacklisted
    }

    showEditModal.value = true
}



const updateStaff = async () => {

    errorMessage.value = ''

    successMessage.value = ''

    try{

        await axios.put(

            `http://127.0.0.1:5000/api/manage-staff/${editingStaffId.value}`,

            editForm.value,

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        successMessage.value =
            'Staff updated successfully.'

        showEditModal.value = false

        fetchStaff()

    }catch(error){

        console.log(error)

        errorMessage.value =
            'Failed to update staff.'
    }
}



const deleteStaff = async (staffId) => {

    try{

        await axios.delete(

            `http://127.0.0.1:5000/api/manage-staff/${staffId}`,

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        fetchStaff()

    }catch(error){

        console.log(error)
    }
}



const logout = () => {

    localStorage.clear()

    router.push('/login')
}



const formatDate = (date) => {

    if(!date) return 'N/A'

    return new Date(date).toLocaleString()
}



onMounted(() => {

    fetchStaff()
})

</script>



<style scoped>

.staff-page{

    display:flex;

    min-height:100vh;

    background:#DCD6C8;
}



/* SIDEBAR */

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

    color:white;

    font-size:28px;

    font-weight:700;

    line-height:1.2;

    margin-bottom:32px;
}

.nav-links{

    display:flex;

    flex-direction:column;

    gap:10px;
}

.nav-item{

    color:white;

    text-decoration:none;

    font-size:16px;

    font-weight:500;
}

.active-link{

    color:#E4D5C8;
}

.logout-btn{

    border:none;

    background:#D5C7BA;

    color:#0F2D23;

    padding:10px;

    border-radius:8px;

    font-size:14px;

    font-weight:600;
}


/* MAIN */

.main-content{

    flex: 1;

    margin-left: 220px;

    width: calc(100% - 220px);

    padding: 40px;

    min-height: 100vh;

    overflow-x: hidden;
}

.page-title{

    font-size:38px;

    font-weight:700;

    color:#173528;

    margin-bottom:6px;
}

.page-subtitle{

    font-size:18px;

    color:#355544;

    margin-bottom:24px;
}


/* FORM */

.form-card{

    background:white;

    padding:28px;

    border-radius:20px;

    margin-bottom:32px;
}

.section-title{

    font-size:32px;

    font-weight:700;

    margin-bottom:24px;

    color:#173528;
}

.form-label{

    font-weight:600;

    margin-bottom:8px;

    color:#173528;

    font-size:15px;
}

.custom-input{

    height:48px;

    border-radius:12px;

    border:1px solid #A7B7A6;

    font-size:15px;
}



.custom-input:focus{

    border-color:#3F5F4A;

    box-shadow:0 0 0 0.15rem rgba(63,95,74,0.25);
}




.create-btn{

    border:none;

    background:#3F5F4A;

    color:white;

    padding:12px 22px;

    border-radius:10px;

    font-weight:600;

    font-size:15px;
}



/* STAFF LIST */

.all-staff-title{

    font-size:32px;

    font-weight:700;

    color:#173528;

    margin-bottom:20px;
}

.staff-card{

    background:white;

    border-radius:20px;

    padding:28px;

    margin-bottom:24px;
}

.staff-name{

    font-size:28px;

    font-weight:700;

    color:#173528;

    margin-bottom:10px;
}

.staff-email{

    color:#355544;

    font-size:16px;

    margin-bottom:20px;
}

.staff-grid{

    display:grid;

    grid-template-columns:repeat(4,1fr);

    gap:12px;

    margin-bottom:24px;
}

.info-box{

    background:#F5F5F5;

    border-radius:12px;

    padding:14px;

    font-size:15px;

    color:#355544;
}



/* BUTTONS */

.button-row{

    display:flex;

    gap:14px;

    align-items:stretch;
}

.edit-btn,
.delete-btn{

    flex:1;

    border:none;

    border-radius:12px;

    padding:16px;

    color:white;

    font-size:18px;

    font-weight:600;

    display:flex;

    align-items:center;

    justify-content:center;
}

.edit-btn{

    background:#3F5F4A;
}

.delete-btn{

    background:#8E1B26;
}



/* MODAL */

/* MODAL */

.modal-overlay{

    position:fixed;

    inset:0;

    background:rgba(0,0,0,0.45);

    display:flex;

    align-items:center;

    justify-content:center;

    z-index:999;

    padding:20px;
}

.edit-modal{

    background:white;

    width:100%;

    max-width:900px;

    border-radius:20px;

    padding:28px;

    box-shadow:0 8px 30px rgba(0,0,0,0.18);

    max-height:90vh;

    overflow-y:auto;
}

.modal-title{

    font-size:32px;

    font-weight:700;

    margin-bottom:24px;

    color:#173528;
}

.modal-buttons{

    display:flex;

    gap:12px;

    margin-top:18px;
}

.save-btn,
.cancel-btn{

    border:none;

    border-radius:10px;

    padding:12px 24px;

    color:white;

    font-weight:600;

    font-size:15px;

    min-width:140px;
}

.save-btn{

    background:#3F5F4A;
}

.cancel-btn{

    background:#8E1B26;
}



/* SMALLER INPUTS INSIDE MODAL */

.edit-modal .custom-input{

    height:50px;

    font-size:15px;

    border-radius:12px;
}

.edit-modal .form-label{

    font-size:15px;

    margin-bottom:8px;
}



/* MOBILE */

@media(max-width:768px){

    .edit-modal{

        padding:22px;
    }

    .modal-title{

        font-size:26px;
    }

    .modal-buttons{

        flex-direction:column;
    }

    .save-btn,
    .cancel-btn{

        width:100%;
    }
}

</style>