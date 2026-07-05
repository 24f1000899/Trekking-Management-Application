<template>

    <aside class="sidebar">

        <div>

            <h2 class="logo">
                Trek Admin
            </h2>

            <nav class="nav-links">

                <router-link
                    to="/admin-dashboard"
                    class="nav-item"
                    active-class="active-link"
                >
                    Dashboard
                </router-link>

                <router-link
                    to="/admin/create-trek"
                    class="nav-item"
                    active-class="active-link"
                >
                    Create Trek
                </router-link>

                <router-link
                    to="/admin/manage-staff"
                    class="nav-item"
                    active-class="active-link"
                >
                    Manage Staff
                </router-link>

                <router-link
                    to="/admin/manage-users"
                    class="nav-item"
                    active-class="active-link"
                >
                    Manage Users
                </router-link>

                <router-link
                    to="/admin/bookings"
                    class="nav-item"
                    active-class="active-link"
                >
                    Bookings
                </router-link>

                <router-link
                    to="/admin/trek-history"
                    class="nav-item"
                    active-class="active-link"
                >
                    Trekking History
                </router-link>

            </nav>

        </div>

        <button
            class="logout-btn"
            @click="logout"
        >
            Logout
        </button>

    </aside>

</template>

<script setup>

import { useRouter } from 'vue-router'

const router = useRouter()

const logout = () => {

    localStorage.clear()

    router.push('/login')
}

</script>

<style scoped>

.sidebar{

    width:220px;

    min-width:220px;

    background:#0F2D23;

    padding:24px 20px;

    display:flex;

    flex-direction:column;

    justify-content:space-between;

    position:fixed;

    left:0;

    top:0;

    bottom:0;
}

.logo{

    color:white;

    font-size:28px;

    font-weight:700;

    line-height:1.2;

    margin-bottom:36px;
}

.nav-links{

    display:flex;

    flex-direction:column;

    gap:18px;
}

.nav-item{

    color:white;

    text-decoration:none;

    font-size:16px;

    font-weight:500;

    transition:0.2s;
}

.nav-item:hover{

    color:#D6C6BA;
}

.active-link{

    color:#D6C6BA;

    font-weight:700;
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

</style>