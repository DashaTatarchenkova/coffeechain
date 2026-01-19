#!/bin/bash

echo "Создание фронтенда с лендингом и системой авторизации..."

# Создаем папку frontend
mkdir -p frontend
cd frontend

echo "📁 Создаем структуру папок..."
mkdir -p public src/{components,pages,utils,services,context,styles} assets/{images,icons}

echo "📄 Создаем package.json..."
cat > package.json << 'EOF'
{
  "name": "ararat-coffee-frontend",
  "version": "1.0.0",
  "private": true,
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.14.0",
    "@mui/material": "^5.14.14",
    "@emotion/react": "^11.11.1",
    "@emotion/styled": "^11.11.0",
    "@mui/icons-material": "^5.14.14",
    "axios": "^1.6.2",
    "jwt-decode": "^4.0.0",
    "react-hook-form": "^7.47.0",
    "@hookform/resolvers": "^3.3.2",
    "yup": "^1.3.3",
    "framer-motion": "^10.16.5",
    "@tanstack/react-query": "^4.35.7"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test",
    "eject": "react-scripts eject"
  },
  "devDependencies": {
    "react-scripts": "5.0.1"
  },
  "browserslist": {
    "production": [
      ">0.2%",
      "not dead",
      "not op_mini all"
    ],
    "development": [
      "last 1 chrome version",
      "last 1 firefox version",
      "last 1 safari version"
    ]
  },
  "proxy": "http://backend:8000"
}
EOF

echo "Создаем index.html..."
cat > public/index.html << 'EOF'
<!DOCTYPE html>
<html lang="ru">
  <head>
    <meta charset="utf-8" />
    <link rel="icon" href="%PUBLIC_URL%/favicon.ico" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <meta name="theme-color" content="#000000" />
    <meta name="description" content="Арарат - сеть кофеен премиального качества" />
    <title>Арарат | Кофейни</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Helvetica&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://fonts.googleapis.com/icon?family=Material+Icons" />
  </head>
  <body>
    <noscript>You need to enable JavaScript to run this app.</noscript>
    <div id="root"></div>
  </body>
</html>
EOF

echo "Создаем глобальные стили..."
cat > src/styles/global.css << 'EOF'
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Helvetica&display=swap');

:root {
  --color-cream: #F8F7F7;
  --color-orange: #E29542;
  --color-dark: #0F0F0F;
  --color-brown: #915F25;
  --color-light-brown: #c19a6b;
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Helvetica', sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  background-color: var(--color-cream);
  color: var(--color-dark);
}

h1, h2, h3, h4, h5, h6 {
  font-family: 'Playfair Display', serif;
  font-weight: 700;
}

.playfair-display {
  font-family: 'Playfair Display', serif;
  font-weight: 700;
}

.helvetica {
  font-family: 'Helvetica', sans-serif;
}

.coffee-gradient {
  background: linear-gradient(135deg, var(--color-brown) 0%, var(--color-dark) 100%);
}

.bg-cream {
  background-color: var(--color-cream);
}

.bg-orange {
  background-color: var(--color-orange);
}

.text-orange {
  color: var(--color-orange);
}

.text-brown {
  color: var(--color-brown);
}

.border-brown {
  border-color: var(--color-brown);
}

.btn-primary {
  background-color: var(--color-orange) !important;
  color: white !important;
  font-family: 'Playfair Display', serif !important;
  font-weight: 700 !important;
  text-transform: none !important;
  padding: 12px 32px !important;
  border-radius: 4px !important;
  transition: all 0.3s ease !important;
}

.btn-primary:hover {
  background-color: var(--color-brown) !important;
  transform: translateY(-2px);
  box-shadow: 0 6px 12px rgba(226, 149, 66, 0.3);
}

.btn-secondary {
  background-color: transparent !important;
  color: var(--color-brown) !important;
  border: 2px solid var(--color-brown) !important;
  font-family: 'Playfair Display', serif !important;
  font-weight: 700 !important;
  text-transform: none !important;
  padding: 10px 30px !important;
  border-radius: 4px !important;
  transition: all 0.3s ease !important;
}

.btn-secondary:hover {
  background-color: var(--color-brown) !important;
  color: white !important;
  transform: translateY(-2px);
}

.section-padding {
  padding: 80px 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
}

.section-title {
  font-size: 2.5rem;
  text-align: center;
  margin-bottom: 3rem;
  color: var(--color-dark);
  position: relative;
}

.section-title::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 100px;
  height: 3px;
  background-color: var(--color-orange);
}

.card-hover {
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card-hover:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
}

/* Анимации */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.fade-in {
  animation: fadeIn 0.6s ease-out;
}

@keyframes slideInLeft {
  from {
    opacity: 0;
    transform: translateX(-30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.slide-in-left {
  animation: slideInLeft 0.6s ease-out;
}

@keyframes slideInRight {
  from {
    opacity: 0;
    transform: translateX(30px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.slide-in-right {
  animation: slideInRight 0.6s ease-out;
}

/* Адаптивность */
@media (max-width: 768px) {
  .section-title {
    font-size: 2rem;
  }
  
  .section-padding {
    padding: 60px 0;
  }
}

@media (max-width: 480px) {
  .section-title {
    font-size: 1.75rem;
  }
}
EOF

echo "Создаем App.js..."
cat > src/App.js << 'EOF'
import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { AuthProvider } from './context/AuthContext';

// Импорт страниц
import LandingPage from './pages/LandingPage';
import AdminDashboard from './pages/admin/Dashboard';
import ClientDashboard from './pages/client/Dashboard';
import ProtectedRoute from './components/ProtectedRoute';

// Импорт стилей
import './styles/global.css';

const theme = createTheme({
  palette: {
    primary: {
      main: '#E29542',
      light: '#F8F7F7',
      dark: '#915F25',
      contrastText: '#FFFFFF',
    },
    secondary: {
      main: '#915F25',
      light: '#c19a6b',
      dark: '#0F0F0F',
      contrastText: '#FFFFFF',
    },
    background: {
      default: '#F8F7F7',
      paper: '#FFFFFF',
    },
    text: {
      primary: '#0F0F0F',
      secondary: '#915F25',
    },
  },
  typography: {
    fontFamily: '"Helvetica", "Arial", sans-serif',
    h1: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
      fontSize: '3.5rem',
      lineHeight: 1.2,
    },
    h2: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
      fontSize: '2.75rem',
      lineHeight: 1.3,
    },
    h3: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
      fontSize: '2.25rem',
      lineHeight: 1.4,
    },
    h4: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
      fontSize: '1.75rem',
      lineHeight: 1.4,
    },
    h5: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
      fontSize: '1.5rem',
      lineHeight: 1.5,
    },
    h6: {
      fontFamily: '"Playfair Display", serif',
      fontWeight: 700,
      fontSize: '1.25rem',
      lineHeight: 1.5,
    },
    body1: {
      fontFamily: '"Helvetica", sans-serif',
      fontSize: '1rem',
      lineHeight: 1.6,
    },
    body2: {
      fontFamily: '"Helvetica", sans-serif',
      fontSize: '0.875rem',
      lineHeight: 1.6,
    },
  },
  shape: {
    borderRadius: 8,
  },
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          textTransform: 'none',
          fontFamily: '"Playfair Display", serif',
          fontWeight: 700,
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          borderRadius: 12,
          boxShadow: '0 4px 20px rgba(0, 0, 0, 0.08)',
        },
      },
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
          <Router>
            <Routes>
              <Route path="/" element={<LandingPage />} />
              
              {/* Администраторские маршруты */}
              <Route path="/admin/*" element={
                <ProtectedRoute allowedRoles={['admin']}>
                  <AdminDashboard />
                </ProtectedRoute>
              } />
              
              {/* Клиентские маршруты */}
              <Route path="/client/*" element={
                <ProtectedRoute allowedRoles={['client']}>
                  <ClientDashboard />
                </ProtectedRoute>
              } />
              
              <Route path="*" element={<Navigate to="/" replace />} />
            </Routes>
          </Router>
        </AuthProvider>
      </ThemeProvider>
    </QueryClientProvider>
  );
}

export default App;
EOF

echo "Создаем контекст авторизации..."
cat > src/context/AuthContext.js << 'EOF'
import React, { createContext, useState, useContext, useEffect } from 'react';
import axios from 'axios';
import { jwtDecode } from 'jwt-decode';

const AuthContext = createContext({});

export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [authModal, setAuthModal] = useState(null); // 'login', 'register', или null

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    if (token) {
      try {
        const decoded = jwtDecode(token);
        setUser(decoded);
      } catch (error) {
        console.error('Invalid token:', error);
        localStorage.removeItem('access_token');
      }
    }
    setLoading(false);
  }, []);

  const login = async (email, password) => {
    try {
      const response = await axios.post('/api/auth/login/', {
        email,
        password,
      });

      const { access, refresh, user: userData } = response.data;
      
      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      
      const decoded = jwtDecode(access);
      setUser(decoded);
      setAuthModal(null);
      
      return { success: true, role: decoded.role };
    } catch (error) {
      console.error('Login error:', error);
      return {
        success: false,
        message: error.response?.data?.message || 'Ошибка авторизации'
      };
    }
  };

  const register = async (userData) => {
    try {
      const response = await axios.post('/api/auth/register/', {
        ...userData,
        role: 'client', // Регистрация только для клиентов
      });

      const { access, refresh, user: newUser } = response.data;
      
      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      
      const decoded = jwtDecode(access);
      setUser(decoded);
      setAuthModal(null);
      
      return { success: true };
    } catch (error) {
      console.error('Registration error:', error);
      return {
        success: false,
        message: error.response?.data?.message || 'Ошибка регистрации'
      };
    }
  };

  const logout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    setUser(null);
    window.location.href = '/';
  };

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
    openLoginModal,
    openRegisterModal,
    closeAuthModal,
    isAuthenticated: !!user,
    isAdmin: user?.role === 'admin',
    isClient: user?.role === 'client',
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};
EOF

echo "Создаем компонент ProtectedRoute..."
cat > src/components/ProtectedRoute.js << 'EOF'
import React from 'react';
import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const ProtectedRoute = ({ children, allowedRoles }) => {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <div style={{
        display: 'flex',
        justifyContent: 'center',
        alignItems: 'center',
        minHeight: '100vh',
        backgroundColor: '#F8F7F7'
      }}>
        <div style={{ textAlign: 'center' }}>
          <div style={{
            width: '50px',
            height: '50px',
            border: '5px solid #E29542',
            borderTopColor: 'transparent',
            borderRadius: '50%',
            animation: 'spin 1s linear infinite',
            margin: '0 auto 20px'
          }}></div>
          <p style={{ color: '#915F25', fontFamily: 'Playfair Display' }}>Загрузка...</p>
        </div>
        <style>{`
          @keyframes spin {
            to { transform: rotate(360deg); }
          }
        `}</style>
      </div>
    );
  }

  if (!user) {
    return <Navigate to="/" replace />;
  }

  if (allowedRoles && !allowedRoles.includes(user.role)) {
    // Редирект в зависимости от роли
    if (user.role === 'admin') {
      return <Navigate to="/admin" replace />;
    } else if (user.role === 'client') {
      return <Navigate to="/client" replace />;
    }
    return <Navigate to="/" replace />;
  }

  return children;
};

export default ProtectedRoute;
EOF

echo "Создаем Landing Page..."
cat > src/pages/LandingPage.jsx << 'EOF'
import React, { useState } from 'react';
import {
  AppBar,
  Toolbar,
  Container,
  Box,
  Typography,
  Button,
  Grid,
  Card,
  CardContent,
  CardMedia,
  IconButton,
  Drawer,
  List,
  ListItem,
  ListItemText,
  useMediaQuery,
  useTheme,
  TextField,
  Modal,
  Fade,
  Backdrop,
  Divider,
  Chip,
  Stack,
  Link,
} from '@mui/material';
import {
  Menu as MenuIcon,
  Close as CloseIcon,
  Person as PersonIcon,
  ShoppingCart as CartIcon,
  Phone as PhoneIcon,
  Email as EmailIcon,
  LocationOn as LocationIcon,
  AccessTime as TimeIcon,
  Facebook as FacebookIcon,
  Instagram as InstagramIcon,
  Twitter as TwitterIcon,
  ArrowForward as ArrowForwardIcon,
  CheckCircle as CheckCircleIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useAuth } from '../context/AuthContext';
import LoginModal from '../components/auth/LoginModal';
import RegisterModal from '../components/auth/RegisterModal';
import Header from '../components/layout/Header';
import Footer from '../components/layout/Footer';

