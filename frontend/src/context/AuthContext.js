import React, { createContext, useState, useContext, useEffect } from 'react';
import { jwtDecode } from 'jwt-decode';
import api from '../api';

const AuthContext = createContext({});
export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [authModal, setAuthModal] = useState(null); // 'login', 'register', null

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    const userData = localStorage.getItem('user_data'); // будем хранить full user
    if (token && userData) {
      try {
        const decoded = jwtDecode(token);
        const parsedUser = JSON.parse(userData);
        setUser(parsedUser);
      } catch (error) {
        console.error('Invalid token or user data:', error);
        localStorage.removeItem('access_token');
        localStorage.removeItem('user_data');
      }
    }
    setLoading(false);
  }, []);

  const login = async (username, password) => {
    try {
      const response = await api.post('users/login/', { username, password });
      const { access, refresh, user: userObj } = response.data;

      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      localStorage.setItem('user_data', JSON.stringify(userObj)); // сохраняем полные данные

      setUser(userObj);
      setAuthModal(null);

      return { success: true, role: userObj.user_type };
    } catch (error) {
      console.error('Login error:', error);
      return { success: false, message: error.response?.data?.message || 'Ошибка авторизации' };
    }
  };

  const register = async (userData) => {
    try {
      const response = await api.post('users/register/', { ...userData, user_type: 'client' });
      const { access, refresh, user: newUser } = response.data;

      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      localStorage.setItem('user_data', JSON.stringify(newUser));

      setUser(newUser);
      setAuthModal(null);

      return { success: true };
    } catch (error) {
      console.error('Registration error:', error);
      return { success: false, message: error.response?.data?.message || 'Ошибка регистрации' };
    }
  };

  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user_data');
    setUser(null);
    window.location.href = '/';
  };

  const resetPassword = async (email) => {
    try {
      // ЗАМЕНИ на реальный API
      await new Promise((res) => setTimeout(res, 1000));
  
      return { success: true };
    } catch (e) {
      return { success: false, message: 'Не удалось отправить письмо' };
    }
  };
  
  const openForgotPasswordModal = () => setAuthModal('forgot-password');
  const openLoginModal = () => setAuthModal('login');
  const openRegisterModal = () => setAuthModal('register');
  const closeAuthModal = () => setAuthModal(null);

  const value = {
    user,
    loading,
    authModal,
  
    login,
    register,
    logout,
    resetPassword,
  
    openLoginModal,
    openRegisterModal,
    openForgotPasswordModal,
    closeAuthModal,
  
    isAuthenticated: !!user,
    isAdmin: user?.user_type === 'admin',
    isClient: user?.user_type === 'client',
  };
  

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};
