<template>

<div class="sidebar">

    <div>

        <h2 class="logo">
            Trek Staff
        </h2>

        <ul class="menu">

            <li
                @click="goDashboard"
            >
                Dashboard
            </li>

            <!-- <li
                @click="goDashboard"
            >
                My Assigned Treks
            </li> -->

        </ul>

    </div>

    <button
        class="logout-btn"
        @click="logout"
    >
        Logout
    </button>

</div>

</template>

<script setup>

import { useRouter } from 'vue-router'

const router = useRouter()

const goDashboard = () => {

    router.push(
        '/staff-dashboard'
    )
}

const goMyTreks = () => {

    router.push(
        '/staff-dashboard'
    )

    // Later:
    // router.push('/staff/my-treks')
}

const logout = () => {

    localStorage.removeItem(
        'auth_token'
    )

    localStorage.removeItem(
        'user_role'
    )

    localStorage.removeItem(
        'user_name'
    )

    router.push('/login')
}

</script>

<style scoped>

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

    color: white;

    z-index: 1000;
}

.logo{

    font-size: 1.8rem;

    font-weight: 700;

    margin-bottom: 40px;
}

.menu{

    list-style: none;

    padding: 0;
}

.menu li{

    margin-bottom: 18px;

    cursor: pointer;

    font-size: 1rem;

    font-weight: 600;

    padding: 10px 12px;

    border-radius: 10px;

    transition: 0.2s;
}

.menu li:hover{

    background: rgba(
        255,
        255,
        255,
        0.08
    );

    color: #D6C6BA;
}

.logout-btn{

    width: 100%;

    border: none;

    padding: 12px;

    border-radius: 10px;

    background: #D6C6BA;

    color: #173D2B;

    font-weight: 700;

    cursor: pointer;

    transition: 0.2s;
}

.logout-btn:hover{

    background: #C8B6A9;
}

</style>