const LandingPage = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const { user, openLoginModal, openRegisterModal } = useAuth();
  const [mobileOpen, setMobileOpen] = useState(false);

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  // Данные для меню
  const coffeeMenu = [
    { name: 'Капучино «Гриц Кремль»', price: '1600 AMD', volume: '250 мл', description: 'Классический капучино с нежной пенкой' },
    { name: 'Эспрессо «Трифель»', price: '1600 AMD', volume: '150 мл', description: 'Насыщенный и крепкий эспрессо' },
    { name: 'Спецэтит «Сказка Востока»', price: '1800 AMD', volume: '200 мл', description: 'Авторский напиток с восточными специями' },
  ];

  const coffeeTypes = [
    { name: 'Арабска 100% Гватемала', description: 'С душманом вкусно' },
    { name: 'Арабска 70% Робуста 30% Бразилия и Индия', description: 'С творчим вкусом обувь' },
    { name: 'Арабска 100% Эфиопия', description: 'Особенное послевкусие' },
  ];

  const coffeeShops = [
    { address: 'Ереван, ул. Давида Анахита, д.4', phone: '+374 99 99-99-99', hours: '08:00 - 23:00' },
    { address: 'Ереван, ул. Ереванская Кочара, д.19', phone: '+374 99 99-99-99', hours: '08:00 - 23:00' },
  ];

  const features = [
    {
      title: 'Авторские рецепты',
      description: 'Каждый месяц наша кофейня предлагает уникальные и оригинальные напитки, создавая новые сочетания вкусов.',
      icon: '☕',
    },
    {
      title: 'Надежные закупки',
      description: 'Мы работаем только с профессиональными поставщиками, которые гарантируют высокое качество и регулярные поставки.',
      icon: '✓',
    },
    {
      title: 'День Арарат',
      description: 'Каждый 15-й день месяца мы отправляем кофе на проверку качества, обеспечивая точность распределения запасов.',
      icon: '📅',
    },
  ];

  return (
    <Box sx={{ minHeight: '100vh', backgroundColor: '#F8F7F7' }}>
      <Header />
      
      {/* Hero Section */}
      <Box
        sx={{
          background: 'linear-gradient(rgba(15, 15, 15, 0.9), rgba(15, 15, 15, 0.8)), url(https://source.unsplash.com/random/1920x1080/?coffee,mountains)',
          backgroundSize: 'cover',
          backgroundPosition: 'center',
          color: '#F8F7F7',
          py: { xs: 10, md: 15 },
          position: 'relative',
          overflow: 'hidden',
        }}
      >
        <Container maxWidth="lg">
          <motion.div
            initial={{ opacity: 0, y: 50 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
          >
            <Typography
              variant="h1"
              sx={{
                fontSize: { xs: '2.5rem', md: '4rem' },
                fontWeight: 700,
                mb: 2,
                textAlign: 'center',
                color: '#E29542',
              }}
            >
              Заряжен энергией.
            </Typography>
            <Typography
              variant="h1"
              sx={{
                fontSize: { xs: '2.5rem', md: '4rem' },
                fontWeight: 700,
                mb: 4,
                textAlign: 'center',
                color: '#F8F7F7',
              }}
            >
              Вдохновлен Араратом
            </Typography>
            
            <Typography
              variant="h6"
              sx={{
                maxWidth: '800px',
                mx: 'auto',
                mb: 6,
                textAlign: 'center',
                lineHeight: 1.8,
                color: 'rgba(248, 247, 247, 0.9)',
                fontFamily: 'Helvetica',
              }}
            >
              Посетите кофейни «Арарат», где можно попробовать насыщенный вкус кофе благодаря особой технологии обжарки кофейных зерен, вдохновленной самими горами.
            </Typography>
            
            <Box sx={{ textAlign: 'center', mt: 6 }}>
              <Button
                variant="contained"
                size="large"
                sx={{
                  py: 2,
                  px: 6,
                  fontSize: '1.1rem',
                  backgroundColor: '#E29542',
                  '&:hover': {
                    backgroundColor: '#915F25',
                  },
                }}
                endIcon={<ArrowForwardIcon />}
              >
                Заказать онлайн
              </Button>
            </Box>
          </motion.div>
        </Container>
      </Box>

      {/* Features Section */}
      <Container maxWidth="lg" sx={{ py: 10 }}>
        <Typography
          variant="h2"
          sx={{
            textAlign: 'center',
            mb: 6,
            color: '#0F0F0F',
            fontFamily: 'Playfair Display',
          }}
        >
          Почему выбирают нас?
        </Typography>
        
        <Grid container spacing={4}>
          {features.map((feature, index) => (
            <Grid item xs={12} md={4} key={index}>
              <motion.div
                initial={{ opacity: 0, y: 30 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: index * 0.2 }}
              >
                <Card
                  sx={{
                    height: '100%',
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    textAlign: 'center',
                    p: 4,
                    backgroundColor: '#FFFFFF',
                    borderRadius: 3,
                    border: '1px solid rgba(226, 149, 66, 0.1)',
                    transition: 'all 0.3s ease',
                    '&:hover': {
                      transform: 'translateY(-8px)',
                      boxShadow: '0 20px 40px rgba(226, 149, 66, 0.15)',
                      borderColor: 'rgba(226, 149, 66, 0.3)',
                    },
                  }}
                >
                  <Box
                    sx={{
                      width: 80,
                      height: 80,
                      borderRadius: '50%',
                      backgroundColor: 'rgba(226, 149, 66, 0.1)',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      mb: 3,
                      fontSize: '2.5rem',
                    }}
                  >
                    {feature.icon}
                  </Box>
                  
                  <Typography
                    variant="h5"
                    sx={{
                      mb: 2,
                      color: '#0F0F0F',
                      fontFamily: 'Playfair Display',
                    }}
                  >
                    {feature.title}
                  </Typography>
                  
                  <Typography
                    sx={{
                      color: '#666',
                      lineHeight: 1.7,
                      fontFamily: 'Helvetica',
                    }}
                  >
                    {feature.description}
                  </Typography>
                </Card>
              </motion.div>
            </Grid>
          ))}
        </Grid>
      </Container>

      {/* Coffee Menu Section */}
      <Box sx={{ backgroundColor: '#FFFFFF', py: 10 }}>
        <Container maxWidth="lg">
          <Typography
            variant="h2"
            sx={{
              textAlign: 'center',
              mb: 2,
              color: '#0F0F0F',
              fontFamily: 'Playfair Display',
            }}
          >
            Наше меню
          </Typography>
          
          <Typography
            variant="h6"
            sx={{
              textAlign: 'center',
              mb: 6,
              color: '#915F25',
              fontFamily: 'Helvetica',
            }}
          >
            Популярные напитки
          </Typography>
          
          <Grid container spacing={4}>
            {coffeeMenu.map((item, index) => (
              <Grid item xs={12} md={4} key={index}>
                <motion.div
                  initial={{ opacity: 0, scale: 0.9 }}
                  animate={{ opacity: 1, scale: 1 }}
                  transition={{ duration: 0.6, delay: index * 0.1 }}
                >
                  <Card
                    sx={{
                      height: '100%',
                      display: 'flex',
                      flexDirection: 'column',
                      p: 3,
                      backgroundColor: '#F8F7F7',
                      borderRadius: 3,
                      border: '2px solid #E29542',
                    }}
                  >
                    <Box sx={{ flexGrow: 1 }}>
                      <Typography
                        variant="h5"
                        sx={{
                          mb: 1,
                          color: '#0F0F0F',
                          fontFamily: 'Playfair Display',
                        }}
                      >
                        {item.name}
                      </Typography>
                      
                      <Typography
                        sx={{
                          mb: 2,
                          color: '#915F25',
                          fontFamily: 'Helvetica',
                          fontSize: '0.9rem',
                        }}
                      >
                        {item.description}
                      </Typography>
                    </Box>
                    
                    <Box
                      sx={{
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'center',
                        mt: 2,
                        pt: 2,
                        borderTop: '1px solid rgba(145, 95, 37, 0.2)',
                      }}
                    >
                      <Typography
                        sx={{
                          fontWeight: 'bold',
                          color: '#E29542',
                          fontSize: '1.2rem',
                        }}
                      >
                        {item.price}
                      </Typography>
                      
                      <Chip
                        label={item.volume}
                        sx={{
                          backgroundColor: 'rgba(226, 149, 66, 0.1)',
                          color: '#915F25',
                          fontFamily: 'Helvetica',
                        }}
                      />
                    </Box>
                  </Card>
                </motion.div>
              </Grid>
            ))}
          </Grid>
          
          <Box sx={{ textAlign: 'center', mt: 6 }}>
            <Button
              variant="outlined"
              size="large"
              sx={{
                py: 1.5,
                px: 4,
                borderColor: '#915F25',
                color: '#915F25',
                '&:hover': {
                  borderColor: '#E29542',
                  backgroundColor: 'rgba(226, 149, 66, 0.1)',
                },
              }}
            >
              Посмотреть все меню
            </Button>
          </Box>
        </Container>
      </Box>

      {/* Coffee Types Section */}
      <Container maxWidth="lg" sx={{ py: 10 }}>
        <Typography
          variant="h2"
          sx={{
            textAlign: 'center',
            mb: 6,
            color: '#0F0F0F',
            fontFamily: 'Playfair Display',
          }}
        >
          Наши сорта кофе
        </Typography>
        
        <Grid container spacing={3}>
          {coffeeTypes.map((type, index) => (
            <Grid item xs={12} key={index}>
              <motion.div
                initial={{ opacity: 0, x: -30 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6, delay: index * 0.2 }}
              >
                <Card
                  sx={{
                    p: 4,
                    backgroundColor: index % 2 === 0 ? '#FFFFFF' : '#F8F7F7',
                    borderRadius: 3,
                    border: '1px solid rgba(145, 95, 37, 0.1)',
                  }}
                >
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 3 }}>
                    <Box
                      sx={{
                        width: 60,
                        height: 60,
                        borderRadius: '50%',
                        backgroundColor: 'rgba(226, 149, 66, 0.1)',
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                        flexShrink: 0,
                      }}
                    >
                      <Typography
                        sx={{
                          fontSize: '2rem',
                          color: '#E29542',
                          fontFamily: 'Playfair Display',
                        }}
                      >
                        ☕
                      </Typography>
                    </Box>
                    
                    <Box sx={{ flexGrow: 1 }}>
                      <Typography
                        variant="h5"
                        sx={{
                          mb: 1,
                          color: '#0F0F0F',
                          fontFamily: 'Playfair Display',
                        }}
                      >
                        {type.name}
                      </Typography>
                      
                      <Typography
                        sx={{
                          color: '#666',
                          fontFamily: 'Helvetica',
                        }}
                      >
                        {type.description}
                      </Typography>
                    </Box>
                  </Box>
                </Card>
              </motion.div>
            </Grid>
          ))}
        </Grid>
      </Container>

      {/* Coffee Shops Section */}
      <Box sx={{ backgroundColor: '#0F0F0F', color: '#F8F7F7', py: 10 }}>
        <Container maxWidth="lg">
          <Typography
            variant="h2"
            sx={{
              textAlign: 'center',
              mb: 2,
              color: '#E29542',
              fontFamily: 'Playfair Display',
            }}
          >
            Наши кофейни
          </Typography>
          
          <Typography
            variant="h6"
            sx={{
              textAlign: 'center',
              mb: 6,
              color: 'rgba(248, 247, 247, 0.8)',
              fontFamily: 'Helvetica',
            }}
          >
            Приходите к нам в гости!
          </Typography>
          
          <Grid container spacing={4}>
            {coffeeShops.map((shop, index) => (
              <Grid item xs={12} md={6} key={index}>
                <motion.div
                  initial={{ opacity: 0, y: 30 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.2 }}
                >
                  <Card
                    sx={{
                      p: 4,
                      backgroundColor: 'rgba(255, 255, 255, 0.05)',
                      borderRadius: 3,
                      border: '1px solid rgba(226, 149, 66, 0.2)',
                      height: '100%',
                    }}
                  >
                    <Stack spacing={3}>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                        <LocationIcon sx={{ color: '#E29542' }} />
                        <Typography sx={{ fontFamily: 'Helvetica' }}>
                          {shop.address}
                        </Typography>
                      </Box>
                      
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                        <PhoneIcon sx={{ color: '#E29542' }} />
                        <Typography sx={{ fontFamily: 'Helvetica' }}>
                          {shop.phone}
                        </Typography>
                      </Box>
                      
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                        <TimeIcon sx={{ color: '#E29542' }} />
                        <Typography sx={{ fontFamily: 'Helvetica' }}>
                          {shop.hours}
                        </Typography>
                      </Box>
                    </Stack>
                  </Card>
                </motion.div>
              </Grid>
            ))}
          </Grid>
          
          <Box sx={{ textAlign: 'center', mt: 6 }}>
            <Button
              variant="contained"
              size="large"
              sx={{
                py: 2,
                px: 6,
                backgroundColor: '#E29542',
                '&:hover': {
                  backgroundColor: '#915F25',
                },
              }}
              startIcon={<PhoneIcon />}
            >
              Забронировать стол
            </Button>
          </Box>
        </Container>
      </Box>

      {/* Online Order Section */}
      <Container maxWidth="lg" sx={{ py: 10 }}>
        <Grid container spacing={6} alignItems="center">
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ opacity: 0, x: -30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.8 }}
            >
              <Typography
                variant="h2"
                sx={{
                  mb: 3,
                  color: '#0F0F0F',
                  fontFamily: 'Playfair Display',
                }}
              >
                Заказ онлайн
              </Typography>
              
              <Typography
                sx={{
                  mb: 4,
                  color: '#666',
                  lineHeight: 1.8,
                  fontFamily: 'Helvetica',
                }}
              >
                Вы можете заказать онлайн свой любимый напиток и сообщить Ваш адрес, телефон, время, чтобы мы его приготовили. Мы поможем вам выбрать кофе, который вам нравится.
              </Typography>
              
              <Typography
                sx={{
                  mb: 4,
                  color: '#666',
                  lineHeight: 1.8,
                  fontFamily: 'Helvetica',
                }}
              >
                В нашей сети действует бонусная система. Клиентские бонусы, которые Вы сможете потратить на кофе или на благотворительность для поддержки Арарата.
              </Typography>
              
              <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                <Button
                  variant="contained"
                  size="large"
                  sx={{
                    py: 1.5,
                    px: 4,
                    backgroundColor: '#E29542',
                    '&:hover': {
                      backgroundColor: '#915F25',
                    },
                  }}
                >
                  Заказать сейчас
                </Button>
                
                <Button
                  variant="outlined"
                  size="large"
                  sx={{
                    py: 1.5,
                    px: 4,
                    borderColor: '#915F25',
                    color: '#915F25',
                    '&:hover': {
                      borderColor: '#E29542',
                      backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    },
                  }}
                >
                  Узнать о бонусах
                </Button>
              </Box>
            </motion.div>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <motion.div
              initial={{ opacity: 0, x: 30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.8, delay: 0.2 }}
            >
              <Box
                sx={{
                  position: 'relative',
                  '&::before': {
                    content: '""',
                    position: 'absolute',
                    top: -20,
                    right: -20,
                    width: '100%',
                    height: '100%',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    borderRadius: 3,
                    zIndex: 0,
                  },
                }}
              >
                <Box
                  component="img"
                  src="https://source.unsplash.com/random/600x400/?coffee,shop"
                  alt="Кофейня Арарат"
                  sx={{
                    width: '100%',
                    borderRadius: 3,
                    boxShadow: '0 20px 60px rgba(0, 0, 0, 0.15)',
                    position: 'relative',
                    zIndex: 1,
                  }}
                />
              </Box>
            </motion.div>
          </Grid>
        </Grid>
      </Container>

      <Footer />
      
      {/* Модальные окна авторизации */}
      <LoginModal />
      <RegisterModal />
    </Box>
  );
};

export default LandingPage;
EOF

mkdir src/components/layout

echo "Создаем Header компонент..."
cat > src/components/layout/Header.jsx << 'EOF'
import React, { useState } from 'react';
import {
  AppBar,
  Toolbar,
  Container,
  Box,
  Typography,
  Button,
  IconButton,
  Drawer,
  List,
  ListItem,
  ListItemText,
  useMediaQuery,
  useTheme,
  Badge,
  Avatar,
  Menu,
  MenuItem,
  Divider,
} from '@mui/material';
import {
  Menu as MenuIcon,
  Person as PersonIcon,
  ShoppingCart as CartIcon,
  Phone as PhoneIcon,
  Close as CloseIcon,
  Home as HomeIcon,
  RestaurantMenu as MenuIconItem,
  Store as StoreIcon,
  CreditCard as OrderIcon,
  Logout as LogoutIcon,
  Dashboard as DashboardIcon,
} from '@mui/icons-material';
import { Link as RouterLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { motion } from 'framer-motion';

const Header = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const navigate = useNavigate();
  const { user, logout, openLoginModal, openRegisterModal, isAuthenticated, isAdmin, isClient } = useAuth();
  
  const [mobileOpen, setMobileOpen] = useState(false);
  const [anchorEl, setAnchorEl] = useState(null);
  const open = Boolean(anchorEl);

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  const handleMenuClick = (event) => {
    setAnchorEl(event.currentTarget);
  };

  const handleMenuClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = () => {
    logout();
    handleMenuClose();
    navigate('/');
  };

  const menuItems = [
    { text: 'О нас', href: '#about' },
    { text: 'Наше меню', href: '#menu' },
    { text: 'Заказ онлайн', href: '#order' },
    { text: 'Наши кофейни', href: '#locations' },
  ];

  const drawer = (
    <Box sx={{ width: 280, height: '100%', backgroundColor: '#F8F7F7' }}>
      <Box sx={{ p: 3, display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
        <Typography
          variant="h6"
          sx={{
            fontFamily: 'Playfair Display',
            fontWeight: 700,
            color: '#0F0F0F',
          }}
        >
          Арарат
        </Typography>
        <IconButton onClick={handleDrawerToggle}>
          <CloseIcon />
        </IconButton>
      </Box>
      
      <Divider />
      
      <List sx={{ p: 2 }}>
        {menuItems.map((item) => (
          <ListItem
            key={item.text}
            component="a"
            href={item.href}
            onClick={handleDrawerToggle}
            sx={{
              py: 2,
              borderRadius: 1,
              '&:hover': {
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
              },
            }}
          >
            <ListItemText
              primary={item.text}
              primaryTypographyProps={{
                fontFamily: 'Helvetica',
                fontWeight: 500,
                color: '#0F0F0F',
              }}
            />
          </ListItem>
        ))}
      </List>
      
      <Box sx={{ p: 3 }}>
        {isAuthenticated ? (
          <>
            <Button
              fullWidth
              variant="contained"
              sx={{ mb: 2, backgroundColor: '#E29542' }}
              onClick={() => {
                handleDrawerToggle();
                if (isAdmin) navigate('/admin');
                if (isClient) navigate('/client');
              }}
            >
              {isAdmin ? 'Панель управления' : 'Мой кабинет'}
            </Button>
            <Button
              fullWidth
              variant="outlined"
              sx={{ borderColor: '#915F25', color: '#915F25' }}
              onClick={handleLogout}
            >
              Выйти
            </Button>
          </>
        ) : (
          <>
            <Button
              fullWidth
              variant="contained"
              sx={{ mb: 2, backgroundColor: '#E29542' }}
              onClick={() => {
                handleDrawerToggle();
                openLoginModal();
              }}
            >
              Войти
            </Button>
            <Button
              fullWidth
              variant="outlined"
              sx={{ borderColor: '#915F25', color: '#915F25' }}
              onClick={() => {
                handleDrawerToggle();
                openRegisterModal();
              }}
            >
              Регистрация
            </Button>
          </>
        )}
      </Box>
      
      <Box sx={{ p: 3, mt: 'auto' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 2 }}>
          <PhoneIcon sx={{ color: '#915F25' }} />
          <Typography sx={{ fontFamily: 'Helvetica', color: '#0F0F0F' }}>
            +374 99 99-99-99
          </Typography>
        </Box>
        <Typography sx={{ fontFamily: 'Helvetica', color: '#666', fontSize: '0.9rem' }}>
          Ежедневно с 8:00 до 23:00
        </Typography>
      </Box>
    </Box>
  );

  return (
    <>
      <AppBar
        position="sticky"
        sx={{
          backgroundColor: '#F8F7F7',
          color: '#0F0F0F',
          boxShadow: '0 2px 20px rgba(0, 0, 0, 0.05)',
          borderBottom: '1px solid rgba(145, 95, 37, 0.1)',
          py: 1,
        }}
      >
        <Container maxWidth="lg">
          <Toolbar sx={{ justifyContent: 'space-between', px: { xs: 0, sm: 2 } }}>
            {/* Логотип */}
            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ duration: 0.5 }}
            >
              <Typography
                variant="h4"
                component={RouterLink}
                to="/"
                sx={{
                  fontFamily: 'Playfair Display',
                  fontWeight: 700,
                  color: '#0F0F0F',
                  textDecoration: 'none',
                  '&:hover': {
                    color: '#915F25',
                  },
                }}
              >
                Арарат
              </Typography>
            </motion.div>

            {/* Десктопное меню */}
            {!isMobile && (
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 4 }}>
                {menuItems.map((item) => (
                  <motion.div
                    key={item.text}
                    whileHover={{ scale: 1.05 }}
                    whileTap={{ scale: 0.95 }}
                  >
                    <Button
                      component="a"
                      href={item.href}
                      sx={{
                        color: '#0F0F0F',
                        fontFamily: 'Helvetica',
                        fontWeight: 500,
                        '&:hover': {
                          color: '#E29542',
                          backgroundColor: 'transparent',
                        },
                      }}
                    >
                      {item.text}
                    </Button>
                  </motion.div>
                ))}
              </Box>
            )}

            {/* Правая часть */}
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
              {/* Телефон для десктопа */}
              {!isMobile && (
                <motion.div whileHover={{ scale: 1.05 }}>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mr: 2 }}>
                    <PhoneIcon sx={{ color: '#915F25', fontSize: 20 }} />
                    <Typography
                      sx={{
                        fontFamily: 'Helvetica',
                        color: '#0F0F0F',
                        fontWeight: 500,
                      }}
                    >
                      +374 99 99-99-99
                    </Typography>
                  </Box>
                </motion.div>
              )}

              {/* Иконка корзины */}
              {isClient && (
                <motion.div whileHover={{ scale: 1.1 }} whileTap={{ scale: 0.9 }}>
                  <IconButton sx={{ color: '#0F0F0F' }}>
                    <Badge badgeContent={3} color="error">
                      <CartIcon />
                    </Badge>
                  </IconButton>
                </motion.div>
              )}

              {/* Профиль пользователя или кнопки авторизации */}
              {isAuthenticated ? (
                <>
                  <motion.div whileHover={{ scale: 1.1 }} whileTap={{ scale: 0.9 }}>
                    <IconButton
                      onClick={handleMenuClick}
                      sx={{
                        border: '2px solid #E29542',
                        backgroundColor: 'rgba(226, 149, 66, 0.1)',
                        '&:hover': {
                          backgroundColor: 'rgba(226, 149, 66, 0.2)',
                        },
                      }}
                    >
                      <Avatar
                        sx={{
                          width: 32,
                          height: 32,
                          backgroundColor: '#E29542',
                          fontSize: '1rem',
                        }}
                      >
                        {user?.email?.charAt(0).toUpperCase() || 'U'}
                      </Avatar>
                    </IconButton>
                  </motion.div>

                  <Menu
                    anchorEl={anchorEl}
                    open={open}
                    onClose={handleMenuClose}
                    PaperProps={{
                      sx: {
                        mt: 1.5,
                        minWidth: 200,
                        borderRadius: 2,
                        boxShadow: '0 10px 40px rgba(0, 0, 0, 0.1)',
                        border: '1px solid rgba(145, 95, 37, 0.1)',
                      },
                    }}
                  >
                    <Box sx={{ px: 2, py: 1 }}>
                      <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, color: '#0F0F0F' }}>
                        {user?.email}
                      </Typography>
                      <Typography sx={{ fontFamily: 'Helvetica', fontSize: '0.8rem', color: '#915F25' }}>
                        {isAdmin ? 'Администратор' : 'Клиент'}
                      </Typography>
                    </Box>
                    
                    <Divider />
                    
                    <MenuItem
                      onClick={() => {
                        handleMenuClose();
                        if (isAdmin) navigate('/admin');
                        if (isClient) navigate('/client');
                      }}
                      sx={{ py: 1.5 }}
                    >
                      <DashboardIcon sx={{ mr: 2, color: '#915F25', fontSize: 20 }} />
                      <Typography sx={{ fontFamily: 'Helvetica' }}>
                        {isAdmin ? 'Панель управления' : 'Личный кабинет'}
                      </Typography>
                    </MenuItem>
                    
                    {isClient && (
                      <MenuItem onClick={handleMenuClose} sx={{ py: 1.5 }}>
                        <CartIcon sx={{ mr: 2, color: '#915F25', fontSize: 20 }} />
                        <Typography sx={{ fontFamily: 'Helvetica' }}>
                          Корзина
                        </Typography>
                      </MenuItem>
                    )}
                    
                    <Divider />
                    
                    <MenuItem onClick={handleLogout} sx={{ py: 1.5 }}>
                      <LogoutIcon sx={{ mr: 2, color: '#915F25', fontSize: 20 }} />
                      <Typography sx={{ fontFamily: 'Helvetica' }}>
                        Выйти
                      </Typography>
                    </MenuItem>
                  </Menu>
                </>
              ) : (
                <>
                  {!isMobile && (
                    <>
                      <motion.div whileHover={{ scale: 1.05 }} whileTap={{ scale: 0.95 }}>
                        <Button
                          variant="outlined"
                          sx={{
                            borderColor: '#915F25',
                            color: '#915F25',
                            '&:hover': {
                              borderColor: '#E29542',
                              backgroundColor: 'rgba(226, 149, 66, 0.1)',
                            },
                          }}
                          onClick={openRegisterModal}
                        >
                          Регистрация
                        </Button>
                      </motion.div>
                      
                      <motion.div whileHover={{ scale: 1.05 }} whileTap={{ scale: 0.95 }}>
                        <Button
                          variant="contained"
                          sx={{
                            backgroundColor: '#E29542',
                            '&:hover': {
                              backgroundColor: '#915F25',
                            },
                          }}
                          onClick={openLoginModal}
                        >
                          Войти
                        </Button>
                      </motion.div>
                    </>
                  )}
                  
                  {isMobile && (
                    <motion.div whileHover={{ scale: 1.1 }} whileTap={{ scale: 0.9 }}>
                      <IconButton
                        sx={{ color: '#0F0F0F' }}
                        onClick={openLoginModal}
                      >
                        <PersonIcon />
                      </IconButton>
                    </motion.div>
                  )}
                </>
              )}

              {/* Кнопка меню для мобильных */}
              {isMobile && (
                <motion.div whileHover={{ scale: 1.1 }} whileTap={{ scale: 0.9 }}>
                  <IconButton
                    sx={{ color: '#0F0F0F' }}
                    onClick={handleDrawerToggle}
                  >
                    <MenuIcon />
                  </IconButton>
                </motion.div>
              )}
            </Box>
          </Toolbar>
        </Container>
      </AppBar>

      {/* Мобильное меню */}
      <Drawer
        anchor="right"
        open={mobileOpen}
        onClose={handleDrawerToggle}
        ModalProps={{
          keepMounted: true,
        }}
        sx={{
          '& .MuiDrawer-paper': {
            boxSizing: 'border-box',
            width: 280,
          },
        }}
      >
        {drawer}
      </Drawer>
    </>
  );
};

