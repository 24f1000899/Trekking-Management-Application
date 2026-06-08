
<template>

    <div class="register-page">

        <div class="register-card">

            <h1 class="register-title">
                Create New Account
            </h1>

            <p class="register-subtitle">
                Start your trekking journey today
            </p>

            <form @submit.prevent="handleRegister">

                <!-- Full Name -->
                <div class="mb-4">

                    <label class="form-label">
                        Full Name
                    </label>

                    <input
                        type="text"
                        class="form-control custom-input"
                        v-model="fullName"
                        placeholder="Enter your full name"
                    />

                </div>

                <!-- Email -->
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

                <!-- Password -->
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

                <!-- Confirm Password -->
                <div class="mb-4">

                    <label class="form-label">
                        Confirm Password
                    </label>

                    <input
                        type="password"
                        class="form-control custom-input"
                        v-model="confirmPassword"
                        placeholder="Confirm your password"
                    />

                </div>

                <!-- Error Message -->
                <div
                    v-if="errorMessage"
                    class="alert alert-danger"
                >

                    {{ errorMessage }}

                </div>

                <!-- Success Message -->
                <div
                    v-if="successMessage"
                    class="alert alert-success"
                >

                    {{ successMessage }}

                </div>

                <!-- Register Button -->
                <button
                    type="submit"
                    class="btn register-btn w-100"
                >
                    Create Account
                </button>

                <!-- Back to Login -->
                <button
                    type="button"
                    class="btn login-btn w-100 mt-3"
                    @click="goToLogin"
                >
                    Back to Login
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

const fullName = ref('')
const email = ref('')
const password = ref('')
const confirmPassword = ref('')

const errorMessage = ref('')
const successMessage = ref('')

const handleRegister = async () => {

    errorMessage.value = ''
    successMessage.value = ''

    // Validation
    if(
        !fullName.value ||
        !email.value ||
        !password.value ||
        !confirmPassword.value
    ){

        errorMessage.value =
            'All fields are required.'

        return
    }

    // Password match
    if(password.value !== confirmPassword.value){

        errorMessage.value =
            'Passwords do not match.'

        return
    }

    try{

        await axios.post(
            'http://127.0.0.1:5000/api/register',
            {
                full_name: fullName.value,
                email: email.value,
                password: password.value
            }
        )

        successMessage.value =
            'Registration successful. Redirecting to login...'

        // Redirect after 2 seconds
        setTimeout(() => {

            router.push('/login')

        }, 2000)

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

const goToLogin = () => {

    router.push('/login')
}

</script>

<style scoped>


.register-page{

    min-height: 100vh;

    background: linear-gradient(
        135deg,
        #E7E1D3,
        #D8D1C4
    );

    display: flex;

    justify-content: center;

    align-items: center;

    padding: 20px;
}

.register-card{

    width: 100%;

    max-width: 460px;

    background-color: white;

    padding: 35px;

    border-radius: 22px;

    box-shadow: -8px 0px 0px #3F5F4A;
}

.register-title{

    text-align: center;

    color: #1F3A2E;

    font-weight: 700;

    font-size: 3rem;

    margin-bottom: 8px;
}

.register-subtitle{

    text-align: center;

    color: #3F5F4A;

    margin-bottom: 28px;

    font-size: 1rem;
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

    padding: 10px 14px;
}

.custom-input:focus{

    border-color: #3F5F4A;

    box-shadow: 0 0 0 0.15rem rgba(63,95,74,0.25);
}

.register-btn{

    height: 50px;

    border-radius: 12px;

    background-color: #3F5F4A;

    border: none;

    color: white;

    font-weight: 600;

    transition: 0.3s;
}

.register-btn:hover{

    background-color: #1F3A2E;
}

.login-btn{

    height: 50px;

    border-radius: 12px;

    background-color: #D6C6BA;

    border: none;

    color: #1F3A2E;

    font-weight: 600;

    transition: 0.3s;
}

.login-btn:hover{

    background-color: #C5B2A4;
}

.alert{

    border-radius: 12px;

    font-size: 0.95rem;
}

/* Responsive */

@media(max-width: 576px){

    .register-card{

        padding: 28px;
    }

    .register-title{

        font-size: 2.3rem;
    }
}


</style>

