import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

import { AuthProvider } from './context/AuthContext';
import { FavoritesProvider } from './context/FavoritesContext';
import { CartProvider } from './context/CartContext';

import LandingPage from './pages/LandingPage';
import AdminDashboard from './pages/admin/Dashboard';
import ClientDashboard from './pages/client/Dashboard';
import ProtectedRoute from './components/ProtectedRoute';

import LoginModal from './components/auth/LoginModal';
import ForgotPasswordModal from './components/auth/ForgotPasswordModal';

import './styles/global.css';
import { ShopProvider } from './context/ShopContext';

const theme = createTheme({
  palette: {
    primary: {
      main: '#E29542',
      dark: '#915F25',
    },
    background: {
      default: '#F8F7F7',
      paper: '#FFFFFF',
    },
  },
  typography: {
    fontFamily: '"Helvetica", sans-serif',
    h4: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
    },
  },
});

const queryClient = new QueryClient();

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <ThemeProvider theme={theme}>
        <CssBaseline />
        <AuthProvider>
          <FavoritesProvider>
            <CartProvider>
              <ShopProvider>
                <Router>
                  <Routes>
                    <Route path="/" element={<LandingPage />} />

                    <Route
                      path="/admin/*"
                      element={
                        <ProtectedRoute allowedRoles={['admin']}>
                          <AdminDashboard />
                        </ProtectedRoute>
                      }
                    />

                    <Route
                      path="/client/*"
                      element={
                        <ProtectedRoute allowedRoles={['client']}>
                          <ClientDashboard />
                        </ProtectedRoute>
                      }
                    />

                    <Route path="*" element={<Navigate to="/" replace />} />
                  </Routes>

                  {/* Модальные окна авторизации */}
                  <LoginModal />
                  <ForgotPasswordModal />

                </Router>
              </ShopProvider>
            </CartProvider>
          </FavoritesProvider>
        </AuthProvider>
      </ThemeProvider>
    </QueryClientProvider>
  );
}

export default App;