export default Header;
EOF

echo "Создаем Footer компонент..."
cat > src/components/layout/Footer.jsx << 'EOF'
import React from 'react';
import {
  Box,
  Container,
  Grid,
  Typography,
  Link,
  IconButton,
  Divider,
  useTheme,
} from '@mui/material';
import {
  Facebook as FacebookIcon,
  Instagram as InstagramIcon,
  Twitter as TwitterIcon,
  Phone as PhoneIcon,
  Email as EmailIcon,
  LocationOn as LocationIcon,
  AccessTime as TimeIcon,
} from '@mui/icons-material';
import { Link as RouterLink } from 'react-router-dom';

const Footer = () => {
  const theme = useTheme();
  const currentYear = new Date().getFullYear();

  const footerLinks = [
    { title: 'О нас', links: ['Наша история', 'Наша команда', 'Вакансии', 'Партнеры'] },
    { title: 'Меню', links: ['Кофе', 'Чай', 'Десерты', 'Сезонные предложения'] },
    { title: 'Помощь', links: ['FAQ', 'Доставка', 'Оплата', 'Возврат'] },
    { title: 'Контакты', links: ['Кофейни', 'Сотрудничество', 'Реклама', 'Пресса'] },
  ];

  const socialLinks = [
    { icon: <FacebookIcon />, href: 'https://facebook.com', label: 'Facebook' },
    { icon: <InstagramIcon />, href: 'https://instagram.com', label: 'Instagram' },
    { icon: <TwitterIcon />, href: 'https://twitter.com', label: 'Twitter' },
  ];

  const contactInfo = [
    { icon: <PhoneIcon />, text: '+374 99 99-99-99' },
    { icon: <EmailIcon />, text: 'support@ararat.am' },
    { icon: <LocationIcon />, text: 'Ереван, ул. Давида Анахита, д.4' },
    { icon: <TimeIcon />, text: 'Ежедневно с 8:00 до 23:00' },
  ];

  return (
    <Box
      component="footer"
      sx={{
        backgroundColor: '#0F0F0F',
        color: '#F8F7F7',
        pt: 8,
        pb: 4,
        mt: 'auto',
      }}
    >
      <Container maxWidth="lg">
        <Grid container spacing={4}>
          {/* Логотип и описание */}
          <Grid item xs={12} md={4}>
            <Typography
              variant="h4"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                color: '#E29542',
                mb: 3,
              }}
            >
              Арарат
            </Typography>
            
            <Typography
              sx={{
                mb: 3,
                lineHeight: 1.7,
                color: 'rgba(248, 247, 247, 0.8)',
                fontFamily: 'Helvetica',
              }}
            >
              Сеть кофеен премиального качества. Дайте нам свою заявку сегодня и получите качество и растущий шанс хорошей жизни.
            </Typography>
            
            {/* Социальные сети */}
            <Box sx={{ display: 'flex', gap: 2, mb: 3 }}>
              {socialLinks.map((social, index) => (
                <IconButton
                  key={index}
                  component="a"
                  href={social.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  sx={{
                    color: '#F8F7F7',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    '&:hover': {
                      backgroundColor: '#E29542',
                      transform: 'translateY(-2px)',
                    },
                    transition: 'all 0.3s ease',
                  }}
                >
                  {social.icon}
                </IconButton>
              ))}
            </Box>
          </Grid>

          {/* Быстрые ссылки */}
          <Grid item xs={12} md={4}>
            <Grid container spacing={3}>
              {footerLinks.map((column, index) => (
                <Grid item xs={6} key={index}>
                  <Typography
                    variant="h6"
                    sx={{
                      fontFamily: 'Playfair Display',
                      fontWeight: 700,
                      color: '#E29542',
                      mb: 2,
                      fontSize: '1.1rem',
                    }}
                  >
                    {column.title}
                  </Typography>
                  
                  <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                    {column.links.map((link, linkIndex) => (
                      <Link
                        key={linkIndex}
                        href="#"
                        sx={{
                          color: 'rgba(248, 247, 247, 0.8)',
                          textDecoration: 'none',
                          fontFamily: 'Helvetica',
                          fontSize: '0.9rem',
                          '&:hover': {
                            color: '#E29542',
                            textDecoration: 'underline',
                          },
                        }}
                      >
                        {link}
                      </Link>
                    ))}
                  </Box>
                </Grid>
              ))}
            </Grid>
          </Grid>

          {/* Контактная информация */}
          <Grid item xs={12} md={4}>
            <Typography
              variant="h6"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                color: '#E29542',
                mb: 2,
              }}
            >
              Контакты
            </Typography>
            
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
              {contactInfo.map((info, index) => (
                <Box
                  key={index}
                  sx={{ display: 'flex', alignItems: 'center', gap: 2 }}
                >
                  <Box
                    sx={{
                      color: '#E29542',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      width: 32,
                    }}
                  >
                    {info.icon}
                  </Box>
                  <Typography
                    sx={{
                      color: 'rgba(248, 247, 247, 0.8)',
                      fontFamily: 'Helvetica',
                      fontSize: '0.9rem',
                    }}
                  >
                    {info.text}
                  </Typography>
                </Box>
              ))}
            </Box>
          </Grid>
        </Grid>

        <Divider sx={{ my: 4, borderColor: 'rgba(248, 247, 247, 0.1)' }} />

        {/* Нижняя часть */}
        <Grid container spacing={2} alignItems="center">
          <Grid item xs={12} md={6}>
            <Typography
              sx={{
                color: 'rgba(248, 247, 247, 0.6)',
                fontFamily: 'Helvetica',
                fontSize: '0.9rem',
              }}
            >
              © {currentYear} Арарат. Все права защищены.
            </Typography>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <Box sx={{ display: 'flex', gap: 3, justifyContent: 'flex-end' }}>
              <Link
                component={RouterLink}
                to="/privacy"
                sx={{
                  color: 'rgba(248, 247, 247, 0.6)',
                  textDecoration: 'none',
                  fontFamily: 'Helvetica',
                  fontSize: '0.9rem',
                  '&:hover': {
                    color: '#E29542',
                    textDecoration: 'underline',
                  },
                }}
              >
                Политика конфиденциальности
              </Link>
              
              <Link
                component={RouterLink}
                to="/terms"
                sx={{
                  color: 'rgba(248, 247, 247, 0.6)',
                  textDecoration: 'none',
                  fontFamily: 'Helvetica',
                  fontSize: '0.9rem',
                  '&:hover': {
                    color: '#E29542',
                    textDecoration: 'underline',
                  },
                }}
              >
                Условия использования
              </Link>
              
              <Link
                component={RouterLink}
                to="/sitemap"
                sx={{
                  color: 'rgba(248, 247, 247, 0.6)',
                  textDecoration: 'none',
                  fontFamily: 'Helvetica',
                  fontSize: '0.9rem',
                  '&:hover': {
                    color: '#E29542',
                    textDecoration: 'underline',
                  },
                }}
              >
                Карта сайта
              </Link>
            </Box>
          </Grid>
        </Grid>
      </Container>
    </Box>
  );
};

export default Footer;
EOF

mkdir src/components/auth

echo "Создаем модальное окно входа..."
cat > src/components/auth/LoginModal.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Modal,
  Box,
  Typography,
  TextField,
  Button,
  IconButton,
  Divider,
  Alert,
  CircularProgress,
  InputAdornment,
} from '@mui/material';
import {
  Close as CloseIcon,
  Email as EmailIcon,
  Lock as LockIcon,
  Visibility as VisibilityIcon,
  VisibilityOff as VisibilityOffIcon,
} from '@mui/icons-material';
import { useForm } from 'react-hook-form';
import { yupResolver } from '@hookform/resolvers/yup';
import * as yup from 'yup';
import { useAuth } from '../../context/AuthContext';
import { motion } from 'framer-motion';

const schema = yup.object({
  email: yup
    .string()
    .email('Введите корректный email')
    .required('Email обязателен для заполнения'),
  password: yup
    .string()
    .min(6, 'Пароль должен содержать минимум 6 символов')
    .required('Пароль обязателен для заполнения'),
});

const LoginModal = () => {
  const { authModal, login, closeAuthModal } = useAuth();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [showPassword, setShowPassword] = useState(false);

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm({
    resolver: yupResolver(schema),
  });

  const handleClose = () => {
    reset();
    setError('');
    closeAuthModal();
  };

  const onSubmit = async (data) => {
    setLoading(true);
    setError('');
    
    const result = await login(data.email, data.password);
    
    if (!result.success) {
      setError(result.message || 'Ошибка авторизации');
    }
    
    setLoading(false);
  };

  const handleShowPassword = () => {
    setShowPassword(!showPassword);
  };

  const isOpen = authModal === 'login';

  return (
    <Modal
      open={isOpen}
      onClose={handleClose}
      closeAfterTransition
      sx={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        p: 2,
      }}
    >
      <motion.div
        initial={{ opacity: 0, scale: 0.9, y: 20 }}
        animate={isOpen ? { opacity: 1, scale: 1, y: 0 } : { opacity: 0, scale: 0.9, y: 20 }}
        transition={{ duration: 0.3 }}
      >
        <Box
          sx={{
            maxWidth: 500,
            width: '100%',
            bgcolor: 'background.paper',
            borderRadius: 3,
            boxShadow: '0 20px 60px rgba(0, 0, 0, 0.3)',
            position: 'relative',
            overflow: 'hidden',
          }}
        >
          {/* Заголовок */}
          <Box
            sx={{
              p: 4,
              pb: 3,
              background: 'linear-gradient(135deg, #915F25 0%, #E29542 100%)',
              color: 'white',
              position: 'relative',
            }}
          >
            <IconButton
              onClick={handleClose}
              sx={{
                position: 'absolute',
                right: 16,
                top: 16,
                color: 'white',
              }}
            >
              <CloseIcon />
            </IconButton>
            
            <Typography
              variant="h4"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                textAlign: 'center',
              }}
            >
              Вход в систему
            </Typography>
            
            <Typography
              sx={{
                textAlign: 'center',
                mt: 1,
                opacity: 0.9,
                fontFamily: 'Helvetica',
              }}
            >
              Войдите в свой аккаунт
            </Typography>
          </Box>

          {/* Форма */}
          <Box sx={{ p: 4 }}>
            {error && (
              <Alert
                severity="error"
                sx={{ mb: 3, borderRadius: 2 }}
                onClose={() => setError('')}
              >
                {error}
              </Alert>
            )}

            <form onSubmit={handleSubmit(onSubmit)}>
              <TextField
                fullWidth
                label="Email"
                variant="outlined"
                margin="normal"
                {...register('email')}
                error={!!errors.email}
                helperText={errors.email?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <EmailIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Пароль"
                type={showPassword ? 'text' : 'password'}
                variant="outlined"
                margin="normal"
                {...register('password')}
                error={!!errors.password}
                helperText={errors.password?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <LockIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton onClick={handleShowPassword} edge="end">
                        {showPassword ? (
                          <VisibilityOffIcon sx={{ color: '#915F25' }} />
                        ) : (
                          <VisibilityIcon sx={{ color: '#915F25' }} />
                        )}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <Box sx={{ textAlign: 'right', mt: 1, mb: 3 }}>
                <Button
                  type="button"
                  sx={{
                    color: '#915F25',
                    fontFamily: 'Helvetica',
                    fontSize: '0.9rem',
                    '&:hover': {
                      backgroundColor: 'transparent',
                      color: '#E29542',
                    },
                  }}
                >
                  Забыли пароль?
                </Button>
              </Box>

              <Button
                type="submit"
                fullWidth
                variant="contained"
                disabled={loading}
                sx={{
                  py: 1.5,
                  borderRadius: 2,
                  backgroundColor: '#E29542',
                  '&:hover': {
                    backgroundColor: '#915F25',
                  },
                  '&:disabled': {
                    backgroundColor: 'rgba(226, 149, 66, 0.5)',
                  },
                }}
              >
                {loading ? (
                  <CircularProgress size={24} sx={{ color: 'white' }} />
                ) : (
                  'Войти'
                )}
              </Button>
            </form>

            <Divider sx={{ my: 4 }}>
              <Typography
                sx={{
                  color: 'text.secondary',
                  fontFamily: 'Helvetica',
                  px: 2,
                }}
              >
                или
              </Typography>
            </Divider>

            <Typography
              sx={{
                textAlign: 'center',
                fontFamily: 'Helvetica',
                color: 'text.secondary',
              }}
            >
              Для администраторов используйте учетные данные, выданные системным администратором
            </Typography>
          </Box>
        </Box>
      </motion.div>
    </Modal>
  );
};

export default LoginModal;
EOF

echo "Создаем модальное окно регистрации..."
cat > src/components/auth/RegisterModal.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Modal,
  Box,
  Typography,
  TextField,
  Button,
  IconButton,
  Divider,
  Alert,
  CircularProgress,
  InputAdornment,
  FormControlLabel,
  Checkbox,
} from '@mui/material';
import {
  Close as CloseIcon,
  Person as PersonIcon,
  Email as EmailIcon,
  Lock as LockIcon,
  Phone as PhoneIcon,
  Visibility as VisibilityIcon,
  VisibilityOff as VisibilityOffIcon,
} from '@mui/icons-material';
import { useForm } from 'react-hook-form';
import { yupResolver } from '@hookform/resolvers/yup';
import * as yup from 'yup';
import { useAuth } from '../../context/AuthContext';
import { motion } from 'framer-motion';

const schema = yup.object({
  firstName: yup
    .string()
    .required('Имя обязательно для заполнения')
    .min(2, 'Имя должно содержать минимум 2 символа'),
  lastName: yup
    .string()
    .required('Фамилия обязательна для заполнения')
    .min(2, 'Фамилия должна содержать минимум 2 символа'),
  email: yup
    .string()
    .email('Введите корректный email')
    .required('Email обязателен для заполнения'),
  phone: yup
    .string()
    .matches(/^\+?[0-9]{10,15}$/, 'Введите корректный номер телефона')
    .required('Телефон обязателен для заполнения'),
  password: yup
    .string()
    .min(8, 'Пароль должен содержать минимум 8 символов')
    .matches(/[A-Z]/, 'Пароль должен содержать хотя бы одну заглавную букву')
    .matches(/[0-9]/, 'Пароль должен содержать хотя бы одну цифру')
    .required('Пароль обязателен для заполнения'),
  confirmPassword: yup
    .string()
    .oneOf([yup.ref('password'), null], 'Пароли должны совпадать')
    .required('Подтверждение пароля обязательно'),
  agreeToTerms: yup
    .boolean()
    .oneOf([true], 'Вы должны принять условия использования')
    .required(),
});

