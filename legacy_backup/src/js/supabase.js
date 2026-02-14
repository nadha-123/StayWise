import { SUPABASE_URL, SUPABASE_ANON_KEY } from './config.js';

// Check if Supabase SDK is loaded
if (typeof supabase === 'undefined') {
    console.error('Supabase SDK not loaded. Make sure to include the CDN script in your HTML.');
}

const client = supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY);

export default client;
