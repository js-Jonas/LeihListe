<template>
    <v-row class="mt-4" justify="center">
        <v-col cols="12" sm="6" md="4" lg="4">
            <h1 class="text-center">Lendify</h1>
            <h2 class="text-center mt-8">Registrieren</h2>
            <v-form id="registerForm" v-model="registerFormValid" class="mt-6" @submit.prevent="submitRegister">
                <v-text-field v-model="registerForm.name" :rules="nameRules" label="Name" type="text" autocomplete="name" required>
                </v-text-field>
                <v-text-field v-model="registerForm.email" :rules="emailRules" label="E-Mail"
                    placeholder="Example@studi.com" type="email" autocomplete="email" required>
                </v-text-field>
                <v-text-field v-model="registerForm.password" :rules="passwordRules" label="Passwort"
                    placeholder="Passwort" type="password" autocomplete="new-password" required>
                </v-text-field>
                <v-text-field v-model="registerForm.passwordRepeat" :rules="passwordRepeatRules" label="Passwort wiederholen"
                    placeholder="Passwort" type="password" autocomplete="new-password" required>
                </v-text-field>
            </v-form>

            <div class="text-center mt-2">
                <router-link to="/login">Login</router-link>
            </div>

            <v-btn block color="primary" variant="elevated" class="mt-8" form="registerForm" type="submit"
                :loading="loading">
                Registrieren
            </v-btn>
        </v-col>
    </v-row>

    <v-snackbar v-model="showSnackbar" :color="snackbarColor" timeout="5000" location="bottom" variant="elevated">
        {{ snackbarMessage }}

        <template v-slot:actions>
            <v-btn variant="text" @click="showSnackbar = false">
                <v-icon>mdi-window-close</v-icon>
            </v-btn>
        </template>
    </v-snackbar>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api.ts'

const router = useRouter()

const showSnackbar = ref(false)
const snackbarMessage = ref('')
const snackbarColor = ref('success')

const loading = ref(false)
const registerFormValid = ref(false)
const registerForm = ref({
    name: '',
    email: '',
    password: '',
    passwordRepeat: ''
})

const nameRules = [
    (value: any) => {
        if (value) return true
        return 'Name erforderlich'
    }
]
const emailRules = [
    (value: any) => {
        if (value) return true
        return 'E-Mail erforderlich'
    },
    (value: any) => {
        if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)) return true
        return 'Bitte eine gültige E-Mail-Adresse eingeben.'
    },
]
const passwordRules = [
    (value: any) => {
        if (value) return true
        return 'Passwort erforderlich'
    },
    (value: any) => {
        if (value.length >= 8) return true
        return 'Mindestens 8 Zeichen'
    },
]
const passwordRepeatRules = [
    (value: any) => {
        if (value === registerForm.value.password) return true
        return 'Die Passwörter stimmen nicht überein'
    },
]
async function register(name: string, email: string, password: string) {
    await api.post('/api/auth/register',{
    email,
    password,
    customer_name: name,
    })
}

async function submitRegister() {
    if (!registerFormValid.value) return;

    if (registerForm.value.password !== registerForm.value.passwordRepeat){
        snackbarColor.value = 'error'
        snackbarMessage.value = 'Die Passwörter stimmen nicht überein'
        showSnackbar.value = true
        return
    }

    loading.value = true
    try {
        await register(registerForm.value.name, registerForm.value.email, registerForm.value.password)

        await router.push('/login')
    } catch (error: any) {
        snackbarColor.value = 'error'
        if (error.response?.status === 400) {
            snackbarMessage.value = " E-Mail ist bereits registriert "
        } else if (error.response?.status === 422) {
            snackbarMessage.value = " Bitte Eingaben prüfen"
        } else {
            snackbarMessage.value = " Fehler bei der Registrierung: " + error.message
        }
        console.error(snackbarMessage.value)
        showSnackbar.value = true
    }
    finally {
        loading.value = false
    }
}
</script>