const RegisterModal = () => {
  const { authModal, register: registerUser, closeAuthModal, openLoginModal } = useAuth();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm({
    resolver: yupResolver(schema),
  });

  const handleClose = () => {
    reset();
    setError('');
    closeAuthModal();
  };

  const handleSwitchToLogin = () => {
    handleClose();
    openLoginModal();
  };

  const onSubmit = async (data) => {
    setLoading(true);
    setError('');
    
    const userData = {
      first_name: data.firstName,
      last_name: data.lastName,
      email: data.email,
      phone: data.phone,
      password: data.password,
    };
    
    const result = await registerUser(userData);
    
    if (!result.success) {
      setError(result.message || 'Ошибка регистрации');
    }
    
    setLoading(false);
  };

  const handleShowPassword = () => {
    setShowPassword(!showPassword);
  };

  const handleShowConfirmPassword = () => {
    setShowConfirmPassword(!showConfirmPassword);
  };

  const isOpen = authModal === 'register';

  return (
    <Modal
      open={isOpen}
      onClose={handleClose}
      closeAfterTransition
      sx={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        p: 2,
      }}
    >
      <motion.div
        initial={{ opacity: 0, scale: 0.9, y: 20 }}
        animate={isOpen ? { opacity: 1, scale: 1, y: 0 } : { opacity: 0, scale: 0.9, y: 20 }}
        transition={{ duration: 0.3 }}
      >
        <Box
          sx={{
            maxWidth: 600,
            width: '100%',
            maxHeight: '90vh',
            overflowY: 'auto',
            bgcolor: 'background.paper',
            borderRadius: 3,
            boxShadow: '0 20px 60px rgba(0, 0, 0, 0.3)',
            position: 'relative',
          }}
        >
          {/* Заголовок */}
          <Box
            sx={{
              p: 4,
              pb: 3,
              background: 'linear-gradient(135deg, #915F25 0%, #E29542 100%)',
              color: 'white',
              position: 'sticky',
              top: 0,
              zIndex: 1,
            }}
          >
            <IconButton
              onClick={handleClose}
              sx={{
                position: 'absolute',
                right: 16,
                top: 16,
                color: 'white',
              }}
            >
              <CloseIcon />
            </IconButton>
            
            <Typography
              variant="h4"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                textAlign: 'center',
              }}
            >
              Регистрация
            </Typography>
            
            <Typography
              sx={{
                textAlign: 'center',
                mt: 1,
                opacity: 0.9,
                fontFamily: 'Helvetica',
              }}
            >
              Создайте аккаунт клиента
            </Typography>
          </Box>

          {/* Форма */}
          <Box sx={{ p: 4 }}>
            {error && (
              <Alert
                severity="error"
                sx={{ mb: 3, borderRadius: 2 }}
                onClose={() => setError('')}
              >
                {error}
              </Alert>
            )}

            <form onSubmit={handleSubmit(onSubmit)}>
              <Grid container spacing={2}>
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Имя"
                    variant="outlined"
                    margin="normal"
                    {...register('firstName')}
                    error={!!errors.firstName}
                    helperText={errors.firstName?.message}
                    InputProps={{
                      startAdornment: (
                        <InputAdornment position="start">
                          <PersonIcon sx={{ color: '#915F25' }} />
                        </InputAdornment>
                      ),
                    }}
                    sx={{
                      '& .MuiOutlinedInput-root': {
                        borderRadius: 2,
                        '&:hover fieldset': {
                          borderColor: '#E29542',
                        },
                      },
                    }}
                  />
                </Grid>

                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Фамилия"
                    variant="outlined"
                    margin="normal"
                    {...register('lastName')}
                    error={!!errors.lastName}
                    helperText={errors.lastName?.message}
                    InputProps={{
                      startAdornment: (
                        <InputAdornment position="start">
                          <PersonIcon sx={{ color: '#915F25' }} />
                        </InputAdornment>
                      ),
                    }}
                    sx={{
                      '& .MuiOutlinedInput-root': {
                        borderRadius: 2,
                        '&:hover fieldset': {
                          borderColor: '#E29542',
                        },
                      },
                    }}
                  />
                </Grid>
              </Grid>

              <TextField
                fullWidth
                label="Email"
                variant="outlined"
                margin="normal"
                {...register('email')}
                error={!!errors.email}
                helperText={errors.email?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <EmailIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Телефон"
                variant="outlined"
                margin="normal"
                {...register('phone')}
                error={!!errors.phone}
                helperText={errors.phone?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <PhoneIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Пароль"
                type={showPassword ? 'text' : 'password'}
                variant="outlined"
                margin="normal"
                {...register('password')}
                error={!!errors.password}
                helperText={errors.password?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <LockIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton onClick={handleShowPassword} edge="end">
                        {showPassword ? (
                          <VisibilityOffIcon sx={{ color: '#915F25' }} />
                        ) : (
                          <VisibilityIcon sx={{ color: '#915F25' }} />
                        )}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Подтверждение пароля"
                type={showConfirmPassword ? 'text' : 'password'}
                variant="outlined"
                margin="normal"
                {...register('confirmPassword')}
                error={!!errors.confirmPassword}
                helperText={errors.confirmPassword?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <LockIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton onClick={handleShowConfirmPassword} edge="end">
                        {showConfirmPassword ? (
                          <VisibilityOffIcon sx={{ color: '#915F25' }} />
                        ) : (
                          <VisibilityIcon sx={{ color: '#915F25' }} />
                        )}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <FormControlLabel
                control={
                  <Checkbox
                    {...register('agreeToTerms')}
                    sx={{
                      color: '#915F25',
                      '&.Mui-checked': {
                        color: '#E29542',
                      },
                    }}
                  />
                }
                label={
                  <Typography sx={{ fontFamily: 'Helvetica', fontSize: '0.9rem' }}>
                    Я соглашаюсь с{' '}
                    <a
                      href="/terms"
                      target="_blank"
                      rel="noopener noreferrer"
                      style={{
                        color: '#E29542',
                        textDecoration: 'none',
                      }}
                    >
                      условиями использования
                    </a>{' '}
                    и{' '}
                    <a
                      href="/privacy"
                      target="_blank"
                      rel="noopener noreferrer"
                      style={{
                        color: '#E29542',
                        textDecoration: 'none',
                      }}
                    >
                      политикой конфиденциальности
                    </a>
                  </Typography>
                }
                sx={{ mt: 2, mb: 3 }}
              />
              {errors.agreeToTerms && (
                <Typography color="error" sx={{ ml: 4, mt: -2, mb: 2, fontSize: '0.75rem' }}>
                  {errors.agreeToTerms.message}
                </Typography>
              )}

              <Button
                type="submit"
                fullWidth
                variant="contained"
                disabled={loading}
                sx={{
                  py: 1.5,
                  borderRadius: 2,
                  backgroundColor: '#E29542',
                  '&:hover': {
                    backgroundColor: '#915F25',
                  },
                  '&:disabled': {
                    backgroundColor: 'rgba(226, 149, 66, 0.5)',
                  },
                }}
              >
                {loading ? (
                  <CircularProgress size={24} sx={{ color: 'white' }} />
                ) : (
                  'Зарегистрироваться'
                )}
              </Button>
            </form>

            <Divider sx={{ my: 4 }}>
              <Typography
                sx={{
                  color: 'text.secondary',
                  fontFamily: 'Helvetica',
                  px: 2,
                }}
              >
                или
              </Typography>
            </Divider>

            <Box sx={{ textAlign: 'center' }}>
              <Typography
                sx={{
                  fontFamily: 'Helvetica',
                  color: 'text.secondary',
                  mb: 2,
                }}
              >
                Уже есть аккаунт?
              </Typography>
              
              <Button
                variant="outlined"
                onClick={handleSwitchToLogin}
                sx={{
                  borderColor: '#915F25',
                  color: '#915F25',
                  '&:hover': {
                    borderColor: '#E29542',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                  },
                }}
              >
                Войти в аккаунт
              </Button>
            </Box>

            <Typography
              sx={{
                mt: 4,
                textAlign: 'center',
                fontFamily: 'Helvetica',
                fontSize: '0.8rem',
                color: 'text.secondary',
              }}
            >
              Регистрация доступна только для клиентов. Администраторы добавляются через админку.
            </Typography>
          </Box>
        </Box>
      </motion.div>
    </Modal>
  );
};

// Добавляем импорт Grid
import { Grid } from '@mui/material';

export default RegisterModal;
EOF

mkdir src/pages/admin

echo "Создаем Dashboard для администратора..."
cat > src/pages/admin/Dashboard.jsx << 'EOF'
import React from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import {
  Box,
  Drawer,
  AppBar,
  Toolbar,
  List,
  Typography,
  Divider,
  IconButton,
  Container,
  Avatar,
  Menu,
  MenuItem,
  Badge,
} from '@mui/material';
import {
  Menu as MenuIcon,
  Dashboard as DashboardIcon,
  ShoppingCart as OrdersIcon,
  Inventory as ProductsIcon,
  Store as ShopsIcon,
  People as UsersIcon,
  AttachMoney as RevenueIcon,
  Settings as SettingsIcon,
  Notifications as NotificationsIcon,
  Person as PersonIcon,
  Logout as LogoutIcon,
  Home as HomeIcon,
  LocalCafe as CoffeeIcon,
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

// Импорт компонентов панели администратора
import AdminOverview from './components/Overview';
import AdminOrders from './components/Orders';
import AdminProducts from './components/Products';
import AdminShops from './components/Shops';
import AdminUsers from './components/Users';

const drawerWidth = 280;

const AdminDashboard = () => {
  const [mobileOpen, setMobileOpen] = React.useState(false);
  const [anchorEl, setAnchorEl] = React.useState(null);
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  const handleMenuClick = (event) => {
    setAnchorEl(event.currentTarget);
  };

  const handleMenuClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = () => {
    logout();
    handleMenuClose();
    navigate('/');
  };

  const menuItems = [
    { text: 'Обзор', icon: <DashboardIcon />, path: '/admin' },
    { text: 'Заказы', icon: <OrdersIcon />, path: '/admin/orders' },
    { text: 'Товары', icon: <ProductsIcon />, path: '/admin/products' },
    { text: 'Кофейни', icon: <ShopsIcon />, path: '/admin/shops' },
    { text: 'Пользователи', icon: <UsersIcon />, path: '/admin/users' },
    { text: 'Финансы', icon: <RevenueIcon />, path: '/admin/revenue' },
    { text: 'Настройки', icon: <SettingsIcon />, path: '/admin/settings' },
  ];

  const drawer = (
    <Box sx={{
      height: '100%',
      backgroundColor: '#0F0F0F',
      color: '#F8F7F7',
      display: 'flex',
      flexDirection: 'column',
    }}>
      {/* Заголовок */}
      <Box sx={{ p: 3, textAlign: 'center' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 2, mb: 2 }}>
          <CoffeeIcon sx={{ fontSize: 40, color: '#E29542' }} />
          <Typography
            variant="h5"
            sx={{
              fontFamily: 'Playfair Display',
              fontWeight: 700,
              color: '#E29542',
            }}
          >
            Арарат
          </Typography>
        </Box>
        <Typography
          sx={{
            fontFamily: 'Helvetica',
            fontSize: '0.9rem',
            color: 'rgba(248, 247, 247, 0.7)',
          }}
        >
          Панель управления
        </Typography>
      </Box>

      <Divider sx={{ borderColor: 'rgba(248, 247, 247, 0.1)' }} />

      {/* Меню */}
      <List sx={{ p: 2, flexGrow: 1 }}>
        {menuItems.map((item) => (
          <MenuItem
            key={item.text}
            onClick={() => navigate(item.path)}
            sx={{
              py: 2,
              px: 3,
              borderRadius: 2,
              mb: 1,
              color: '#F8F7F7',
              '&:hover': {
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
              },
              '&.Mui-selected': {
                backgroundColor: '#E29542',
                color: '#0F0F0F',
                '&:hover': {
                  backgroundColor: '#E29542',
                },
              },
            }}
          >
            <Box sx={{ mr: 2, color: 'inherit' }}>{item.icon}</Box>
            <Typography sx={{ fontFamily: 'Helvetica' }}>{item.text}</Typography>
          </MenuItem>
        ))}
      </List>

      <Divider sx={{ borderColor: 'rgba(248, 247, 247, 0.1)' }} />

      {/* Футер */}
      <Box sx={{ p: 3 }}>
        <Button
          fullWidth
          variant="contained"
          startIcon={<HomeIcon />}
          sx={{
            backgroundColor: 'rgba(226, 149, 66, 0.1)',
            color: '#E29542',
            '&:hover': {
              backgroundColor: 'rgba(226, 149, 66, 0.2)',
            },
          }}
          onClick={() => navigate('/')}
        >
          На главную
        </Button>
      </Box>
    </Box>
  );

  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      {/* Верхняя панель для мобильных */}
      <AppBar
        position="fixed"
        sx={{
          width: { sm: `calc(100% - ${drawerWidth}px)` },
          ml: { sm: `${drawerWidth}px` },
          backgroundColor: '#F8F7F7',
          color: '#0F0F0F',
          boxShadow: '0 2px 10px rgba(0, 0, 0, 0.05)',
        }}
      >
        <Toolbar>
          <IconButton
            color="inherit"
            aria-label="open drawer"
            edge="start"
            onClick={handleDrawerToggle}
            sx={{ mr: 2, display: { sm: 'none' } }}
          >
            <MenuIcon />
          </IconButton>
          
          <Box sx={{ flexGrow: 1 }}>
            <Typography
              variant="h6"
              noWrap
              component="div"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                color: '#0F0F0F',
              }}
            >
              Панель управления
            </Typography>
          </Box>

          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <IconButton color="inherit">
              <Badge badgeContent={4} color="error">
                <NotificationsIcon />
              </Badge>
            </IconButton>
            
            <IconButton
              onClick={handleMenuClick}
              sx={{
                border: '2px solid #E29542',
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
                '&:hover': {
                  backgroundColor: 'rgba(226, 149, 66, 0.2)',
                },
              }}
            >
              <Avatar
                sx={{
                  width: 32,
                  height: 32,
                  backgroundColor: '#E29542',
                  fontSize: '1rem',
                }}
              >
                {user?.email?.charAt(0).toUpperCase() || 'A'}
              </Avatar>
            </IconButton>

            <Menu
              anchorEl={anchorEl}
              open={Boolean(anchorEl)}
              onClose={handleMenuClose}
              PaperProps={{
                sx: {
                  mt: 1.5,
                  minWidth: 180,
                  borderRadius: 2,
                  boxShadow: '0 10px 40px rgba(0, 0, 0, 0.1)',
                },
              }}
            >
              <Box sx={{ px: 2, py: 1 }}>
                <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>
                  {user?.email}
                </Typography>
                <Typography sx={{ fontFamily: 'Helvetica', fontSize: '0.8rem', color: '#915F25' }}>
                  Администратор
                </Typography>
              </Box>
              
              <Divider />
              
              <MenuItem onClick={() => navigate('/admin/settings')} sx={{ py: 1.5 }}>
                <PersonIcon sx={{ mr: 2, fontSize: 20 }} />
                <Typography sx={{ fontFamily: 'Helvetica' }}>Профиль</Typography>
              </MenuItem>
              
              <MenuItem onClick={handleLogout} sx={{ py: 1.5 }}>
                <LogoutIcon sx={{ mr: 2, fontSize: 20 }} />
                <Typography sx={{ fontFamily: 'Helvetica' }}>Выйти</Typography>
              </MenuItem>
            </Menu>
          </Box>
        </Toolbar>
      </AppBar>

      {/* Боковое меню */}
      <Box
        component="nav"
        sx={{ width: { sm: drawerWidth }, flexShrink: { sm: 0 } }}
      >
        <Drawer
          variant="temporary"
          open={mobileOpen}
          onClose={handleDrawerToggle}
          ModalProps={{
            keepMounted: true,
          }}
          sx={{
            display: { xs: 'block', sm: 'none' },
            '& .MuiDrawer-paper': {
              boxSizing: 'border-box',
              width: drawerWidth,
            },
          }}
        >
          {drawer}
        </Drawer>
        
        <Drawer
          variant="permanent"
          sx={{
            display: { xs: 'none', sm: 'block' },
            '& .MuiDrawer-paper': {
              boxSizing: 'border-box',
              width: drawerWidth,
            },
          }}
          open
        >
          {drawer}
        </Drawer>
      </Box>

      {/* Основной контент */}
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
          width: { sm: `calc(100% - ${drawerWidth}px)` },
          backgroundColor: '#F8F7F7',
          minHeight: '100vh',
        }}
      >
        <Toolbar /> {/* Отступ для AppBar */}
        
        <Container maxWidth="xl">
          <Routes>
            <Route path="/" element={<AdminOverview />} />
            <Route path="/orders" element={<AdminOrders />} />
            <Route path="/products" element={<AdminProducts />} />
            <Route path="/shops" element={<AdminShops />} />
            <Route path="/users" element={<AdminUsers />} />
            <Route path="*" element={<Navigate to="/admin" replace />} />
          </Routes>
        </Container>
      </Box>
    </Box>
  );
};

// Добавляем импорт Button
import { Button } from '@mui/material';

export default AdminDashboard;
EOF

mkdir src/pages/client

echo "Создаем Dashboard для клиента..."
cat > src/pages/client/Dashboard.jsx << 'EOF'
import React, { useState } from 'react';
import { Routes, Route, Navigate } from 'react-router-dom';
import {
  Box,
  Drawer,
  AppBar,
  Toolbar,
  Typography,
  IconButton,
  Container,
  Avatar,
  Menu,
  MenuItem,
  Badge,
  Button,
  Divider,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
} from '@mui/material';
import {
  Menu as MenuIcon,
  Home as HomeIcon,
  ShoppingCart as CartIcon,
  History as HistoryIcon,
  Person as ProfileIcon,
  Favorite as FavoriteIcon,
  Settings as SettingsIcon,
  Notifications as NotificationsIcon,
  Logout as LogoutIcon,
  LocalCafe as CoffeeIcon,
  RestaurantMenu as MenuIconItem,
  Store as StoreIcon,
  CreditCard as PaymentIcon,
  Help as HelpIcon,
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

// Импорт компонентов ЛК клиента
import ClientOverview from './components/Overview';
import ClientCart from './components/Cart';
import ClientOrders from './components/Orders';
import ClientProfile from './components/Profile';
import ClientMenu from './components/Menu';

const drawerWidth = 280;

const ClientDashboard = () => {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [anchorEl, setAnchorEl] = useState(null);
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  const handleMenuClick = (event) => {
    setAnchorEl(event.currentTarget);
  };

  const handleMenuClose = () => {
    setAnchorEl(null);
  };

  const handleLogout = () => {
    logout();
    handleMenuClose();
    navigate('/');
  };

  const menuItems = [
    { text: 'Главная', icon: <HomeIcon />, path: '/client' },
    { text: 'Меню', icon: <MenuIconItem />, path: '/client/menu' },
    { text: 'Корзина', icon: <CartIcon />, path: '/client/cart', badge: 3 },
    { text: 'Мои заказы', icon: <HistoryIcon />, path: '/client/orders' },
    { text: 'Избранное', icon: <FavoriteIcon />, path: '/client/favorites' },
    { text: 'Профиль', icon: <ProfileIcon />, path: '/client/profile' },
    { text: 'Кофейни', icon: <StoreIcon />, path: '/client/shops' },
    { text: 'Оплата', icon: <PaymentIcon />, path: '/client/payment' },
  ];

  const drawer = (
    <Box sx={{
      height: '100%',
      backgroundColor: '#F8F7F7',
      color: '#0F0F0F',
      display: 'flex',
      flexDirection: 'column',
      borderRight: '1px solid rgba(145, 95, 37, 0.1)',
    }}>
      {/* Заголовок */}
      <Box sx={{ p: 3, textAlign: 'center' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 2, mb: 2 }}>
          <Avatar
            sx={{
              width: 60,
              height: 60,
              backgroundColor: '#E29542',
              fontSize: '1.5rem',
              border: '3px solid #915F25',
            }}
          >
            {user?.firstName?.charAt(0) || user?.email?.charAt(0).toUpperCase() || 'C'}
          </Avatar>
        </Box>
        
        <Typography
          variant="h6"
          sx={{
            fontFamily: 'Playfair Display',
            fontWeight: 700,
            color: '#0F0F0F',
          }}
        >
          {user?.firstName || user?.email?.split('@')[0] || 'Клиент'}
        </Typography>
        
        <Typography
          sx={{
            fontFamily: 'Helvetica',
            fontSize: '0.9rem',
            color: '#915F25',
          }}
        >
          Бонусов: 1,250
        </Typography>
      </Box>

      <Divider sx={{ borderColor: 'rgba(145, 95, 37, 0.1)' }} />

      {/* Меню */}
      <List sx={{ p: 2, flexGrow: 1 }}>
        {menuItems.map((item) => (
          <ListItem
            key={item.text}
            button
            onClick={() => navigate(item.path)}
            sx={{
              py: 1.5,
              px: 3,
              borderRadius: 2,
              mb: 1,
              '&:hover': {
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
              },
              '&.Mui-selected': {
                backgroundColor: '#E29542',
                color: '#0F0F0F',
                '&:hover': {
                  backgroundColor: '#E29542',
                },
              },
            }}
          >
            <ListItemIcon sx={{ minWidth: 40, color: 'inherit' }}>
              {item.badge ? (
                <Badge badgeContent={item.badge} color="error">
                  {item.icon}
                </Badge>
              ) : (
                item.icon
              )}
            </ListItemIcon>
            <ListItemText
              primary={item.text}
              primaryTypographyProps={{
                fontFamily: 'Helvetica',
                fontWeight: 500,
              }}
            />
          </ListItem>
        ))}
      </List>

      <Divider sx={{ borderColor: 'rgba(145, 95, 37, 0.1)' }} />

      {/* Дополнительные ссылки */}
      <Box sx={{ p: 2 }}>
        <List>
          <ListItem
            button
            sx={{
              py: 1.5,
              px: 3,
              borderRadius: 2,
              '&:hover': {
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
              },
            }}
          >
            <ListItemIcon sx={{ minWidth: 40 }}>
              <SettingsIcon />
            </ListItemIcon>
            <ListItemText
              primary="Настройки"
              primaryTypographyProps={{
                fontFamily: 'Helvetica',
                fontWeight: 500,
              }}
            />
          </ListItem>
          
          <ListItem
            button
            sx={{
              py: 1.5,
              px: 3,
              borderRadius: 2,
              '&:hover': {
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
              },
            }}
          >
            <ListItemIcon sx={{ minWidth: 40 }}>
              <HelpIcon />
            </ListItemIcon>
            <ListItemText
              primary="Помощь"
              primaryTypographyProps={{
                fontFamily: 'Helvetica',
                fontWeight: 500,
              }}
            />
          </ListItem>
        </List>
      </Box>

      {/* Футер */}
      <Box sx={{ p: 3, mt: 'auto' }}>
        <Button
          fullWidth
          variant="contained"
          startIcon={<CoffeeIcon />}
          sx={{
            backgroundColor: '#E29542',
            '&:hover': {
              backgroundColor: '#915F25',
            },
            mb: 2,
          }}
          onClick={() => navigate('/')}
        >
          На главную
        </Button>
        
        <Button
          fullWidth
          variant="outlined"
          startIcon={<LogoutIcon />}
          sx={{
            borderColor: '#915F25',
            color: '#915F25',
            '&:hover': {
              borderColor: '#E29542',
              backgroundColor: 'rgba(226, 149, 66, 0.1)',
            },
          }}
          onClick={handleLogout}
        >
          Выйти
        </Button>
      </Box>
    </Box>
  );

  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      {/* Верхняя панель для мобильных */}
      <AppBar
        position="fixed"
        sx={{
          width: { sm: `calc(100% - ${drawerWidth}px)` },
          ml: { sm: `${drawerWidth}px` },
          backgroundColor: '#F8F7F7',
          color: '#0F0F0F',
          boxShadow: '0 2px 10px rgba(0, 0, 0, 0.05)',
          borderBottom: '1px solid rgba(145, 95, 37, 0.1)',
        }}
      >
        <Toolbar>
          <IconButton
            color="inherit"
            aria-label="open drawer"
            edge="start"
            onClick={handleDrawerToggle}
            sx={{ mr: 2, display: { sm: 'none' } }}
          >
            <MenuIcon />
          </IconButton>
          
          <Box sx={{ flexGrow: 1, display: 'flex', alignItems: 'center', gap: 2 }}>
            <CoffeeIcon sx={{ color: '#E29542' }} />
            <Typography
              variant="h6"
              noWrap
              component="div"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                color: '#0F0F0F',
              }}
            >
              Мой кабинет
            </Typography>
          </Box>

          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <IconButton color="inherit">
              <Badge badgeContent={2} color="error">
                <NotificationsIcon />
              </Badge>
            </IconButton>
            
            <IconButton
              color="inherit"
              onClick={() => navigate('/client/cart')}
            >
              <Badge badgeContent={3} color="error">
                <CartIcon />
              </Badge>
            </IconButton>
          </Box>
        </Toolbar>
      </AppBar>

      {/* Боковое меню */}
      <Box
        component="nav"
        sx={{ width: { sm: drawerWidth }, flexShrink: { sm: 0 } }}
      >
        <Drawer
          variant="temporary"
          open={mobileOpen}
          onClose={handleDrawerToggle}
          ModalProps={{
            keepMounted: true,
          }}
          sx={{
            display: { xs: 'block', sm: 'none' },
            '& .MuiDrawer-paper': {
              boxSizing: 'border-box',
              width: drawerWidth,
            },
          }}
        >
          {drawer}
        </Drawer>
        
        <Drawer
          variant="permanent"
          sx={{
            display: { xs: 'none', sm: 'block' },
            '& .MuiDrawer-paper': {
              boxSizing: 'border-box',
              width: drawerWidth,
            },
          }}
          open
        >
          {drawer}
        </Drawer>
      </Box>

      {/* Основной контент */}
      <Box
        component="main"
        sx={{
          flexGrow: 1,
          p: 3,
          width: { sm: `calc(100% - ${drawerWidth}px)` },
          backgroundColor: '#F8F7F7',
          minHeight: '100vh',
        }}
      >
        <Toolbar /> {/* Отступ для AppBar */}
        
        <Container maxWidth="xl">
          <Routes>
            <Route path="/" element={<ClientOverview />} />
            <Route path="/menu" element={<ClientMenu />} />
            <Route path="/cart" element={<ClientCart />} />
            <Route path="/orders" element={<ClientOrders />} />
            <Route path="/profile" element={<ClientProfile />} />
            <Route path="/favorites" element={<div>Избранное</div>} />
            <Route path="/shops" element={<div>Кофейни</div>} />
            <Route path="/payment" element={<div>Оплата</div>} />
            <Route path="*" element={<Navigate to="/client" replace />} />
          </Routes>
        </Container>
      </Box>
    </Box>
  );
};

