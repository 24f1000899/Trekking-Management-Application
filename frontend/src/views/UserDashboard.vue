
<template>

    <div class="dashboard-page">

        <!-- Navbar -->
        <nav class="dashboard-navbar">

            <h2 class="logo">
                Trekking Management
            </h2>

            <button
                class="btn logout-btn"
                @click="logout"
            >
                Logout
            </button>

        </nav>

        <!-- Main Content -->
        <div class="dashboard-content">

            <h1 class="welcome-title">
                Welcome Trekker 👋
            </h1>

            <p class="welcome-subtitle">
                Explore exciting trekking adventures.
            </p>

        </div>

    </div>

</template>

<script setup>

import { useRouter } from 'vue-router'

const router = useRouter()

const logout = () => {

    // Remove stored session
    localStorage.removeItem('auth_token')

    localStorage.removeItem('user_role')

    localStorage.removeItem('user_name')

    // Redirect to login
    router.push('/login')
}

</script>

<style scoped>

.dashboard-page{

    min-height: 100vh;

    background-color: #E7E1D3;
}

/* Navbar */

.dashboard-navbar{

    height: 75px;

    background-color: #1F3A2E;

    display: flex;

    justify-content: space-between;

    align-items: center;

    padding: 0 40px;
}

.logo{

    color: white;

    font-weight: 700;

    margin: 0;
}

.logout-btn{

    background-color: #D6C6BA;

    color: #1F3A2E;

    border: none;

    font-weight: 600;

    padding: 10px 22px;

    border-radius: 10px;
}

.logout-btn:hover{

    background-color: #C5B2A4;
}

/* Content */

.dashboard-content{

    padding: 50px;
}

.welcome-title{

    color: #1F3A2E;

    font-weight: 700;

    margin-bottom: 10px;
}

.welcome-subtitle{

    color: #3F5F4A;

    font-size: 1.1rem;
}

</style>

