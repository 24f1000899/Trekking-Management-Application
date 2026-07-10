<template>

    <div class="dashboard-layout">

        <UserSidebar />

        <main class="main-content">

            <h1 class="page-title">
                My Bookings
            </h1>

            <p class="subtitle">
                Track all your trek bookings
            </p>


            <div class="export-section">

    <button
        class="export-btn"
        @click="exportHistory"
        :disabled="exporting"
    >

        {{ exporting ? "Preparing CSV..." : "Export Booking History" }}

    </button>

    <button
    v-if="downloadFile"
    class="download-btn"
    @click="downloadCSV"
>
    Download CSV
</button>

</div>

            <div
                v-if="bookings.length"
                class="bookings-container"
            >

                <div
                    v-for="booking in bookings"
                    :key="booking.booking_id"
                    class="booking-card"
                >

                    <h2 class="trek-title">
                        {{ booking.trek_name }}
                    </h2>

                    <p class="location">
                        📍 {{ booking.location }}
                    </p>

                    <p class="description">
                        {{ booking.description }}
                    </p>

                    <div class="info-grid">

                        <div class="info-box">
                            <strong>Booking ID:</strong>
                            {{ booking.booking_id }}
                        </div>

                        <div class="info-box">
                            <strong>Booking Status:</strong>
                            {{ booking.booking_status }}
                        </div>

                        <div class="info-box">
                            <strong>Payment Status:</strong>
                            {{ booking.payment_status }}
                        </div>

                        <div class="info-box">
                            <strong>Trek Status:</strong>
                            {{ booking.trek_status }}
                        </div>

                        <div class="info-box">
                            <strong>Participants:</strong>
                            {{ booking.participants_count }}
                        </div>

                        <div class="info-box">
                            <strong>Booking Date:</strong>
                            {{ booking.booking_date }}
                        </div>

                        <div class="info-box">
                            <strong>Difficulty:</strong>
                            {{ booking.difficulty }}
                        </div>

                        <div class="info-box">
                            <strong>Duration:</strong>
                            {{ booking.duration_days }} Days
                        </div>

                        <div class="info-box">
                            <strong>Price:</strong>
                            ₹ {{ booking.price }}
                        </div>

                        <div class="info-box">
                            <strong>Available Slots:</strong>
                            {{ booking.available_slots }}
                        </div>

                        <div class="info-box">
                            <strong>Booked Slots:</strong>
                            {{ booking.booked_slots }}
                        </div>

                        <div class="info-box">
                            <strong>Start Date:</strong>
                            {{ booking.start_date }}
                        </div>

                        <div class="info-box">
                            <strong>End Date:</strong>
                            {{ booking.end_date }}
                        </div>

                        <div class="info-box">
                            <strong>Assigned Staff:</strong>
                            {{ booking.assigned_staff }}
                        </div>

                    </div>

                    <button
    v-if="booking.booking_status === 'BOOKED'"
    class="cancel-btn"
    @click="cancelBooking(booking.booking_id)"
>
    Cancel Booking
</button>

<div
    v-else
    class="cancelled-box"
>
    Booking Cancelled
</div>

                </div>

            </div>

            <div
                v-else
                class="empty-card"
            >
                No bookings found.
            </div>

        </main>

    </div>

</template>

<script setup>

import { ref, onMounted } from 'vue'
import axios from 'axios'

import UserSidebar from '@/components/UserSidebar.vue'

const token = localStorage.getItem(
    'auth_token'
)

const bookings = ref([])


// ======================
// EXPORT CSV
// ======================

const exporting = ref(false)

const taskId = ref(null)

const downloadFile = ref(null)


// ======================
// FETCH BOOKINGS
// ======================

