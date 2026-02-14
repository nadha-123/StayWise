const API_BASE_URL = 'http://localhost:5000/api';

class APIClient {
    constructor() {
        this.token = localStorage.getItem('token');
    }

    getAuthHeaders() {
        return {
            'Content-Type': 'application/json',
            ...(this.token && { 'Authorization': `Bearer ${this.token}` })
        };
    }

    async register(name, email, password, role, contact) {
        const response = await fetch(`${API_BASE_URL}/auth/register`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name, email, password, role, contact })
        });
        const data = await response.json();
        if (response.ok) {
            this.token = data.token;
            localStorage.setItem('token', data.token);
            localStorage.setItem('user', JSON.stringify(data.user));
        }
        return { ok: response.ok, data };
    }

    async login(email, password) {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, password })
        });
        const data = await response.json();
        if (response.ok) {
            this.token = data.token;
            localStorage.setItem('token', data.token);
            localStorage.setItem('user', JSON.stringify(data.user));
        }
        return { ok: response.ok, data };
    }

    logout() {
        this.token = null;
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = 'index.html';
    }

    async verifyToken() {
        if (!this.token) return { ok: false };
        const response = await fetch(`${API_BASE_URL}/auth/verify`, {
            headers: this.getAuthHeaders()
        });
        return { ok: response.ok, data: await response.json() };
    }

    async createListing(listingData) {
        const response = await fetch(`${API_BASE_URL}/listings`, {
            method: 'POST',
            headers: this.getAuthHeaders(),
            body: JSON.stringify(listingData)
        });
        return { ok: response.ok, data: await response.json() };
    }

    async getListings(filters = {}) {
        const params = new URLSearchParams(filters);
        const response = await fetch(`${API_BASE_URL}/listings?${params}`);
        return { ok: response.ok, data: await response.json() };
    }

    async getListing(id) {
        const response = await fetch(`${API_BASE_URL}/listings/${id}`);
        return { ok: response.ok, data: await response.json() };
    }

    async getMyListings() {
        const response = await fetch(`${API_BASE_URL}/my-listings`, {
            headers: this.getAuthHeaders()
        });
        return { ok: response.ok, data: await response.json() };
    }

    async updateListing(id, listingData) {
        const response = await fetch(`${API_BASE_URL}/listings/${id}`, {
            method: 'PUT',
            headers: this.getAuthHeaders(),
            body: JSON.stringify(listingData)
        });
        return { ok: response.ok, data: await response.json() };
    }

    async deleteListing(id) {
        const response = await fetch(`${API_BASE_URL}/listings/${id}`, {
            method: 'DELETE',
            headers: this.getAuthHeaders()
        });
        return { ok: response.ok, data: await response.json() };
    }

    getCurrentUser() {
        const user = localStorage.getItem('user');
        return user ? JSON.parse(user) : null;
    }

    isAuthenticated() {
        return !!this.token && !!this.getCurrentUser();
    }
}

const api = new APIClient();