export default ClientDashboard;
EOF

echo "Создаем дополнительные компоненты..."
mkdir src/pages/admin/components

# Создаем простые заглушки для остальных компонентов
cat > src/pages/admin/components/Overview.jsx << 'EOF'
import React from 'react';
import {
  Grid,
  Paper,
  Typography,
  Box,
  Card,
  CardContent,
  Button,
} from '@mui/material';
import {
  AttachMoney as MoneyIcon,
  ShoppingCart as CartIcon,
  People as PeopleIcon,
  TrendingUp as TrendingIcon,
  Store as StoreIcon,
  LocalCafe as CoffeeIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const AdminOverview = () => {
  const stats = [
    { title: 'Общая выручка', value: '₽248,560', icon: <MoneyIcon />, color: '#4caf50', change: '+12.5%' },
    { title: 'Всего заказов', value: '1,248', icon: <CartIcon />, color: '#2196f3', change: '+8.2%' },
    { title: 'Активных клиентов', value: '856', icon: <PeopleIcon />, color: '#ff9800', change: '+5.7%' },
    { title: 'Кофейни', value: '12', icon: <StoreIcon />, color: '#9c27b0', change: '+2.3%' },
  ];

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Обзор системы
      </Typography>

      <Grid container spacing={3}>
        {stats.map((stat, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
            >
              <Card
                sx={{
                  borderRadius: 3,
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                  border: '1px solid rgba(145, 95, 37, 0.1)',
                }}
              >
                <CardContent>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <Box>
                      <Typography color="text.secondary" variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        {stat.title}
                      </Typography>
                      <Typography variant="h4" sx={{ fontWeight: 'bold', my: 1, fontFamily: 'Playfair Display' }}>
                        {stat.value}
                      </Typography>
                      <Typography
                        variant="body2"
                        sx={{
                          color: stat.change.startsWith('+') ? '#4caf50' : '#f44336',
                          fontWeight: 'medium',
                          fontFamily: 'Helvetica'
                        }}
                      >
                        {stat.change}
                      </Typography>
                    </Box>
                    <Box
                      sx={{
                        backgroundColor: `${stat.color}15`,
                        borderRadius: '12px',
                        p: 2,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                      }}
                    >
                      <Box sx={{ color: stat.color, fontSize: 32 }}>
                        {stat.icon}
                      </Box>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        ))}
      </Grid>

      <Grid container spacing={3} sx={{ mt: 2 }}>
        <Grid item xs={12} md={8}>
          <Paper
            sx={{
              p: 3,
              borderRadius: 3,
              boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
              border: '1px solid rgba(145, 95, 37, 0.1)',
            }}
          >
            <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
              Последние заказы
            </Typography>
            {/* Тут будет таблица заказов */}
            <Box sx={{ textAlign: 'center', py: 4 }}>
              <CoffeeIcon sx={{ fontSize: 48, color: '#E29542', mb: 2 }} />
              <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                Компонент заказов будет здесь
              </Typography>
            </Box>
          </Paper>
        </Grid>
        
        <Grid item xs={12} md={4}>
          <Paper
            sx={{
              p: 3,
              borderRadius: 3,
              boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
              border: '1px solid rgba(145, 95, 37, 0.1)',
            }}
          >
            <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
              Быстрые действия
            </Typography>
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
              <Button
                variant="contained"
                startIcon={<CartIcon />}
                sx={{
                  justifyContent: 'flex-start',
                  backgroundColor: '#E29542',
                  '&:hover': { backgroundColor: '#915F25' }
                }}
              >
                Новый заказ
              </Button>
              <Button
                variant="outlined"
                startIcon={<CoffeeIcon />}
                sx={{
                  justifyContent: 'flex-start',
                  borderColor: '#915F25',
                  color: '#915F25',
                  '&:hover': { borderColor: '#E29542' }
                }}
              >
                Добавить товар
              </Button>
              <Button
                variant="outlined"
                startIcon={<TrendingIcon />}
                sx={{
                  justifyContent: 'flex-start',
                  borderColor: '#915F25',
                  color: '#915F25',
                  '&:hover': { borderColor: '#E29542' }
                }}
              >
                Аналитика
              </Button>
            </Box>
          </Paper>
        </Grid>
      </Grid>
    </Box>
  );
};

export default AdminOverview;
EOF

# Создаем остальные заглушки
cat > src/pages/admin/components/Orders.jsx << 'EOF'
import React from 'react';
import { Typography, Box } from '@mui/material';
import { ShoppingCart as CartIcon } from '@mui/icons-material';

const AdminOrders = () => {
  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Управление заказами
      </Typography>
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <CartIcon sx={{ fontSize: 64, color: '#E29542', mb: 3 }} />
        <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
          Компонент управления заказами будет здесь
        </Typography>
      </Box>
    </Box>
  );
};

export default AdminOrders;
EOF

cat > src/pages/admin/components/Products.jsx << 'EOF'
import React from 'react';
import { Typography, Box } from '@mui/material';
import { Inventory as ProductsIcon } from '@mui/icons-material';

const AdminProducts = () => {
  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Управление товарами
      </Typography>
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <ProductsIcon sx={{ fontSize: 64, color: '#E29542', mb: 3 }} />
        <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
          Компонент управления товарами будет здесь
        </Typography>
      </Box>
    </Box>
  );
};

export default AdminProducts;
EOF

# Создаем компонент Shops для администратора
cat > src/pages/admin/components/Shops.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  Chip,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  MenuItem,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Avatar,
} from '@mui/material';
import {
  Add as AddIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  Store as StoreIcon,
  LocationOn as LocationIcon,
  Phone as PhoneIcon,
  AccessTime as TimeIcon,
  People as PeopleIcon,
  CheckCircle as CheckCircleIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const AdminShops = () => {
  const [openDialog, setOpenDialog] = useState(false);
  const [selectedShop, setSelectedShop] = useState(null);

  const shops = [
    {
      id: 1,
      name: 'Арарат Центральный',
      address: 'Ереван, ул. Давида Анахита, д.4',
      phone: '+374 99 99-99-99',
      hours: '08:00 - 23:00',
      manager: 'Артур Петросян',
      status: 'active',
      revenue: '₽85,240',
      orders: 124,
      rating: 4.8,
    },
    {
      id: 2,
      name: 'Арарат Западный',
      address: 'Ереван, ул. Ереванская Кочара, д.19',
      phone: '+374 99 99-99-98',
      hours: '08:00 - 23:00',
      manager: 'Мария Симонян',
      status: 'active',
      revenue: '₽72,560',
      orders: 98,
      rating: 4.6,
    },
    {
      id: 3,
      name: 'Арарат Северный',
      address: 'Ереван, ул. Туманяна, д.12',
      phone: '+374 99 99-99-97',
      hours: '09:00 - 22:00',
      manager: 'Давид Арутюнян',
      status: 'active',
      revenue: '₽63,890',
      orders: 87,
      rating: 4.7,
    },
    {
      id: 4,
      name: 'Арарат Восточный',
      address: 'Ереван, ул. Маштоца, д.25',
      phone: '+374 99 99-99-96',
      hours: '08:30 - 22:30',
      manager: 'Анна Григорян',
      status: 'maintenance',
      revenue: '₽45,230',
      orders: 62,
      rating: 4.5,
    },
  ];

  const handleOpenDialog = (shop = null) => {
    setSelectedShop(shop);
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setSelectedShop(null);
  };

  const handleSaveShop = () => {
    // Логика сохранения кофейни
    handleCloseDialog();
  };

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
          Управление кофейнями
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={() => handleOpenDialog()}
          sx={{
            backgroundColor: '#E29542',
            '&:hover': { backgroundColor: '#915F25' }
          }}
        >
          Добавить кофейню
        </Button>
      </Box>

      <Grid container spacing={3}>
        {shops.map((shop, index) => (
          <Grid item xs={12} md={6} key={shop.id}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
            >
              <Card
                sx={{
                  borderRadius: 3,
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                  border: '1px solid rgba(145, 95, 37, 0.1)',
                  height: '100%',
                  display: 'flex',
                  flexDirection: 'column',
                }}
              >
                <CardContent sx={{ flexGrow: 1 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 2 }}>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                      <Avatar
                        sx={{
                          backgroundColor: 'rgba(226, 149, 66, 0.1)',
                          color: '#E29542',
                        }}
                      >
                        <StoreIcon />
                      </Avatar>
                      <Box>
                        <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>
                          {shop.name}
                        </Typography>
                        <Chip
                          label={shop.status === 'active' ? 'Активна' : 'На обслуживании'}
                          size="small"
                          color={shop.status === 'active' ? 'success' : 'warning'}
                          sx={{ mt: 0.5 }}
                        />
                      </Box>
                    </Box>
                    <Box sx={{ display: 'flex', gap: 1 }}>
                      <IconButton
                        size="small"
                        onClick={() => handleOpenDialog(shop)}
                        sx={{ color: '#2196f3' }}
                      >
                        <EditIcon />
                      </IconButton>
                      <IconButton
                        size="small"
                        sx={{ color: '#f44336' }}
                      >
                        <DeleteIcon />
                      </IconButton>
                    </Box>
                  </Box>

                  <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5, mb: 3 }}>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <LocationIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        {shop.address}
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <PhoneIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        {shop.phone}
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <TimeIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        {shop.hours}
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <PeopleIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        Менеджер: {shop.manager}
                      </Typography>
                    </Box>
                  </Box>

                  <Grid container spacing={2}>
                    <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#4caf50' }}>
                          {shop.revenue}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Выручка
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#2196f3' }}>
                          {shop.orders}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Заказы
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#ff9800' }}>
                          {shop.rating}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Рейтинг
                        </Typography>
                      </Box>
                    </Grid>
                  </Grid>
                </CardContent>
                
                <CardActions sx={{ p: 2, pt: 0 }}>
                  <Button
                    fullWidth
                    variant="outlined"
                    size="small"
                    sx={{
                      borderColor: '#915F25',
                      color: '#915F25',
                      '&:hover': { borderColor: '#E29542' }
                    }}
                  >
                    Детальная статистика
                  </Button>
                </CardActions>
              </Card>
            </motion.div>
          </Grid>
        ))}
      </Grid>

      {/* Диалог добавления/редактирования кофейни */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle sx={{ fontFamily: 'Playfair Display' }}>
          {selectedShop ? 'Редактировать кофейню' : 'Добавить кофейню'}
        </DialogTitle>
        <DialogContent>
          <Box sx={{ pt: 2, display: 'flex', flexDirection: 'column', gap: 2 }}>
            <TextField
              fullWidth
              label="Название кофейни"
              defaultValue={selectedShop?.name || ''}
              variant="outlined"
            />
            <TextField
              fullWidth
              label="Адрес"
              defaultValue={selectedShop?.address || ''}
              variant="outlined"
            />
            <TextField
              fullWidth
              label="Телефон"
              defaultValue={selectedShop?.phone || ''}
              variant="outlined"
            />
            <TextField
              fullWidth
              label="Часы работы"
              defaultValue={selectedShop?.hours || ''}
              variant="outlined"
            />
            <TextField
              select
              fullWidth
              label="Статус"
              defaultValue={selectedShop?.status || 'active'}
              variant="outlined"
            >
              <MenuItem value="active">Активна</MenuItem>
              <MenuItem value="maintenance">На обслуживании</MenuItem>
              <MenuItem value="closed">Закрыта</MenuItem>
            </TextField>
            <TextField
              fullWidth
              label="Менеджер"
              defaultValue={selectedShop?.manager || ''}
              variant="outlined"
            />
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog} sx={{ color: '#915F25' }}>
            Отмена
          </Button>
          <Button
            onClick={handleSaveShop}
            variant="contained"
            sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
          >
            Сохранить
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default AdminShops;
EOF

