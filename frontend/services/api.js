import axios from 'axios';

// Schimbă cu IP-ul tău local când testezi pe telefon
const API_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadAnalysis = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await api.post('/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });
  
  return response.data;
};

export const getAnalyses = async () => {
  const response = await api.get('/analyses');
  return response.data;
};

export const predictDisease = async (analysisData) => {
  const response = await api.post('/predict', analysisData);
  return response.data;
};

export const comparePrices = async (analysisType) => {
  const response = await api.get('/prices', {
    params: { analysis_type: analysisType }
  });
  return response.data;
};

export default api;
