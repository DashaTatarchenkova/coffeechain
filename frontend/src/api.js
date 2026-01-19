// frontend/src/api.js
import axios from 'axios';
import {useState, useEffect} from 'react';

const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://127.0.0.1:8000/api/', // твои эндпоинты
});

console.log(`Мы получили IP бэка: ${process.env.REACT_APP_API_URL || 'http://127.0.0.1:8000/api/'}`);

// Добавляем access token к каждому запросу
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Интерцептор для 401: пробуем обновить токен
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      const refresh = localStorage.getItem('refresh_token');
      if (refresh) {
        try {
          const response = await axios.post('/users/token/refresh/', { refresh });
          localStorage.setItem('access_token', response.data.access);
          originalRequest.headers.Authorization = `Bearer ${response.data.access}`;
          return api(originalRequest);
        } catch (err) {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
          window.location.href = '/';
        }
      }
    }
    return Promise.reject(error);
  }
);

export default api;

export const useApi = (url, method='get', send_data=null, send_params=null) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);


  useEffect(() => {
    let isMounted = true;
    setLoading(true);
    setError(null);
    // console.log(url, method, send_data, send_params);
    // console.log(data);
    if (url)
      api({url, method: method, data: send_data, params: send_params})
        .then((response) => {
          if (isMounted) setData(response.data)
        })
        .catch((err) => {
          if (isMounted) setError(err);
        })
        .finally(() => {
          if (isMounted) setLoading(false);
        })
    
    return () => {isMounted = false};
  }, [url])

  return {data, loading, error};
};