# Создаем компонент Users для администратора
cat > src/pages/admin/components/Users.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Avatar,
  Chip,
  IconButton,
  TextField,
  InputAdornment,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  MenuItem,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Tabs,
  Tab,
} from '@mui/material';
import {
  Search as SearchIcon,
  FilterList as FilterIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  Person as PersonIcon,
  Email as EmailIcon,
  Phone as PhoneIcon,
  CalendarToday as CalendarIcon,
  Add as AddIcon,
  CheckCircle as CheckCircleIcon,
  Block as BlockIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const AdminUsers = () => {
  const [tabValue, setTabValue] = useState(0);
  const [search, setSearch] = useState('');
  const [openDialog, setOpenDialog] = useState(false);

  const users = [
    {
      id: 1,
      name: 'Иван Петров',
      email: 'ivan@example.com',
      phone: '+7 (999) 123-45-67',
      role: 'client',
      status: 'active',
      registration: '2024-01-15',
      orders: 24,
      totalSpent: '₽15,240',
      avatarColor: '#4caf50',
    },
    {
      id: 2,
      name: 'Мария Сидорова',
      email: 'maria@example.com',
      phone: '+7 (999) 234-56-78',
      role: 'client',
      status: 'active',
      registration: '2024-01-10',
      orders: 18,
      totalSpent: '₽12,560',
      avatarColor: '#2196f3',
    },
    {
      id: 3,
      name: 'Алексей Иванов',
      email: 'alexey@example.com',
      phone: '+7 (999) 345-67-89',
      role: 'client',
      status: 'inactive',
      registration: '2024-01-05',
      orders: 8,
      totalSpent: '₽6,890',
      avatarColor: '#ff9800',
    },
    {
      id: 4,
      name: 'Екатерина Смирнова',
      email: 'ekaterina@example.com',
      phone: '+7 (999) 456-78-90',
      role: 'client',
      status: 'active',
      registration: '2024-01-20',
      orders: 32,
      totalSpent: '₽21,450',
      avatarColor: '#9c27b0',
    },
    {
      id: 5,
      name: 'Дмитрий Козлов',
      email: 'dmitry@example.com',
      phone: '+7 (999) 567-89-01',
      role: 'client',
      status: 'active',
      registration: '2024-01-18',
      orders: 15,
      totalSpent: '₽9,870',
      avatarColor: '#f44336',
    },
    {
      id: 6,
      name: 'Артур Петросян',
      email: 'arthur@ararat.am',
      phone: '+374 99 123-45-67',
      role: 'admin',
      status: 'active',
      registration: '2024-01-01',
      orders: 0,
      totalSpent: '₽0',
      avatarColor: '#E29542',
    },
  ];

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const handleOpenDialog = () => {
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
  };

  const filteredUsers = users.filter(user => {
    const matchesSearch = user.name.toLowerCase().includes(search.toLowerCase()) ||
                         user.email.toLowerCase().includes(search.toLowerCase());
    const matchesTab = tabValue === 0 || 
                      (tabValue === 1 && user.role === 'client') ||
                      (tabValue === 2 && user.role === 'admin');
    return matchesSearch && matchesTab;
  });

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
          Управление пользователями
        </Typography>
        <Button
          variant="contained"
          startIcon={<AddIcon />}
          onClick={handleOpenDialog}
          sx={{
            backgroundColor: '#E29542',
            '&:hover': { backgroundColor: '#915F25' }
          }}
        >
          Добавить пользователя
        </Button>
      </Box>

      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <CardContent>
          <Grid container spacing={2} alignItems="center">
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                placeholder="Поиск пользователей..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <SearchIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                  },
                }}
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <Box sx={{ display: 'flex', justifyContent: 'flex-end', gap: 2 }}>
                <TextField
                  select
                  size="small"
                  defaultValue="all"
                  sx={{ minWidth: 150 }}
                >
                  <MenuItem value="all">Все статусы</MenuItem>
                  <MenuItem value="active">Активные</MenuItem>
                  <MenuItem value="inactive">Неактивные</MenuItem>
                </TextField>
                <Button
                  variant="outlined"
                  startIcon={<FilterIcon />}
                  sx={{ borderColor: '#915F25', color: '#915F25' }}
                >
                  Фильтры
                </Button>
              </Box>
            </Grid>
          </Grid>
        </CardContent>
      </Card>

      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
          <Tabs value={tabValue} onChange={handleTabChange}>
            <Tab label="Все пользователи" />
            <Tab label="Клиенты" />
            <Tab label="Администраторы" />
          </Tabs>
        </Box>
      </Card>

      <TableContainer component={Paper} sx={{ borderRadius: 3 }}>
        <Table>
          <TableHead sx={{ backgroundColor: '#f5f5f5' }}>
            <TableRow>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Пользователь</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Роль</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Статус</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Заказы</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Сумма покупок</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Дата регистрации</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Действия</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {filteredUsers.map((user) => (
              <TableRow key={user.id} hover>
                <TableCell>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                    <Avatar
                      sx={{
                        backgroundColor: user.avatarColor,
                        color: 'white',
                      }}
                    >
                      {user.name.charAt(0)}
                    </Avatar>
                    <Box>
                      <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 500 }}>
                        {user.name}
                      </Typography>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 0.5 }}>
                        <EmailIcon sx={{ fontSize: 14, color: '#915F25' }} />
                        <Typography variant="body2" sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                          {user.email}
                        </Typography>
                      </Box>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 0.5 }}>
                        <PhoneIcon sx={{ fontSize: 14, color: '#915F25' }} />
                        <Typography variant="body2" sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                          {user.phone}
                        </Typography>
                      </Box>
                    </Box>
                  </Box>
                </TableCell>
                <TableCell>
                  <Chip
                    label={user.role === 'admin' ? 'Администратор' : 'Клиент'}
                    size="small"
                    sx={{
                      backgroundColor: user.role === 'admin' ? 'rgba(226, 149, 66, 0.1)' : 'rgba(33, 150, 243, 0.1)',
                      color: user.role === 'admin' ? '#E29542' : '#2196f3',
                      fontFamily: 'Helvetica',
                    }}
                  />
                </TableCell>
                <TableCell>
                  <Chip
                    label={user.status === 'active' ? 'Активен' : 'Неактивен'}
                    size="small"
                    icon={user.status === 'active' ? <CheckCircleIcon /> : <BlockIcon />}
                    color={user.status === 'active' ? 'success' : 'default'}
                    sx={{ fontFamily: 'Helvetica' }}
                  />
                </TableCell>
                <TableCell>
                  <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 500 }}>
                    {user.orders}
                  </Typography>
                </TableCell>
                <TableCell>
                  <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 500, color: '#4caf50' }}>
                    {user.totalSpent}
                  </Typography>
                </TableCell>
                <TableCell>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                    <CalendarIcon sx={{ fontSize: 16, color: '#915F25' }} />
                    <Typography sx={{ fontFamily: 'Helvetica' }}>
                      {user.registration}
                    </Typography>
                  </Box>
                </TableCell>
                <TableCell>
                  <Box sx={{ display: 'flex', gap: 1 }}>
                    <IconButton size="small" sx={{ color: '#2196f3' }}>
                      <EditIcon fontSize="small" />
                    </IconButton>
                    <IconButton size="small" sx={{ color: '#f44336' }}>
                      <DeleteIcon fontSize="small" />
                    </IconButton>
                  </Box>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </TableContainer>

      {/* Диалог добавления пользователя */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle sx={{ fontFamily: 'Playfair Display' }}>
          Добавить пользователя
        </DialogTitle>
        <DialogContent>
          <Box sx={{ pt: 2, display: 'flex', flexDirection: 'column', gap: 2 }}>
            <TextField fullWidth label="Имя" variant="outlined" />
            <TextField fullWidth label="Email" variant="outlined" type="email" />
            <TextField fullWidth label="Телефон" variant="outlined" />
            <TextField select fullWidth label="Роль" defaultValue="client" variant="outlined">
              <MenuItem value="client">Клиент</MenuItem>
              <MenuItem value="admin">Администратор</MenuItem>
            </TextField>
            <TextField fullWidth label="Пароль" variant="outlined" type="password" />
            <TextField fullWidth label="Подтверждение пароля" variant="outlined" type="password" />
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog} sx={{ color: '#915F25' }}>
            Отмена
          </Button>
          <Button
            onClick={handleCloseDialog}
            variant="contained"
            sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
          >
            Создать
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default AdminUsers;
EOF

mkdir src/pages/client/components

cat > src/pages/client/components/Overview.jsx << 'EOF'
import React from 'react';
import {
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  Button,
} from '@mui/material';
import {
  LocalCafe as CoffeeIcon,
  History as HistoryIcon,
  Favorite as FavoriteIcon,
  Star as StarIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const ClientOverview = () => {
  const userStats = [
    { title: 'Всего заказов', value: '24', icon: <HistoryIcon />, color: '#2196f3' },
    { title: 'Избранное', value: '8', icon: <FavoriteIcon />, color: '#f44336' },
    { title: 'Бонусов', value: '1,250', icon: <StarIcon />, color: '#ff9800' },
    { title: 'Посещений', value: '47', icon: <CoffeeIcon />, color: '#4caf50' },
  ];

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Добро пожаловать!
      </Typography>

      <Grid container spacing={3} sx={{ mb: 4 }}>
        {userStats.map((stat, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
            >
              <Card
                sx={{
                  borderRadius: 3,
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                  border: '1px solid rgba(145, 95, 37, 0.1)',
                }}
              >
                <CardContent>
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                    <Box
                      sx={{
                        backgroundColor: `${stat.color}15`,
                        borderRadius: '12px',
                        p: 1.5,
                        display: 'flex',
                        alignItems: 'center',
                        justifyContent: 'center',
                      }}
                    >
                      <Box sx={{ color: stat.color, fontSize: 24 }}>
                        {stat.icon}
                      </Box>
                    </Box>
                    <Box>
                      <Typography variant="h5" sx={{ fontWeight: 'bold', fontFamily: 'Playfair Display' }}>
                        {stat.value}
                      </Typography>
                      <Typography color="text.secondary" sx={{ fontFamily: 'Helvetica', fontSize: '0.9rem' }}>
                        {stat.title}
                      </Typography>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        ))}
      </Grid>

      <Grid container spacing={3}>
        <Grid item xs={12} md={8}>
          <Card
            sx={{
              borderRadius: 3,
              boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
              border: '1px solid rgba(145, 95, 37, 0.1)',
              p: 3,
            }}
          >
            <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
              Последние заказы
            </Typography>
            <Box sx={{ textAlign: 'center', py: 4 }}>
              <CoffeeIcon sx={{ fontSize: 48, color: '#E29542', mb: 2 }} />
              <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', mb: 3 }}>
                У вас пока нет заказов
              </Typography>
              <Button
                variant="contained"
                sx={{
                  backgroundColor: '#E29542',
                  '&:hover': { backgroundColor: '#915F25' }
                }}
              >
                Сделать первый заказ
              </Button>
            </Box>
          </Card>
        </Grid>
        
        <Grid item xs={12} md={4}>
          <Card
            sx={{
              borderRadius: 3,
              boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
              border: '1px solid rgba(145, 95, 37, 0.1)',
              p: 3,
            }}
          >
            <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
              Рекомендуем попробовать
            </Typography>
            <Box sx={{ textAlign: 'center', py: 2 }}>
              <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 'bold', mb: 1 }}>
                Капучино «Гриц Кремль»
              </Typography>
              <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', mb: 2, fontSize: '0.9rem' }}>
                Классический капучино с нежной пенкой
              </Typography>
              <Button
                variant="outlined"
                size="small"
                sx={{
                  borderColor: '#915F25',
                  color: '#915F25',
                  '&:hover': { borderColor: '#E29542' }
                }}
              >
                Добавить в корзину
              </Button>
            </Box>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default ClientOverview;
EOF

# Создаем компонент Cart для клиента
cat > src/pages/client/components/Cart.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardMedia,
  CardActions,
  Button,
  IconButton,
  TextField,
  Divider,
  Chip,
  Stepper,
  Step,
  StepLabel,
  Paper,
  List,
  ListItem,
  ListItemText,
  ListItemSecondaryAction,
} from '@mui/material';
import {
  Add as AddIcon,
  Remove as RemoveIcon,
  Delete as DeleteIcon,
  ShoppingCart as CartIcon,
  LocalShipping as DeliveryIcon,
  CreditCard as PaymentIcon,
  CheckCircle as CheckCircleIcon,
  ArrowBack as ArrowBackIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';

const ClientCart = () => {
  const [activeStep, setActiveStep] = useState(0);
  const [cartItems, setCartItems] = useState([
    {
      id: 1,
      name: 'Капучино «Гриц Кремль»',
      price: 1600,
      quantity: 2,
      image: 'https://source.unsplash.com/random/200x200/?coffee,cappuccino',
      description: 'Классический капучино с нежной пенкой',
    },
    {
      id: 2,
      name: 'Эспрессо «Трифель»',
      price: 1600,
      quantity: 1,
      image: 'https://source.unsplash.com/random/200x200/?coffee,espresso',
      description: 'Насыщенный и крепкий эспрессо',
    },
    {
      id: 3,
      name: 'Тирамису',
      price: 2500,
      quantity: 1,
      image: 'https://source.unsplash.com/random/200x200/?tiramisu',
      description: 'Классический итальянский десерт',
    },
  ]);

  const navigate = useNavigate();

  const steps = ['Корзина', 'Доставка', 'Оплата', 'Подтверждение'];

  const totalPrice = cartItems.reduce((sum, item) => sum + (item.price * item.quantity), 0);
  const deliveryPrice = 500;
  const totalWithDelivery = totalPrice + deliveryPrice;

  const handleQuantityChange = (id, delta) => {
    setCartItems(prev => prev.map(item => {
      if (item.id === id) {
        const newQuantity = item.quantity + delta;
        return newQuantity > 0 ? { ...item, quantity: newQuantity } : item;
      }
      return item;
    }));
  };

  const handleRemoveItem = (id) => {
    setCartItems(prev => prev.filter(item => item.id !== id));
  };

  const handleNext = () => {
    setActiveStep((prevStep) => prevStep + 1);
  };

  const handleBack = () => {
    setActiveStep((prevStep) => prevStep - 1);
  };

  const renderStepContent = (step) => {
    switch (step) {
      case 0:
        return (
          <Grid container spacing={3}>
            <Grid item xs={12} md={8}>
              <Card sx={{ borderRadius: 3, mb: 3 }}>
                <CardContent>
                  <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                    Товары в корзине ({cartItems.length})
                  </Typography>
                  
                  {cartItems.length === 0 ? (
                    <Box sx={{ textAlign: 'center', py: 4 }}>
                      <CartIcon sx={{ fontSize: 64, color: '#E29542', mb: 2 }} />
                      <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', mb: 3 }}>
                        Ваша корзина пуста
                      </Typography>
                      <Button
                        variant="contained"
                        sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
                        onClick={() => navigate('/client/menu')}
                      >
                        Перейти в меню
                      </Button>
                    </Box>
                  ) : (
                    <List>
                      {cartItems.map((item, index) => (
                        <motion.div
                          key={item.id}
                          initial={{ opacity: 0, x: -20 }}
                          animate={{ opacity: 1, x: 0 }}
                          transition={{ duration: 0.3, delay: index * 0.1 }}
                        >
                          <ListItem
                            sx={{
                              py: 3,
                              borderBottom: '1px solid rgba(145, 95, 37, 0.1)',
                              '&:last-child': { borderBottom: 'none' }
                            }}
                          >
                            <Box sx={{ display: 'flex', alignItems: 'center', gap: 3, width: '100%' }}>
                              <Box sx={{ width: 80, height: 80, borderRadius: 2, overflow: 'hidden' }}>
                                <img
                                  src={item.image}
                                  alt={item.name}
                                  style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                                />
                              </Box>
                              
                              <Box sx={{ flexGrow: 1 }}>
                                <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 600, mb: 0.5 }}>
                                  {item.name}
                                </Typography>
                                <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', fontSize: '0.9rem', mb: 1 }}>
                                  {item.description}
                                </Typography>
                                <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, color: '#4caf50' }}>
                                  {item.price.toLocaleString('ru-RU')} AMD
                                </Typography>
                              </Box>
                              
                              <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                <IconButton
                                  size="small"
                                  onClick={() => handleQuantityChange(item.id, -1)}
                                  sx={{ border: '1px solid #915F25', color: '#915F25' }}
                                >
                                  <RemoveIcon fontSize="small" />
                                </IconButton>
                                
                                <Typography sx={{ minWidth: 40, textAlign: 'center', fontFamily: 'Helvetica' }}>
                                  {item.quantity}
                                </Typography>
                                
                                <IconButton
                                  size="small"
                                  onClick={() => handleQuantityChange(item.id, 1)}
                                  sx={{ border: '1px solid #915F25', color: '#915F25' }}
                                >
                                  <AddIcon fontSize="small" />
                                </IconButton>
                              </Box>
                              
                              <Typography sx={{ minWidth: 100, textAlign: 'right', fontFamily: 'Helvetica', fontWeight: 600 }}>
                                {(item.price * item.quantity).toLocaleString('ru-RU')} AMD
                              </Typography>
                              
                              <IconButton
                                onClick={() => handleRemoveItem(item.id)}
                                sx={{ color: '#f44336' }}
                              >
                                <DeleteIcon />
                              </IconButton>
                            </Box>
                          </ListItem>
                        </motion.div>
                      ))}
                    </List>
                  )}
                </CardContent>
              </Card>
              
              <Button
                startIcon={<ArrowBackIcon />}
                onClick={() => navigate('/client/menu')}
                sx={{ color: '#915F25' }}
              >
                Вернуться к меню
              </Button>
            </Grid>
            
            <Grid item xs={12} md={4}>
              <Card sx={{ borderRadius: 3, position: 'sticky', top: 20 }}>
                <CardContent>
                  <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                    Итого
                  </Typography>
                  
                  <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography sx={{ fontFamily: 'Helvetica' }}>Товары:</Typography>
                      <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>
                        {totalPrice.toLocaleString('ru-RU')} AMD
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography sx={{ fontFamily: 'Helvetica' }}>Доставка:</Typography>
                      <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>
                        {deliveryPrice.toLocaleString('ru-RU')} AMD
                      </Typography>
                    </Box>
                    
                    <Divider />
                    
                    <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 700, fontSize: '1.2rem' }}>
                        Итого:
                      </Typography>
                      <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 700, fontSize: '1.2rem', color: '#4caf50' }}>
                        {totalWithDelivery.toLocaleString('ru-RU')} AMD
                      </Typography>
                    </Box>
                    
                    <Chip
                      label="У вас есть 1,250 бонусов"
                      color="warning"
                      sx={{ mt: 2, fontFamily: 'Helvetica' }}
                    />
                    
                    <Button
                      fullWidth
                      variant="contained"
                      size="large"
                      disabled={cartItems.length === 0}
                      onClick={handleNext}
                      sx={{
                        mt: 2,
                        py: 1.5,
                        backgroundColor: '#E29542',
                        '&:hover': { backgroundColor: '#915F25' },
                        '&:disabled': { backgroundColor: 'rgba(226, 149, 66, 0.5)' }
                      }}
                    >
                      Оформить заказ
                    </Button>
                    
                    <Typography sx={{ mt: 2, fontFamily: 'Helvetica', fontSize: '0.8rem', color: 'text.secondary', textAlign: 'center' }}>
                      Нажимая на кнопку, вы соглашаетесь с условиями обработки персональных данных
                    </Typography>
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          </Grid>
        );
        
      case 1:
        return (
          <Grid container spacing={3}>
            <Grid item xs={12} md={8}>
              <Card sx={{ borderRadius: 3, p: 3 }}>
                <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                  Информация о доставке
                </Typography>
                
                <Grid container spacing={3}>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Адрес"
                      placeholder="Укажите адрес доставки"
                      variant="outlined"
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Квартира/Офис"
                      placeholder="№"
                      variant="outlined"
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Подъезд"
                      placeholder="№"
                      variant="outlined"
                    />
                  </Grid>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Этаж"
                      placeholder="№"
                      variant="outlined"
                    />
                  </Grid>
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Комментарий для курьера"
                      placeholder="Например: код домофона, ориентир и т.д."
                      variant="outlined"
                      multiline
                      rows={3}
                    />
                  </Grid>
                  <Grid item xs={12}>
                    <Typography variant="subtitle1" sx={{ mb: 2, fontFamily: 'Helvetica', fontWeight: 600 }}>
                      Время доставки
                    </Typography>
                    <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                      {['Как можно скорее', '10:00-12:00', '12:00-14:00', '14:00-16:00', '16:00-18:00', '18:00-20:00'].map((time) => (
                        <Chip
                          key={time}
                          label={time}
                          onClick={() => {}}
                          sx={{ fontFamily: 'Helvetica' }}
                        />
                      ))}
                    </Box>
                  </Grid>
                </Grid>
              </Card>
            </Grid>
            
            <Grid item xs={12} md={4}>
              <Card sx={{ borderRadius: 3, p: 3 }}>
                <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                  Сводка заказа
                </Typography>
                
                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
                  {cartItems.map(item => (
                    <Box key={item.id} sx={{ display: 'flex', justifyContent: 'space-between' }}>
                      <Typography sx={{ fontFamily: 'Helvetica' }}>
                        {item.name} × {item.quantity}
                      </Typography>
                      <Typography sx={{ fontFamily: 'Helvetica' }}>
                        {(item.price * item.quantity).toLocaleString('ru-RU')} AMD
                      </Typography>
                    </Box>
                  ))}
                  
                  <Divider />
                  
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Итого:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, color: '#4caf50' }}>
                      {totalWithDelivery.toLocaleString('ru-RU')} AMD
                    </Typography>
                  </Box>
                </Box>
              </Card>
            </Grid>
          </Grid>
        );
        
      case 2:
        return (
          <Grid container spacing={3}>
            <Grid item xs={12} md={8}>
              <Card sx={{ borderRadius: 3, p: 3 }}>
                <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                  Способ оплаты
                </Typography>
                
                <Grid container spacing={3}>
                  <Grid item xs={12}>
                    <Box sx={{ display: 'flex', gap: 2, mb: 3 }}>
                      {['Картой онлайн', 'Наличными', 'Картой курьеру'].map((method) => (
                        <Chip
                          key={method}
                          label={method}
                          onClick={() => {}}
                          sx={{ fontFamily: 'Helvetica' }}
                        />
                      ))}
                    </Box>
                  </Grid>
                  
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Номер карты"
                      placeholder="0000 0000 0000 0000"
                      variant="outlined"
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Срок действия"
                      placeholder="MM/YY"
                      variant="outlined"
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="CVV"
                      placeholder="000"
                      variant="outlined"
                    />
                  </Grid>
                  
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Имя держателя карты"
                      placeholder="IVAN PETROV"
                      variant="outlined"
                    />
                  </Grid>
                </Grid>
              </Card>
            </Grid>
            
            <Grid item xs={12} md={4}>
              <Card sx={{ borderRadius: 3, p: 3 }}>
                <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                  Детали оплаты
                </Typography>
                
                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Сумма заказа:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>
                      {totalPrice.toLocaleString('ru-RU')} AMD
                    </Typography>
                  </Box>
                  
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Доставка:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>
                      {deliveryPrice.toLocaleString('ru-RU')} AMD
                    </Typography>
                  </Box>
                  
                  <Divider />
                  
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>К оплате:</Typography>
                    <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 700, color: '#4caf50' }}>
                      {totalWithDelivery.toLocaleString('ru-RU')} AMD
                    </Typography>
                  </Box>
                  
                  <Chip
                    label="Использовать 500 бонусов"
                    color="warning"
                    onClick={() => {}}
                    sx={{ mt: 2, fontFamily: 'Helvetica' }}
                  />
                </Box>
              </Card>
            </Grid>
          </Grid>
        );
        
      case 3:
        return (
          <Box sx={{ textAlign: 'center', py: 8 }}>
            <CheckCircleIcon sx={{ fontSize: 80, color: '#4caf50', mb: 3 }} />
            
            <Typography variant="h4" sx={{ mb: 2, fontFamily: 'Playfair Display' }}>
              Заказ успешно оформлен!
            </Typography>
            
            <Typography sx={{ mb: 4, fontFamily: 'Helvetica', color: 'text.secondary', maxWidth: 600, mx: 'auto' }}>
              Ваш заказ №2456 принят в обработку. Курьер свяжется с вами за 30 минут до доставки.
              Вы получили 125 бонусов за этот заказ.
            </Typography>
            
            <Box sx={{ maxWidth: 400, mx: 'auto', textAlign: 'left', mb: 4 }}>
              <Paper sx={{ p: 3, borderRadius: 3 }}>
                <Typography variant="h6" sx={{ mb: 2, fontFamily: 'Playfair Display' }}>
                  Детали заказа
                </Typography>
                
                <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Номер заказа:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>#2456</Typography>
                  </Box>
                  
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Сумма:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, color: '#4caf50' }}>
                      {totalWithDelivery.toLocaleString('ru-RU')} AMD
                    </Typography>
                  </Box>
                  
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Статус:</Typography>
                    <Chip label="В обработке" color="info" size="small" />
                  </Box>
                  
                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Время доставки:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Как можно скорее</Typography>
                  </Box>
                </Box>
              </Paper>
            </Box>
            
            <Box sx={{ display: 'flex', gap: 2, justifyContent: 'center' }}>
              <Button
                variant="outlined"
                sx={{ borderColor: '#915F25', color: '#915F25' }}
                onClick={() => navigate('/client/orders')}
              >
                Мои заказы
              </Button>
              <Button
                variant="contained"
                sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
                onClick={() => navigate('/client/menu')}
              >
                Новый заказ
              </Button>
            </Box>
          </Box>
        );
        
      default:
        return null;
    }
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Оформление заказа
      </Typography>

      <Stepper activeStep={activeStep} sx={{ mb: 6 }}>
        {steps.map((label) => (
          <Step key={label}>
            <StepLabel sx={{ fontFamily: 'Helvetica' }}>{label}</StepLabel>
          </Step>
        ))}
      </Stepper>

      {renderStepContent(activeStep)}

      {activeStep < 3 && activeStep > 0 && (
        <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 4 }}>
          <Button
            onClick={handleBack}
            sx={{ color: '#915F25' }}
          >
            Назад
          </Button>
          
          <Button
            variant="contained"
            onClick={handleNext}
            sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
          >
            {activeStep === 2 ? 'Оплатить' : 'Продолжить'}
          </Button>
        </Box>
      )}
    </Box>
  );
};

