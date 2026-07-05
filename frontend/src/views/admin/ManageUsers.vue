<template>

    <div class="dashboard-layout">

        <AdminSidebar />

        <main class="main-content">

            <h1 class="page-title">
                Manage Users
            </h1>

            <p class="subtitle">
                View, search, blacklist and deactivate users
            </p>

            <!-- Search -->

            <div class="search-card">

                <input
                    v-model="search"
                    type="text"
                    placeholder="Search by ID, Name or Email"
                    class="search-input"
                />

            </div>

            <!-- Users -->

            <div
                v-for="user in filteredUsers"
                :key="user.id"
                class="user-card"
            >

                <h2

    class="user-title"

    @click="viewHistory(user.id)"

>

    {{ user.full_name }}

</h2>

                <p class="email">
                    {{ user.email }}
                </p>

                <div class="info-grid">

                    <div class="info-box">
                        <strong>ID:</strong>
                        {{ user.id }}
                    </div>

                    <div class="info-box">
                        <strong>Phone:</strong>
                        {{ user.phone || 'N/A' }}
                    </div>

                    <div class="info-box">
                        <strong>Bookings:</strong>
                        {{ user.total_bookings }}
                    </div>

                    <div class="info-box">
                        <strong>Active:</strong>
                        {{ user.active ? 'YES' : 'NO' }}
                    </div>

                    <div class="info-box">
                        <strong>Blacklisted:</strong>
                        {{ user.is_blacklisted ? 'YES' : 'NO' }}
                    </div>

                    <div class="info-box">
                        <strong>Joined:</strong>
                        {{ user.created_at }}
                    </div>

                </div>

                <div class="button-row">

                    <button
                        class="activate-btn"
                        @click="toggleActive(user)"
                    >
                        {{ user.active ? 'Deactivate' : 'Activate' }}
                    </button>

                    <button
                        class="blacklist-btn"
                        @click="toggleBlacklist(user)"
                    >
                        {{ user.is_blacklisted ? 'Remove Blacklist' : 'Blacklist' }}
                    </button>

                    <button
                        class="delete-btn"
                        @click="deleteUser(user.id)"
                    >
                        Delete
                    </button>

                </div>

            </div>

        </main>

    </div>

</template>

<script setup>

import AdminSidebar from '@/components/AdminSidebar.vue'

import axios from 'axios'

import { ref, computed, onMounted } from 'vue'

const token = localStorage.getItem('auth_token')

const users = ref([])

const search = ref('')

const fetchUsers = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/admin/users',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        users.value = response.data
    }

    catch(error){

        console.log(error)
    }
}

const filteredUsers = computed(() => {

    return users.value.filter(user =>

        user.full_name.toLowerCase().includes(
            search.value.toLowerCase()
        )

        ||

        user.email.toLowerCase().includes(
            search.value.toLowerCase()
        )

        ||

        String(user.id).includes(search.value)
    )
})

const toggleActive = async(user) => {

    try{

        await axios.put(

            `http://127.0.0.1:5000/api/admin/users/${user.id}`,

            {
                active: !user.active
            },

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        fetchUsers()
    }

    catch(error){

        console.log(error)
    }
}

const toggleBlacklist = async(user) => {

    try{

        await axios.put(

            `http://127.0.0.1:5000/api/admin/users/${user.id}`,

            {
                is_blacklisted: !user.is_blacklisted
            },

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        fetchUsers()
    }

    catch(error){

        console.log(error)
    }
}

const deleteUser = async(id) => {

    if(!confirm('Delete this user?')) return

    try{

        await axios.delete(

            `http://127.0.0.1:5000/api/admin/users/${id}`,

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        fetchUsers()
    }

    catch(error){

        console.log(error)
    }
}

onMounted(() => {

    fetchUsers()
})


import { useRouter } from 'vue-router'

const router = useRouter()

const viewHistory = (id)=>{

    router.push(`/admin/user-history/${id}`)

}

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
    margin-bottom:25px;
}

.search-card{
    background:white;
    padding:20px;
    border-radius:16px;
    margin-bottom:25px;
}

.search-input{
    width:100%;
    padding:14px;
    border-radius:10px;
    border:1px solid #ddd;
}

.user-card{
    background:white;
    padding:25px;
    border-radius:18px;
    margin-bottom:25px;
}

.email{
    color:#666;
    margin-bottom:20px;
}

.info-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
    gap:12px;
}

.info-box{
    background:#F5F5F5;
    padding:14px;
    border-radius:12px;
}

.button-row{
    display:flex;
    gap:15px;
    margin-top:20px;
}

.activate-btn,
.blacklist-btn,
.delete-btn{
    flex:1;
    border:none;
    padding:14px;
    color:white;
    border-radius:12px;
    cursor:pointer;
}

.activate-btn{
    background:#3F5F4A;
}

.blacklist-btn{
    background:#A35C00;
}

.delete-btn{
    background:#8B1E1E;
}

.user-title{

    cursor:pointer;

    color:#173528;

    transition:.25s;

}

.user-title:hover{

    color:#2E8B57;

    text-decoration:underline;

}

</style>