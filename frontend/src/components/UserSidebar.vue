<template>

<div class="sidebar">


<div>

    <h2 class="logo">
        Trek User
    </h2>

    <ul class="menu">

        <li @click="goDashboard">
            Dashboard
        </li>

        <li @click="goTreks">
            Available Treks
        </li>

        <li @click="goBookings">
            My Bookings
        </li>

        <li @click="goProfile">
            Profile
        </li>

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

    router.push('/user-dashboard')
}

const goTreks = () => {

    router.push('/user/treks')
}

const goBookings = () => {

    router.push('/user/bookings')
}

const goProfile = () => {

    router.push('/user/profile')
}

const logout = () => {

    localStorage.clear()

    router.push('/login')
}

</script>

<style scoped>

.sidebar{

    position:fixed;

    top:0;

    left:0;

    width:220px;

    height:100vh;

    background:#0F2D23;

    padding:24px 20px;

    display:flex;

    flex-direction:column;

    justify-content:space-between;

    color:white;
}

.logo{

    font-size:1.7rem;

    font-weight:700;

    margin-bottom:40px;
}

.menu{

    list-style:none;

    padding:0;
}

.menu li{

    margin-bottom:18px;

    cursor:pointer;

    font-weight:600;
}

.menu li:hover{

    color:#d8c9bb;
}

.logout-btn{

    width:100%;

    border:none;

    padding:12px;

    border-radius:10px;

    background:#D6C6BA;

    color:#173D2B;

    font-weight:700;

    cursor:pointer;
}

</style>
