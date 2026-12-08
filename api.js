// Petzy API Client
// This file provides functions to interact with the Flask backend

// Try to detect if backend is running on localhost or 127.0.0.1
const API_BASE_URL = 'http://127.0.0.1:5000/api';

// Helper function to get auth token
function getAuthToken() {
    return localStorage.getItem('authToken');
}

// Helper function to set auth token
function setAuthToken(token) {
    localStorage.setItem('authToken', token);
}

// Helper function to remove auth token
function removeAuthToken() {
    localStorage.removeItem('authToken');
}

// Helper function to make API requests
async function apiRequest(endpoint, options = {}) {
    const token = getAuthToken();
    
    const config = {
        headers: {
            'Content-Type': 'application/json',
            ...(token && { 'Authorization': `Bearer ${token}` }),
            ...options.headers
        },
        ...options
    };

    try {
        const response = await fetch(`${API_BASE_URL}${endpoint}`, config);
        const data = await response.json();
        
        if (!response.ok) {
            throw new Error(data.message || 'API request failed');
        }
        
        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ==================== AUTH API ====================

const AuthAPI = {
    async register(name, email, password) {
        const data = await apiRequest('/auth/register', {
            method: 'POST',
            body: JSON.stringify({ name, email, password })
        });
        
        if (data.token) {
            setAuthToken(data.token);
        }
        
        return data;
    },

    async login(email, password) {
        const data = await apiRequest('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, password })
        });
        
        if (data.token) {
            setAuthToken(data.token);
        }
        
        return data;
    },

    logout() {
        removeAuthToken();
        localStorage.removeItem('loggedIn');
    },

    isAuthenticated() {
        return !!getAuthToken();
    },

    async forgotPassword(email) {
        return await apiRequest('/auth/forgot-password', {
            method: 'POST',
            body: JSON.stringify({ email })
        });
    },

    async resetPassword(token, new_password) {
        return await apiRequest('/auth/reset-password', {
            method: 'POST',
            body: JSON.stringify({ token, new_password })
        });
    }
};

// ==================== PETS API ====================

const PetsAPI = {
    async getAll() {
        return await apiRequest('/pets', { method: 'GET' });
    },

    async getMyPets() {
        return await apiRequest('/pets/user/mine', { method: 'GET' });
    },

    async getById(petId) {
        return await apiRequest(`/pets/${petId}`, { method: 'GET' });
    },

    async create(petData) {
        return await apiRequest('/pets', {
            method: 'POST',
            body: JSON.stringify(petData)
        });
    },

    async update(petId, petData) {
        return await apiRequest(`/pets/${petId}`, {
            method: 'PUT',
            body: JSON.stringify(petData)
        });
    },

    async delete(petId) {
        return await apiRequest(`/pets/${petId}`, { method: 'DELETE' });
    }
};

// ==================== BOOKINGS API ====================

const BookingsAPI = {
    async create(bookingData) {
        return await apiRequest('/bookings', {
            method: 'POST',
            body: JSON.stringify(bookingData)
        });
    },

    async getMyBookings() {
        return await apiRequest('/bookings', {
            method: 'GET'
        });
    },

    async cancel(bookingId) {
        return await apiRequest(`/bookings/${bookingId}`, {
            method: 'DELETE'
        });
    }
};

// ==================== NEWSLETTER API ====================

const NewsletterAPI = {
    async subscribe(email) {
        return await apiRequest('/newsletter/subscribe', {
            method: 'POST',
            body: JSON.stringify({ email })
        });
    }
};

// ==================== CONTACT API ====================

const ContactAPI = {
    async submit(contactData) {
        return await apiRequest('/contact', {
            method: 'POST',
            body: JSON.stringify(contactData)
        });
    }
};

// ==================== ADOPTION API ====================

const AdoptionAPI = {
    async request(petId, message) {
        return await apiRequest('/adoptions', {
            method: 'POST',
            body: JSON.stringify({ pet_id: petId, message })
        });
    },

    async getMine() {
        return await apiRequest('/adoptions/mine', { method: 'GET' });
    }
};

// ==================== ADMIN API ====================

const AdminAPI = {
    async getAllBookings() {
        return await apiRequest('/admin/bookings', { method: 'GET' });
    },
    async updateBookingStatus(bookingId, status) {
        return await apiRequest(`/admin/bookings/${bookingId}/status`, {
            method: 'PUT',
            body: JSON.stringify({ status })
        });
    },
    async getAllContacts() {
        return await apiRequest('/admin/contacts', { method: 'GET' });
    },
    async deleteContact(contactId) {
        return await apiRequest(`/admin/contacts/${contactId}`, { method: 'DELETE' });
    },
    async updateContactStatus(contactId, status) {
        return await apiRequest(`/admin/contacts/${contactId}/status`, {
            method: 'PUT',
            body: JSON.stringify({ status })
        });
    },
    async getAllAdoptions() {
        return await apiRequest('/admin/adoptions', { method: 'GET' });
    },
    async updateAdoptionStatus(adoptionId, status) {
        return await apiRequest(`/admin/adoptions/${adoptionId}`, {
            method: 'PUT',
            body: JSON.stringify({ status })
        });
    },
    async getAllNewsletters() {
        return await apiRequest('/admin/newsletters', { method: 'GET' });
    },
    async deleteNewsletter(newsletterId) {
        return await apiRequest(`/admin/newsletters/${newsletterId}`, { method: 'DELETE' });
    }
};

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        AuthAPI,
        PetsAPI,
        BookingsAPI,
        NewsletterAPI,
        ContactAPI,
        AdminAPI
    };
}
