/**
 * Application Configuration
 */

// API Base URL
// In development, this should point to your local backend
// In production, configure via environment variables
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000';
