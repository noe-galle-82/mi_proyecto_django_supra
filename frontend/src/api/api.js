import axios from 'axios';

const apiClient = axios.create({
    baseURL: 'http://localhost:8000/productos',
    timeout: 10000,
    headers: {
        'Content-Type': 'application/json',
    },
}); 

export const getProductos = async () => {
    const response = await apiClient.get('/');
    return response.data;
}