import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth
export const register = (email, password) => api.post('/auth/register', { email, password });
export const login = (email, password) => api.post('/auth/login', { email, password });

// Plants
export const createPlant = (plantData) => api.post('/plants', plantData);
export const getPlants = () => api.get('/plants');
export const getPlant = (plantId) => api.get(`/plants/${plantId}`);

// Forecast
export const getForecast = (plantId) => api.get(`/forecast/${plantId}`);

// Schedule
export const generateSchedule = (plantId) => api.post(`/schedule/${plantId}`);
export const getScheduleHistory = (plantId) => api.get(`/schedule/${plantId}/history`);

// LLM
export const askLLM = (question, plantId) => api.post('/llm/ask', { question, plant_id: plantId });
export const generateReport = (plantId) => api.get(`/llm/report/${plantId}`);

export default api;
