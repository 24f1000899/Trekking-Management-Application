<template>

    <div class="dashboard-container">

        <h1>
            Welcome Admin
        </h1>

        <button
            class="btn logout-btn"
            @click="logout"
        >
            Logout
        </button>

    </div>

</template>

<script setup>

import { useRouter } from 'vue-router'

const router = useRouter()

const logout = () => {

    localStorage.removeItem('auth_token')

    localStorage.removeItem('user_role')

    localStorage.removeItem('user_name')

    router.push('/login')
}

</script>

<style scoped>

.dashboard-container{

    min-height: 100vh;

    background-color: #E7E1D3;

    display: flex;

    flex-direction: column;

    justify-content: center;

    align-items: center;
}

.logout-btn{

    margin-top: 20px;

    background-color: #3F5F4A;

    color: white;

    border: none;
}

</style>
