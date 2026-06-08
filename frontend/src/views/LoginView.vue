

<template>
    <div class="login-page">

        <div class="login-card">

            <h1 class="login-title">
                Trekking Management
            </h1>

            <p class="login-subtitle">
                Explore. Trek. Conquer.
            </p>

            <form @submit.prevent="handleLogin">

                <div class="mb-4">

                    <label class="form-label">
                        Email
                    </label>

                    <input
                        type="email"
                        class="form-control custom-input"
                        v-model="email"
                        placeholder="Enter your email"
                    />

                </div>

                <div class="mb-4">

                    <label class="form-label">
                        Password
                    </label>

                    <input
                        type="password"
                        class="form-control custom-input"
                        v-model="password"
                        placeholder="Enter your password"
                    />

                </div>

                
<div
    v-if="errorMessage"
    class="alert alert-danger"
>

    {{ errorMessage }}

</div>


                <button
                    type="submit"
                    class="btn login-btn w-100"
                >
                    Login
                </button>

                <button
                    type="button"
                    class="btn register-btn w-100 mt-3"
                    @click="goToRegister"
                >
                    Create New Account
                </button>

            </form>

        </div>

    </div>
</template>



<script setup>

import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const router = useRouter()

const email = ref('')
const password = ref('')

const errorMessage = ref('')

const handleLogin = async () => {

    errorMessage.value = ''

    try {

        const response = await axios.post(
            'http://127.0.0.1:5000/api/login',
            {
                email: email.value,
                password: password.value
            }
        )

        const userData = response.data.user_details

        // Store token
        localStorage.setItem(
            'auth_token',
            userData.auth_token
        )

        // Store role
        localStorage.setItem(
            'user_role',
            userData.roles[0]
        )

        // Store user info
        localStorage.setItem(
            'user_name',
            userData.full_name
        )

        // Role-based redirection
        if(userData.roles.includes('admin')){

            router.push('/admin-dashboard')
        }

        else if(userData.roles.includes('staff')){

            router.push('/staff-dashboard')
        }

        else{

            router.push('/user-dashboard')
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
                'Server error'
        }
    }
}

const goToRegister = () => {

    router.push('/register')
}






</script>


<style scoped>

.login-page{
    min-height: 100vh;
    background-color: #E7E1D3;

    display: flex;
    justify-content: center;
    align-items: center;
}

.login-card{

    width: 420px;

    background-color: white;

    padding: 45px;

    border-radius: 20px;

    box-shadow: -8px 0px 0px #3F5F4A;

}

.login-title{

    text-align: center;

    color: #1F3A2E;

    font-weight: 700;

    margin-bottom: 10px;
}

.login-subtitle{

    text-align: center;

    color: #3F5F4A;

    margin-bottom: 35px;
}

.form-label{

    color: #1F3A2E;

    font-weight: 600;
}

.custom-input{

    height: 50px;

    border-radius: 12px;

    border: 1px solid #A7B7A6;
}

.custom-input:focus{

    border-color: #3F5F4A;

    box-shadow: 0 0 0 0.15rem rgba(63,95,74,0.25);
}

.login-btn{

    height: 50px;

    border-radius: 12px;

    background-color: #3F5F4A;

    border: none;

    color: white;

    font-weight: 600;
}

.login-btn:hover{

    background-color: #1F3A2E;
}

.register-btn{

    height: 50px;

    border-radius: 12px;

    background-color: #D6C6BA;

    border: none;

    color: #1F3A2E;

    font-weight: 600;
}

.register-btn:hover{

    background-color: #C5B2A4;
}

</style>