const fetchBookings = async () => {

    try{

        const response = await axios.get(

            'http://127.0.0.1:5000/api/my-bookings',

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        bookings.value = response.data
    }

    catch(error){

        console.log(error)
    }
}


// ======================
// CANCEL BOOKING
// ======================

const cancelBooking = async (bookingId) => {

    const confirmCancel = confirm(
        'Cancel this booking?'
    )

    if(!confirmCancel){
        return
    }

    try{

        await axios.delete(

            `http://127.0.0.1:5000/api/bookings/${bookingId}`,

            {
                headers:{
                    'Authentication-Token': token
                }
            }
        )

        alert(
            'Booking cancelled successfully'
        )

        fetchBookings()
    }

    catch(error){

        console.log(error)

        alert(
            'Failed to cancel booking'
        )
    }
}




// ======================
// EXPORT BOOKING HISTORY
// ======================

const exportHistory = async () => {

    exporting.value = true

    downloadFile.value = null

    try{

        const response = await axios.post(

            "http://127.0.0.1:5000/api/user/export-history",

            {},

            {

                headers:{

                    "Authentication-Token": token

                }

            }

        )

        taskId.value = response.data.task_id

        checkExportStatus()

    }

    catch(error){

        console.log(error)

        exporting.value = false

        alert("Failed to start export.")

    }

}



// ======================
// CHECK TASK STATUS
// ======================

const checkExportStatus = () => {

    const interval = setInterval(

        async()=>{

            const response = await axios.get(

                `http://127.0.0.1:5000/api/user/export-status/${taskId.value}`,

                {

                    headers:{

                        "Authentication-Token": token

                    }

                }

            )

            if(response.data.state==="SUCCESS"){

                clearInterval(interval)

                exporting.value=false

                downloadFile.value=response.data.filename

            }

        },

        2000

    )

}

// ======================



const downloadCSV = async () => {

    try {

        const response = await axios.get(

            `http://127.0.0.1:5000/api/user/download/${downloadFile.value}`,

            {

                headers: {

                    "Authentication-Token": token

                },

                responseType: "blob"

            }

        )

        const url = window.URL.createObjectURL(

            new Blob([response.data])

        )

        const link = document.createElement("a")

        link.href = url

        link.download = downloadFile.value

        document.body.appendChild(link)

        link.click()

        link.remove()

        window.URL.revokeObjectURL(url)

    }

    catch(error){

        console.log(error)

        alert("Download failed.")

    }

}

onMounted(() => {

    fetchBookings()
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

    font-size:56px;

    font-weight:700;

    margin-bottom:10px;
}

.subtitle{

    color:#45604D;

    margin-bottom:35px;

    font-size:1.2rem;
}

.bookings-container{

    display:flex;

    flex-direction:column;

    gap:25px;
}

.booking-card{

    background:white;

    padding:30px;

    border-radius:22px;

    box-shadow:
    0 4px 12px rgba(0,0,0,.08);
}

.trek-title{

    color:#173528;

    font-size:2.3rem;

    font-weight:700;

    margin-bottom:8px;
}

.location{

    color:#45604D;

    margin-bottom:15px;

    font-size:1.15rem;
}

.description{

    margin-bottom:20px;

    color:#333;

    line-height:1.6;
}

.info-grid{

    display:grid;

    grid-template-columns:
    repeat(auto-fit,minmax(250px,1fr));

    gap:15px;

    margin-bottom:25px;
}

.info-box{

    background:#F5F5F5;

    padding:18px;

    border-radius:12px;

    color:#222;

    line-height:1.5;
}

.cancel-btn{

    width:100%;

    border:none;

    padding:16px;

    border-radius:12px;

    background:#A12B2B;

    color:white;

    font-weight:700;

    font-size:1rem;

    cursor:pointer;
}

.cancel-btn:hover{

    opacity:.9;
}

.empty-card{

    background:white;

    padding:35px;

    border-radius:18px;

    text-align:center;

    font-size:1.1rem;
}





/* ==========================
   EXPORT SECTION
========================== */

.export-section{

    display:flex;

    gap:20px;

    margin-bottom:35px;

    align-items:center;

}

.export-btn{

    background:#173528;

    color:white;

    border:none;

    padding:14px 24px;

    border-radius:12px;

    font-weight:700;

    cursor:pointer;

    transition:.25s;

}

.export-btn:hover{

    background:#224A38;

}

.export-btn:disabled{

    opacity:.6;

    cursor:not-allowed;

}

.download-btn{

    background:#2F7D32;

    color:white;

    padding:14px 24px;

    border-radius:12px;

    text-decoration:none;

    font-weight:700;

    transition:.25s;

}

.download-btn:hover{

    background:#256628;

}




.cancelled-box{

    width:100%;

    padding:16px;

    border-radius:12px;

    background:#BDBDBD;

    color:white;

    text-align:center;

    font-weight:700;

    font-size:1rem;

}

</style>