export default ClientCart;
EOF

# Создаем компонент Orders для клиента
cat > src/pages/client/components/Orders.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Chip,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  IconButton,
  Tabs,
  Tab,
  Avatar,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  List,
  ListItem,
  ListItemText,
} from '@mui/material';
import {
  ExpandMore as ExpandMoreIcon,
  Visibility as ViewIcon,
  Repeat as RepeatIcon,
  Star as StarIcon,
  Store as StoreIcon,
  LocalShipping as DeliveryIcon,
  CheckCircle as CheckCircleIcon,
  AccessTime as TimeIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const ClientOrders = () => {
  const [tabValue, setTabValue] = useState(0);

  const orders = [
    {
      id: 'ORD-2456',
      date: '2024-01-15 14:30',
      status: 'delivered',
      total: '₽5,700',
      items: [
        { name: 'Капучино «Гриц Кремль»', quantity: 2, price: '₽1,600' },
        { name: 'Эспрессо «Трифель»', quantity: 1, price: '₽1,600' },
        { name: 'Тирамису', quantity: 1, price: '₽2,500' },
      ],
      delivery: 'Ереван, ул. Давида Анахита, д.4',
      coffeeShop: 'Арарат Центральный',
      rating: 5,
    },
    {
      id: 'ORD-2455',
      date: '2024-01-14 18:15',
      status: 'preparing',
      total: '₽3,200',
      items: [
        { name: 'Латте', quantity: 2, price: '₽1,600' },
      ],
      delivery: 'Ереван, ул. Ереванская Кочара, д.19',
      coffeeShop: 'Арарат Западный',
      rating: null,
    },
    {
      id: 'ORD-2454',
      date: '2024-01-13 12:45',
      status: 'delivered',
      total: '₽4,800',
      items: [
        { name: 'Капучино «Гриц Кремль»', quantity: 1, price: '₽1,600' },
        { name: 'Спецэтит «Сказка Востока»', quantity: 1, price: '₽1,800' },
        { name: 'Чизкейк', quantity: 1, price: '₽1,400' },
      ],
      delivery: 'Ереван, ул. Туманяна, д.12',
      coffeeShop: 'Арарат Северный',
      rating: 4,
    },
    {
      id: 'ORD-2453',
      date: '2024-01-12 16:20',
      status: 'cancelled',
      total: '₽2,200',
      items: [
        { name: 'Эспрессо «Трифель»', quantity: 1, price: '₽1,600' },
        { name: 'Черный чай', quantity: 1, price: '₽600' },
      ],
      delivery: 'Ереван, ул. Маштоца, д.25',
      coffeeShop: 'Арарат Восточный',
      rating: null,
    },
  ];

  const statusConfig = {
    delivered: { label: 'Доставлен', color: 'success', icon: <CheckCircleIcon /> },
    preparing: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    cancelled: { label: 'Отменен', color: 'error', icon: <TimeIcon /> },
  };

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const filteredOrders = orders.filter(order => {
    if (tabValue === 0) return true;
    if (tabValue === 1) return order.status === 'delivered';
    if (tabValue === 2) return order.status === 'preparing';
    if (tabValue === 3) return order.status === 'cancelled';
    return true;
  });

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        История заказов
      </Typography>

      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
          <Tabs value={tabValue} onChange={handleTabChange}>
            <Tab label="Все заказы" />
            <Tab label="Доставленные" />
            <Tab label="В процессе" />
            <Tab label="Отмененные" />
          </Tabs>
        </Box>
      </Card>

      {filteredOrders.length === 0 ? (
        <Box sx={{ textAlign: 'center', py: 8 }}>
          <StoreIcon sx={{ fontSize: 64, color: '#E29542', mb: 3 }} />
          <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', mb: 3 }}>
            У вас пока нет заказов
          </Typography>
          <Button
            variant="contained"
            sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
          >
            Сделать первый заказ
          </Button>
        </Box>
      ) : (
        <Grid container spacing={3}>
          {filteredOrders.map((order, index) => (
            <Grid item xs={12} key={order.id}>
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: index * 0.1 }}
              >
                <Card sx={{ borderRadius: 3 }}>
                  <CardContent>
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 3 }}>
                      <Box>
                        <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700, mb: 1 }}>
                          Заказ {order.id}
                        </Typography>
                        <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                          {order.date}
                        </Typography>
                      </Box>
                      
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                        <Chip
                          icon={statusConfig[order.status].icon}
                          label={statusConfig[order.status].label}
                          color={statusConfig[order.status].color}
                          sx={{ fontFamily: 'Helvetica' }}
                        />
                        <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 700, color: '#4caf50' }}>
                          {order.total}
                        </Typography>
                      </Box>
                    </Box>

                    <Accordion sx={{ boxShadow: 'none', '&:before': { display: 'none' } }}>
                      <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                        <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>
                          Детали заказа ({order.items.length} товаров)
                        </Typography>
                      </AccordionSummary>
                      
                      <AccordionDetails>
                        <Grid container spacing={3}>
                          <Grid item xs={12} md={6}>
                            <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, mb: 2 }}>
                              Состав заказа
                            </Typography>
                            <List>
                              {order.items.map((item, idx) => (
                                <ListItem key={idx} sx={{ py: 1 }}>
                                  <ListItemText
                                    primary={item.name}
                                    secondary={`${item.quantity} × ${item.price}`}
                                    primaryTypographyProps={{ fontFamily: 'Helvetica' }}
                                    secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                                  />
                                </ListItem>
                              ))}
                            </List>
                          </Grid>
                          
                          <Grid item xs={12} md={6}>
                            <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, mb: 2 }}>
                              Информация о доставке
                            </Typography>
                            
                            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
                              <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                <StoreIcon sx={{ color: '#915F25' }} />
                                <Typography sx={{ fontFamily: 'Helvetica' }}>
                                  {order.coffeeShop}
                                </Typography>
                              </Box>
                              
                              <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                <DeliveryIcon sx={{ color: '#915F25' }} />
                                <Typography sx={{ fontFamily: 'Helvetica' }}>
                                  {order.delivery}
                                </Typography>
                              </Box>
                              
                              {order.rating && (
                                <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                  <StarIcon sx={{ color: '#ff9800' }} />
                                  <Typography sx={{ fontFamily: 'Helvetica' }}>
                                    Оценка: {order.rating}/5
                                  </Typography>
                                </Box>
                              )}
                            </Box>
                          </Grid>
                        </Grid>
                      </AccordionDetails>
                    </Accordion>

                    <Box sx={{ display: 'flex', justifyContent: 'flex-end', gap: 2, mt: 3 }}>
                      {order.status === 'delivered' && !order.rating && (
                        <Button
                          variant="outlined"
                          startIcon={<StarIcon />}
                          sx={{ borderColor: '#915F25', color: '#915F25' }}
                        >
                          Оценить заказ
                        </Button>
                      )}
                      
                      {order.status === 'delivered' && (
                        <Button
                          variant="outlined"
                          startIcon={<RepeatIcon />}
                          sx={{ borderColor: '#915F25', color: '#915F25' }}
                        >
                          Повторить заказ
                        </Button>
                      )}
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            </Grid>
          ))}
        </Grid>
      )}

      {filteredOrders.length > 0 && (
        <Box sx={{ mt: 4, display: 'flex', justifyContent: 'center' }}>
          <Button
            variant="outlined"
            sx={{ borderColor: '#915F25', color: '#915F25' }}
          >
            Показать больше
          </Button>
        </Box>
      )}
    </Box>
  );
};

export default ClientOrders;
EOF

