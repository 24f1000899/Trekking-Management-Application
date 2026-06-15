<template>

```
<div class="dashboard-layout">

    <UserSidebar />

    <main class="main-content">

        <h1 class="page-title">
            My Profile
        </h1>

        <p class="subtitle">
            Manage your account information
        </p>

        <div class="profile-card">

            <div class="form-group">

                <label>
                    Full Name
                </label>

                <input
                    v-model="profile.full_name"
                    type="text"
                >

            </div>

            <div class="form-group">

                <label>
                    Email
                </label>

                <input
                    v-model="profile.email"
                    type="email"
                    disabled
                >

            </div>

            <div class="form-group">

                <label>
                    Phone Number
                </label>

                <input
                    v-model="profile.phone"
                    type="text"
                >

            </div>

            <button
                class="save-btn"
                @click="updateProfile"
            >
                Save Changes
            </button>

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

const profile = ref({

    full_name: '',

    email: '',

    phone: ''
})


// =========================
// FETCH PROFILE
// =========================

const fetchProfile = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/user/profile',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        profile.value = response.data
    }

    catch(error){

        console.log(error)
    }
}


// =========================
// UPDATE PROFILE
// =========================

const updateProfile = async () => {

    try{

        await axios.put(

            'http://127.0.0.1:5000/api/user/profile',

            {

                full_name:
                profile.value.full_name,

                phone:
                profile.value.phone
            },

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        alert(
            'Profile updated successfully'
        )

    }

    catch(error){

        alert(

            error.response?.data?.message ||

            'Failed to update profile'
        )
    }
}


// =========================

onMounted(() => {

    fetchProfile()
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

.profile-card{

    background:white;

    padding:35px;

    border-radius:20px;

    max-width:700px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.form-group{

    margin-bottom:22px;
}

.form-group label{

    display:block;

    margin-bottom:8px;

    color:#173528;

    font-weight:600;
}

.form-group input{

    width:100%;

    padding:14px;

    border:1px solid #ddd;

    border-radius:10px;

    font-size:16px;
}

.form-group input:disabled{

    background:#F5F5F5;

    color:#777;
}

.save-btn{

    width:100%;

    padding:14px;

    border:none;

    border-radius:12px;

    background:#173528;

    color:white;

    font-size:16px;

    font-weight:600;

    cursor:pointer;
}

.save-btn:hover{

    background:#2B5742;
}

</style>