# Создаем компонент Profile для клиента
cat > src/pages/client/components/Profile.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Avatar,
  TextField,
  Button,
  Divider,
  Chip,
  Tab,
  Tabs,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Switch,
  IconButton,
} from '@mui/material';
import {
  Person as PersonIcon,
  Email as EmailIcon,
  Phone as PhoneIcon,
  LocationOn as LocationIcon,
  CalendarToday as CalendarIcon,
  Star as StarIcon,
  Edit as EditIcon,
  Save as SaveIcon,
  Notifications as NotificationsIcon,
  Security as SecurityIcon,
  Favorite as FavoriteIcon,
  History as HistoryIcon,
  CreditCard as CreditCardIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

const ClientProfile = () => {
  const [tabValue, setTabValue] = useState(0);
  const [isEditing, setIsEditing] = useState(false);
  const [userData, setUserData] = useState({
    firstName: 'Иван',
    lastName: 'Петров',
    email: 'ivan@example.com',
    phone: '+7 (999) 123-45-67',
    birthDate: '1990-05-15',
    address: 'Ереван, ул. Давида Анахита, д.4, кв.12',
    notifications: true,
    newsletter: true,
  });

  const stats = [
    { label: 'Всего заказов', value: '24', icon: <HistoryIcon />, color: '#2196f3' },
    { label: 'Бонусов', value: '1,250', icon: <StarIcon />, color: '#ff9800' },
    { label: 'Избранное', value: '8', icon: <FavoriteIcon />, color: '#f44336' },
    { label: 'Сумма покупок', value: '₽45,240', icon: <CreditCardIcon />, color: '#4caf50' },
  ];

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const handleEditToggle = () => {
    setIsEditing(!isEditing);
  };

  const handleSave = () => {
    // Логика сохранения данных
    setIsEditing(false);
  };

  const handleInputChange = (field, value) => {
    setUserData(prev => ({ ...prev, [field]: value }));
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Мой профиль
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={4}>
          <Card sx={{ borderRadius: 3, mb: 3 }}>
            <CardContent sx={{ textAlign: 'center' }}>
              <Avatar
                sx={{
                  width: 120,
                  height: 120,
                  backgroundColor: '#E29542',
                  fontSize: '3rem',
                  mx: 'auto',
                  mb: 3,
                  border: '4px solid #915F25',
                }}
              >
                {userData.firstName.charAt(0)}
              </Avatar>
              
              <Typography variant="h5" sx={{ fontFamily: 'Playfair Display', fontWeight: 700, mb: 1 }}>
                {userData.firstName} {userData.lastName}
              </Typography>
              
              <Chip
                label="Премиум клиент"
                color="warning"
                size="small"
                sx={{ mb: 3, fontFamily: 'Helvetica' }}
              />
              
              <Box sx={{ display: 'flex', justifyContent: 'center', gap: 2 }}>
                <IconButton
                  onClick={handleEditToggle}
                  sx={{ 
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    color: '#E29542',
                    '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.2)' }
                  }}
                >
                  <EditIcon />
                </IconButton>
                
                {isEditing && (
                  <IconButton
                    onClick={handleSave}
                    sx={{ 
                      backgroundColor: '#E29542',
                      color: 'white',
                      '&:hover': { backgroundColor: '#915F25' }
                    }}
                  >
                    <SaveIcon />
                  </IconButton>
                )}
              </Box>
            </CardContent>
          </Card>

          <Card sx={{ borderRadius: 3 }}>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                Статистика
              </Typography>
              
              <Grid container spacing={2}>
                {stats.map((stat, index) => (
                  <Grid item xs={6} key={index}>
                    <motion.div
                      initial={{ opacity: 0, scale: 0.9 }}
                      animate={{ opacity: 1, scale: 1 }}
                      transition={{ duration: 0.3, delay: index * 0.1 }}
                    >
                      <Box sx={{ textAlign: 'center', p: 2, borderRadius: 2, backgroundColor: 'rgba(145, 95, 37, 0.05)' }}>
                        <Box sx={{ color: stat.color, mb: 1 }}>
                          {stat.icon}
                        </Box>
                        <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>
                          {stat.value}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                          {stat.label}
                        </Typography>
                      </Box>
                    </motion.div>
                  </Grid>
                ))}
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={8}>
          <Card sx={{ borderRadius: 3, mb: 3 }}>
            <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
              <Tabs value={tabValue} onChange={handleTabChange}>
                <Tab label="Основное" icon={<PersonIcon />} iconPosition="start" />
                <Tab label="Настройки" icon={<NotificationsIcon />} iconPosition="start" />
                <Tab label="Безопасность" icon={<SecurityIcon />} iconPosition="start" />
              </Tabs>
            </Box>
            
            <CardContent>
              {tabValue === 0 && (
                <Grid container spacing={3}>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Имя"
                      value={userData.firstName}
                      onChange={(e) => handleInputChange('firstName', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <PersonIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Фамилия"
                      value={userData.lastName}
                      onChange={(e) => handleInputChange('lastName', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <PersonIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Email"
                      value={userData.email}
                      onChange={(e) => handleInputChange('email', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <EmailIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Телефон"
                      value={userData.phone}
                      onChange={(e) => handleInputChange('phone', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <PhoneIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Дата рождения"
                      type="date"
                      value={userData.birthDate}
                      onChange={(e) => handleInputChange('birthDate', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <CalendarIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Адрес"
                      value={userData.address}
                      onChange={(e) => handleInputChange('address', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <LocationIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                </Grid>
              )}
              
              {tabValue === 1 && (
                <List>
                  <ListItem>
                    <ListItemIcon>
                      <NotificationsIcon sx={{ color: '#915F25' }} />
                    </ListItemIcon>
                    <ListItemText
                      primary="Уведомления"
                      secondary="Получать уведомления о статусе заказов"
                      primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 600 }}
                      secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    />
                    <Switch
                      checked={userData.notifications}
                      onChange={(e) => handleInputChange('notifications', e.target.checked)}
                      color="warning"
                    />
                  </ListItem>
                  
                  <ListItem>
                    <ListItemIcon>
                      <EmailIcon sx={{ color: '#915F25' }} />
                    </ListItemIcon>
                    <ListItemText
                      primary="Email рассылка"
                      secondary="Получать новости и специальные предложения"
                      primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 600 }}
                      secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    />
                    <Switch
                      checked={userData.newsletter}
                      onChange={(e) => handleInputChange('newsletter', e.target.checked)}
                      color="warning"
                    />
                  </ListItem>
                </List>
              )}
              
              {tabValue === 2 && (
                <Grid container spacing={3}>
                  <Grid item xs={12}>
                    <Typography variant="h6" sx={{ mb: 2, fontFamily: 'Playfair Display' }}>
                      Смена пароля
                    </Typography>
                  </Grid>
                  
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Текущий пароль"
                      type="password"
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Новый пароль"
                      type="password"
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Подтверждение пароля"
                      type="password"
                    />
                  </Grid>
                  
                  <Grid item xs={12}>
                    <Button
                      variant="contained"
                      sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
                    >
                      Обновить пароль
                    </Button>
                  </Grid>
                </Grid>
              )}
            </CardContent>
          </Card>

          <Card sx={{ borderRadius: 3 }}>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                Бонусная программа
              </Typography>
              
              <Box sx={{ display: 'flex', alignItems: 'center', gap: 3, mb: 3 }}>
                <Box sx={{ textAlign: 'center' }}>
                  <Typography variant="h2" sx={{ fontFamily: 'Playfair Display', fontWeight: 700, color: '#E29542' }}>
                    1,250
                  </Typography>
                  <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                    бонусов
                  </Typography>
                </Box>
                
                <Box sx={{ flexGrow: 1 }}>
                  <Typography sx={{ fontFamily: 'Helvetica', mb: 1 }}>
                    До следующего уровня: <strong>750 бонусов</strong>
                  </Typography>
                  <Box sx={{ height: 8, backgroundColor: '#e0e0e0', borderRadius: 4, overflow: 'hidden' }}>
                    <Box sx={{ width: '62.5%', height: '100%', backgroundColor: '#E29542' }} />
                  </Box>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 0.5 }}>
                    <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>Премиум</Typography>
                    <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>Gold (2000 бонусов)</Typography>
                  </Box>
                </Box>
              </Box>
              
              <Divider sx={{ my: 3 }} />
              
              <Typography variant="subtitle1" sx={{ mb: 2, fontFamily: 'Helvetica', fontWeight: 600 }}>
                Как получить бонусы:
              </Typography>
              
              <List>
                <ListItem sx={{ py: 1 }}>
                  <ListItemIcon>
                    <StarIcon sx={{ color: '#ff9800' }} />
                  </ListItemIcon>
                  <ListItemText
                    primary="50 бонусов за каждый заказ"
                    secondary="Начисляются после подтверждения доставки"
                    primaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    secondaryTypographyProps={{ fontFamily: 'Helvetica', fontSize: '0.8rem' }}
                  />
                </ListItem>
                
                <ListItem sx={{ py: 1 }}>
                  <ListItemIcon>
                    <StarIcon sx={{ color: '#ff9800' }} />
                  </ListItemIcon>
                  <ListItemText
                    primary="Двойные бонусы в день рождения"
                    secondary="Действует в течение недели после дня рождения"
                    primaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    secondaryTypographyProps={{ fontFamily: 'Helvetica', fontSize: '0.8rem' }}
                  />
                </ListItem>
                
                <ListItem sx={{ py: 1 }}>
                  <ListItemIcon>
                    <StarIcon sx={{ color: '#ff9800' }} />
                  </ListItemIcon>
                  <ListItemText
                    primary="Бонус за отзыв"
                    secondary="25 бонусов за каждый оставленный отзыв"
                    primaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    secondaryTypographyProps={{ fontFamily: 'Helvetica', fontSize: '0.8rem' }}
                  />
                </ListItem>
              </List>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default ClientProfile;
EOF

# Создаем компонент Menu для клиента
cat > src/pages/client/components/Menu.jsx << 'EOF'
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardMedia,
  CardActions,
  Button,
  Chip,
  TextField,
  InputAdornment,
  Tabs,
  Tab,
  IconButton,
  Badge,
  Drawer,
  List,
  ListItem,
  ListItemText,
  Divider,
  Accordion,
  AccordionSummary,
  AccordionDetails,
} from '@mui/material';
import {
  Search as SearchIcon,
  FilterList as FilterIcon,
  Add as AddIcon,
  Remove as RemoveIcon,
  Favorite as FavoriteIcon,
  FavoriteBorder as FavoriteBorderIcon,
  ShoppingCart as CartIcon,
  ExpandMore as ExpandMoreIcon,
  LocalCafe as CoffeeIcon,
  Cake as DessertIcon,
  LocalDrink as DrinkIcon,
  Restaurant as FoodIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';

const ClientMenu = () => {
  const [tabValue, setTabValue] = useState(0);
  const [search, setSearch] = useState('');
  const [cartDrawerOpen, setCartDrawerOpen] = useState(false);
  const [favorites, setFavorites] = useState([1, 3]);
  const [cartItems, setCartItems] = useState([
    { id: 1, quantity: 2 },
    { id: 2, quantity: 1 },
  ]);

  const navigate = useNavigate();

  const menuItems = [
    {
      id: 1,
      name: 'Капучино «Гриц Кремль»',
      category: 'coffee',
      price: 1600,
      description: 'Классический капучино с нежной пенкой',
      volume: '250 мл',
      image: 'https://source.unsplash.com/random/300x200/?coffee,cappuccino',
      popular: true,
    },
    {
      id: 2,
      name: 'Эспрессо «Трифель»',
      category: 'coffee',
      price: 1600,
      description: 'Насыщенный и крепкий эспрессо',
      volume: '150 мл',
      image: 'https://source.unsplash.com/random/300x200/?coffee,espresso',
      popular: true,
    },
    {
      id: 3,
      name: 'Спецэтит «Сказка Востока»',
      category: 'coffee',
      price: 1800,
      description: 'Авторский напиток с восточными специями',
      volume: '200 мл',
      image: 'https://source.unsplash.com/random/300x200/?coffee,spices',
      popular: true,
    },
    {
      id: 4,
      name: 'Латте',
      category: 'coffee',
      price: 1700,
      description: 'Нежный латте с молочной пенкой',
      volume: '300 мл',
      image: 'https://source.unsplash.com/random/300x200/?coffee,latte',
      popular: false,
    },
    {
      id: 5,
      name: 'Черный чай',
      category: 'tea',
      price: 1000,
      description: 'Классический черный чай',
      volume: '250 мл',
      image: 'https://source.unsplash.com/random/300x200/?tea',
      popular: false,
    },
    {
      id: 6,
      name: 'Зеленый чай',
      category: 'tea',
      price: 1100,
      description: 'Освежающий зеленый чай',
      volume: '250 мл',
      image: 'https://source.unsplash.com/random/300x200/?green,tea',
      popular: false,
    },
    {
      id: 7,
      name: 'Тирамису',
      category: 'dessert',
      price: 2500,
      description: 'Классический итальянский десерт',
      image: 'https://source.unsplash.com/random/300x200/?tiramisu',
      popular: true,
    },
    {
      id: 8,
      name: 'Чизкейк',
      category: 'dessert',
      price: 2400,
      description: 'Нежный чизкейк с ягодным соусом',
      image: 'https://source.unsplash.com/random/300x200/?cheesecake',
      popular: true,
    },
  ];

  const categories = [
    { label: 'Все', value: 'all' },
    { label: 'Кофе', value: 'coffee', icon: <CoffeeIcon /> },
    { label: 'Чай', value: 'tea', icon: <DrinkIcon /> },
    { label: 'Десерты', value: 'dessert', icon: <DessertIcon /> },
    { label: 'Выпечка', value: 'bakery', icon: <FoodIcon /> },
  ];

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const handleToggleFavorite = (id) => {
    setFavorites(prev => 
      prev.includes(id) 
        ? prev.filter(favId => favId !== id)
        : [...prev, id]
    );
  };

  const handleAddToCart = (item) => {
    const existingItem = cartItems.find(cartItem => cartItem.id === item.id);
    
    if (existingItem) {
      setCartItems(prev => 
        prev.map(cartItem =>
          cartItem.id === item.id
            ? { ...cartItem, quantity: cartItem.quantity + 1 }
            : cartItem
        )
      );
    } else {
      setCartItems(prev => [...prev, { id: item.id, quantity: 1 }]);
    }
  };

  const handleRemoveFromCart = (id) => {
    setCartItems(prev => 
      prev.map(cartItem =>
        cartItem.id === id && cartItem.quantity > 1
          ? { ...cartItem, quantity: cartItem.quantity - 1 }
          : cartItem
      ).filter(cartItem => cartItem.quantity > 0)
    );
  };

  const getCartItemCount = (id) => {
    const cartItem = cartItems.find(item => item.id === id);
    return cartItem ? cartItem.quantity : 0;
  };

  const getTotalCartItems = () => {
    return cartItems.reduce((total, item) => total + item.quantity, 0);
  };

  const filteredItems = menuItems.filter(item => {
    const matchesSearch = item.name.toLowerCase().includes(search.toLowerCase()) ||
                         item.description.toLowerCase().includes(search.toLowerCase());
    const matchesCategory = tabValue === 0 || item.category === categories[tabValue].value;
    return matchesSearch && matchesCategory;
  });

  const cartTotal = cartItems.reduce((total, cartItem) => {
    const menuItem = menuItems.find(item => item.id === cartItem.id);
    return total + (menuItem?.price || 0) * cartItem.quantity;
  }, 0);

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
          Меню
        </Typography>
        
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
          <TextField
            placeholder="Поиск в меню..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            size="small"
            sx={{ width: 300 }}
            InputProps={{
              startAdornment: (
                <InputAdornment position="start">
                  <SearchIcon sx={{ color: '#915F25' }} />
                </InputAdornment>
              ),
            }}
          />
          
          <IconButton
            onClick={() => setCartDrawerOpen(true)}
            sx={{ 
              backgroundColor: 'rgba(226, 149, 66, 0.1)',
              color: '#E29542',
              '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.2)' }
            }}
          >
            <Badge badgeContent={getTotalCartItems()} color="error">
              <CartIcon />
            </Badge>
          </IconButton>
        </Box>
      </Box>

      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <Tabs value={tabValue} onChange={handleTabChange} variant="scrollable">
          {categories.map((category, index) => (
            <Tab
              key={category.value}
              label={category.label}
              icon={category.icon}
              iconPosition="start"
              sx={{ fontFamily: 'Helvetica' }}
            />
          ))}
        </Tabs>
      </Card>

      <Grid container spacing={3}>
        {filteredItems.map((item, index) => {
          const cartCount = getCartItemCount(item.id);
          const isFavorite = favorites.includes(item.id);
          
          return (
            <Grid item xs={12} sm={6} md={4} lg={3} key={item.id}>
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: index * 0.05 }}
                whileHover={{ y: -5 }}
              >
                <Card
                  sx={{
                    borderRadius: 3,
                    boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                    border: '1px solid rgba(145, 95, 37, 0.1)',
                    height: '100%',
                    display: 'flex',
                    flexDirection: 'column',
                  }}
                >
                  <Box sx={{ position: 'relative' }}>
                    <CardMedia
                      component="img"
                      height="160"
                      image={item.image}
                      alt={item.name}
                      sx={{ objectFit: 'cover' }}
                    />
                    
                    {item.popular && (
                      <Chip
                        label="Популярное"
                        color="warning"
                        size="small"
                        sx={{ position: 'absolute', top: 10, right: 10 }}
                      />
                    )}
                    
                    <IconButton
                      onClick={() => handleToggleFavorite(item.id)}
                      sx={{
                        position: 'absolute',
                        top: 10,
                        left: 10,
                        backgroundColor: 'rgba(255, 255, 255, 0.9)',
                        '&:hover': { backgroundColor: 'white' }
                      }}
                    >
                      {isFavorite ? (
                        <FavoriteIcon sx={{ color: '#f44336' }} />
                      ) : (
                        <FavoriteBorderIcon sx={{ color: '#915F25' }} />
                      )}
                    </IconButton>
                  </Box>
                  
                  <CardContent sx={{ flexGrow: 1 }}>
                    <Typography
                      variant="h6"
                      sx={{
                        fontFamily: 'Playfair Display',
                        fontWeight: 700,
                        mb: 1,
                        lineHeight: 1.3,
                      }}
                    >
                      {item.name}
                    </Typography>
                    
                    <Typography
                      sx={{
                        fontFamily: 'Helvetica',
                        color: 'text.secondary',
                        fontSize: '0.9rem',
                        mb: 2,
                        lineHeight: 1.4,
                      }}
                    >
                      {item.description}
                    </Typography>
                    
                    {item.volume && (
                      <Chip
                        label={item.volume}
                        size="small"
                        sx={{
                          backgroundColor: 'rgba(145, 95, 37, 0.1)',
                          color: '#915F25',
                          fontFamily: 'Helvetica',
                          mb: 2,
                        }}
                      />
                    )}
                    
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <Typography
                        sx={{
                          fontFamily: 'Playfair Display',
                          fontWeight: 700,
                          color: '#E29542',
                          fontSize: '1.2rem',
                        }}
                      >
                        {item.price.toLocaleString('ru-RU')} AMD
                      </Typography>
                      
                      {cartCount > 0 ? (
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                          <IconButton
                            size="small"
                            onClick={() => handleRemoveFromCart(item.id)}
                            sx={{ 
                              border: '1px solid #915F25',
                              color: '#915F25',
                              '&:hover': { backgroundColor: 'rgba(145, 95, 37, 0.1)' }
                            }}
                          >
                            <RemoveIcon fontSize="small" />
                          </IconButton>
                          
                          <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, minWidth: 30, textAlign: 'center' }}>
                            {cartCount}
                          </Typography>
                          
                          <IconButton
                            size="small"
                            onClick={() => handleAddToCart(item)}
                            sx={{ 
                              border: '1px solid #915F25',
                              color: '#915F25',
                              '&:hover': { backgroundColor: 'rgba(145, 95, 37, 0.1)' }
                            }}
                          >
                            <AddIcon fontSize="small" />
                          </IconButton>
                        </Box>
                      ) : (
                        <Button
                          size="small"
                          startIcon={<AddIcon />}
                          onClick={() => handleAddToCart(item)}
                          sx={{
                            backgroundColor: 'rgba(226, 149, 66, 0.1)',
                            color: '#E29542',
                            '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.2)' }
                          }}
                        >
                          В корзину
                        </Button>
                      )}
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            </Grid>
          );
        })}
      </Grid>

      {/* Корзина в Drawer */}
      <Drawer
        anchor="right"
        open={cartDrawerOpen}
        onClose={() => setCartDrawerOpen(false)}
        sx={{
          '& .MuiDrawer-paper': {
            width: 380,
            boxSizing: 'border-box',
          },
        }}
      >
        <Box sx={{ p: 3, height: '100%', display: 'flex', flexDirection: 'column' }}>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
            <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>
              Корзина ({getTotalCartItems()})
            </Typography>
            <IconButton onClick={() => setCartDrawerOpen(false)}>
              <RemoveIcon />
            </IconButton>
          </Box>
          
          <Divider sx={{ mb: 3 }} />
          
          {cartItems.length === 0 ? (
            <Box sx={{ textAlign: 'center', py: 8, flexGrow: 1 }}>
              <CartIcon sx={{ fontSize: 64, color: '#E29542', mb: 3, opacity: 0.5 }} />
              <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', mb: 3 }}>
                Ваша корзина пуста
              </Typography>
            </Box>
          ) : (
            <>
              <List sx={{ flexGrow: 1, overflow: 'auto' }}>
                {cartItems.map((cartItem) => {
                  const menuItem = menuItems.find(item => item.id === cartItem.id);
                  if (!menuItem) return null;
                  
                  return (
                    <ListItem key={cartItem.id} sx={{ py: 2 }}>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, width: '100%' }}>
                        <Box sx={{ width: 60, height: 60, borderRadius: 1, overflow: 'hidden' }}>
                          <img
                            src={menuItem.image}
                            alt={menuItem.name}
                            style={{ width: '100%', height: '100%', objectFit: 'cover' }}
                          />
                        </Box>
                        
                        <Box sx={{ flexGrow: 1 }}>
                          <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, fontSize: '0.9rem' }}>
                            {menuItem.name}
                          </Typography>
                          <Typography sx={{ fontFamily: 'Helvetica', color: '#E29542', fontSize: '0.9rem' }}>
                            {menuItem.price.toLocaleString('ru-RU')} AMD
                          </Typography>
                        </Box>
                        
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                          <IconButton
                            size="small"
                            onClick={() => handleRemoveFromCart(cartItem.id)}
                          >
                            <RemoveIcon fontSize="small" />
                          </IconButton>
                          
                          <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, minWidth: 30, textAlign: 'center' }}>
                            {cartItem.quantity}
                          </Typography>
                          
                          <IconButton
                            size="small"
                            onClick={() => handleAddToCart(menuItem)}
                          >
                            <AddIcon fontSize="small" />
                          </IconButton>
                        </Box>
                      </Box>
                    </ListItem>
                  );
                })}
              </List>
              
              <Box sx={{ mt: 'auto' }}>
                <Accordion sx={{ boxShadow: 'none', '&:before': { display: 'none' } }}>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>
                      Добавить промокод
                    </Typography>
                  </AccordionSummary>
                  <AccordionDetails>
                    <TextField
                      fullWidth
                      placeholder="Введите промокод"
                      size="small"
                    />
                  </AccordionDetails>
                </Accordion>
                
                <Box sx={{ mt: 3 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Итого:</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>
                      {cartTotal.toLocaleString('ru-RU')} AMD
                    </Typography>
                  </Box>
                  
                  <Button
                    fullWidth
                    variant="contained"
                    size="large"
                    onClick={() => {
                      setCartDrawerOpen(false);
                      navigate('/client/cart');
                    }}
                    sx={{
                      mt: 2,
                      py: 1.5,
                      backgroundColor: '#E29542',
                      '&:hover': { backgroundColor: '#915F25' }
                    }}
                  >
                    Оформить заказ
                  </Button>
                  
                  <Button
                    fullWidth
                    variant="outlined"
                    size="large"
                    onClick={() => setCartDrawerOpen(false)}
                    sx={{
                      mt: 1,
                      py: 1.5,
                      borderColor: '#915F25',
                      color: '#915F25',
                      '&:hover': { borderColor: '#E29542' }
                    }}
                  >
                    Продолжить покупки
                  </Button>
                </Box>
              </Box>
            </>
          )}
        </Box>
      </Drawer>
    </Box>
  );
};

export default ClientMenu;
EOF

echo "Создаем index.js..."
cat > src/index.js << 'EOF'
import React from 'react';
import ReactDOM from 'react-dom/client';
import App from './App';

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
EOF

echo "Создаем Dockerfile для фронтенда..."
cat > Dockerfile << 'EOF'
FROM node:18-alpine AS builder

WORKDIR /app

# Копируем package.json и package-lock.json
COPY package*.json ./

# Устанавливаем зависимости
RUN npm ci --silent

# Копируем исходный код
COPY . .

# Собираем приложение
RUN npm run build

# Этап production
FROM nginx:alpine

# Копируем собранное приложение
COPY --from=builder /app/build /usr/share/nginx/html

# Копируем конфиг nginx
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
EOF

echo "Создаем nginx.conf..."
cat > nginx.conf << 'EOF'
server {
    listen 80;
    server_name localhost;
    
    root /usr/share/nginx/html;
    index index.html index.htm;
    
    location / {
        try_files $uri $uri/ /index.html;
    }
    
    # Кэширование статических файлов
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
    
    # Обработка ошибок
    error_page 404 /index.html;
    error_page 500 502 503 504 /50x.html;
    
    location = /50x.html {
        root /usr/share/nginx/html;
    }
}
EOF

echo "Устанавливаем зависимости..."
npm install

echo "✅ Фронтенд успешно создан!"
echo ""
echo "📁 Структура проекта:"
echo "├── public/"
echo "│   ├── index.html"
echo "│   └── manifest.json"
echo "├── src/"
echo "│   ├── components/"
echo "│   │   ├── auth/"
echo "│   │   │   ├── LoginModal.jsx"
echo "│   │   │   └── RegisterModal.jsx"
echo "│   │   ├── layout/"
echo "│   │   │   ├── Header.jsx"
echo "│   │   │   └── Footer.jsx"
echo "│   │   └── ProtectedRoute.js"
echo "│   ├── context/"
echo "│   │   └── AuthContext.js"
echo "│   ├── pages/"
echo "│   │   ├── LandingPage.jsx"
echo "│   │   ├── admin/"
echo "│   │   │   ├── Dashboard.jsx"
echo "│   │   │   └── components/"
echo "│   │   │       ├── Overview.jsx"
echo "│   │   │       ├── Orders.jsx"
echo "│   │   │       ├── Products.jsx"
echo "│   │   │       ├── Shops.jsx"
echo "│   │   │       └── Users.jsx"
echo "│   │   └── client/"
echo "│   │       ├── Dashboard.jsx"
echo "│   │       └── components/"
echo "│   │           ├── Overview.jsx"
echo "│   │           ├── Cart.jsx"
echo "│   │           ├── Orders.jsx"
echo "│   │           ├── Profile.jsx"
echo "│   │           └── Menu.jsx"
echo "│   ├── styles/"
echo "│   │   └── global.css"
echo "│   ├── App.js"
echo "│   └── index.js"
echo "├── package.json"
echo "├── Dockerfile"
echo "└── nginx.conf"
echo ""
echo "🚀 Запуск проекта:"
echo "1. Для разработки: npm start"
echo "2. Для сборки: npm run build"
echo "3. Для Docker: docker-compose up --build"
echo ""
echo "🌐 Доступные адреса:"
echo "• Лендинг: http://localhost:3002"
echo "• Админка: http://localhost:3002/admin"
echo "• ЛК клиента: http://localhost:3002/client"
echo "• Бэкенд API: http://localhost:8000"
echo "• Админка Django: http://localhost:8000/admin"
echo "• Документация API: http://localhost:8000/swagger"
echo ""
echo "🔑 Тестовые пользователи:"
echo "• Администратор: admin@coffee.com / admin123"
echo "• Клиент: client@example.com / password123"
echo ""
echo "🎨 Дизайн:"
echo "• Цветовая палитра: #F8F7F7, #E29542, #0F0F0F, #915F25"
echo "• Шрифты: Playfair Display (заголовки), Helvetica (текст)"
echo "• Стиль: Минимализм, уютная атмосфера кофейни"
