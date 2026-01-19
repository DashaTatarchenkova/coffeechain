// frontend/src/pages/client/Dashboard.jsx
import React, { useState } from 'react';
import { Routes, Route, Navigate, useNavigate } from 'react-router-dom';
import {
  Box,
  Drawer,
  AppBar,
  Toolbar,
  Typography,
  IconButton,
  Container,
  Avatar,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Divider,
  Badge,
  Button,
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

import { useAuth } from '../../context/AuthContext';
import { useCart } from '../../context/CartContext';
import { useNotifications } from '../../context/NotificationContext';

// Импорт компонентов ЛК клиента
import ClientOverview from './components/Overview';
import ClientCart from './components/Cart';
import ClientOrders from './components/Orders';
import ClientProfile from './components/Profile';
import ClientShops from './components/Shops';
import ClientMenu from './components/Menu';
import ClientNotifications from './components/Notifications';
import Settings from './components/Settings';
import Help from './components/Help';
import ClientPayment from './components/Payment';
import ClientFavorites from './components/Favorites';

const drawerWidth = 280;

const ClientDashboard = () => {
  const [mobileOpen, setMobileOpen] = useState(false);
  const { user, logout } = useAuth();
  const navigate = useNavigate();
  const { cartCount, totalCount, getItemCount } = useCart();
  const { unreadCount } = useNotifications();

  const handleDrawerToggle = () => setMobileOpen(!mobileOpen);

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  const menuItems = [
    { text: 'Главная', icon: <HomeIcon />, path: '.' },
    { text: 'Меню', icon: <MenuIconItem />, path: 'menu' },
    { text: 'Корзина', icon: <CartIcon />, path: 'cart' },
    { text: 'Мои заказы', icon: <HistoryIcon />, path: 'orders' },
    { text: 'Избранное', icon: <FavoriteIcon />, path: 'favorites' },
    { text: 'Профиль', icon: <ProfileIcon />, path: 'profile' },
    { text: 'Кофейни', icon: <StoreIcon />, path: 'shops' },
    { text: 'Оплата', icon: <PaymentIcon />, path: 'payment' },
  ];

  const drawer = (
    <Box
      sx={{
        height: '100%',
        backgroundColor: '#F8F7F7',
        color: '#0F0F0F',
        display: 'flex',
        flexDirection: 'column',
        borderRight: '1px solid rgba(145, 95, 37, 0.1)',
        alignItems: 'center'
      }}
    >
      {/* Заголовок */}
      <Box sx={{ p: 3, textAlign: 'center' }}>
        <Avatar
          sx={{
            alignItems: 'center', 
            width: 60,
            height: 60,
            backgroundColor: '#E29542',
            fontSize: '1.5rem',
            border: '3px solid #915F25',
            mb: 1,
          }}
        >
          {user?.firstName?.charAt(0) || user?.email?.charAt(0).toUpperCase() || 'C'}
        </Avatar>
        <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>
          {user?.firstName || user?.email?.split('@')[0] || 'Клиент'}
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
              '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.1)' },
              '&.Mui-selected': { backgroundColor: '#E29542', color: '#0F0F0F' },
            }}
          >
            <ListItemIcon sx={{ minWidth: 40, color: 'inherit' }}>
              {item.path === 'cart' ? <Badge badgeContent={getItemCount()} color="error">{item.icon}</Badge> : item.icon}
            </ListItemIcon>
            <ListItemText primary={item.text} primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 500 }} />
          </ListItem>
        ))}
      </List>

      <Divider sx={{ borderColor: 'rgba(145, 95, 37, 0.1)' }} />

      {/* Настройки и Помощь */}
      <Box sx={{ p: 2 }}>
        <List>
          <ListItem button onClick={() => navigate('/client/settings')} sx={{ py: 1.5, px: 3, borderRadius: 2, '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.1)' } }}>
            <ListItemIcon sx={{ minWidth: 40 }}><SettingsIcon /></ListItemIcon>
            <ListItemText primary="Настройки" primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 500 }} />
          </ListItem>

          <ListItem button onClick={() => navigate('/client/help')} sx={{ py: 1.5, px: 3, borderRadius: 2, '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.1)' } }}>
            <ListItemIcon sx={{ minWidth: 40 }}><HelpIcon /></ListItemIcon>
            <ListItemText primary="Помощь" primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 500 }} />
          </ListItem>
        </List>
      </Box>

      {/* Футер */}
      <Box sx={{ p: 3, mt: 'auto' }}>
        <Button fullWidth variant="contained" startIcon={<CoffeeIcon />} sx={{ backgroundColor: '#E29542', mb: 2, '&:hover': { backgroundColor: '#915F25' } }} onClick={() => navigate('/')}>
          На главную
        </Button>
        <Button fullWidth variant="outlined" startIcon={<LogoutIcon />} sx={{ borderColor: '#915F25', color: '#915F25', '&:hover': { borderColor: '#E29542', backgroundColor: 'rgba(226, 149, 66, 0.1)' } }} onClick={handleLogout}>
          Выйти
        </Button>
      </Box>
    </Box>
  );
  // console.log(getItemCount());
  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      {/* Верхняя панель */}
      <AppBar position="fixed" sx={{ width: { sm: `calc(100% - ${drawerWidth}px)` }, ml: { sm: `${drawerWidth}px` }, backgroundColor: '#F8F7F7', color: '#0F0F0F', boxShadow: '0 2px 10px rgba(0,0,0,0.05)', borderBottom: '1px solid rgba(145,95,37,0.1)' }}>
        <Toolbar>


          <Box sx={{ flexGrow: 1, display: 'flex', alignItems: 'center', gap: 2 }}>
            <CoffeeIcon sx={{ color: '#E29542' }} />
            <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>Личный кабинет</Typography>
          </Box>

          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <IconButton color="inherit" onClick={() => navigate('notifications')}>
              <Badge badgeContent={unreadCount} color="error"><NotificationsIcon /></Badge>
            </IconButton>
            <IconButton color="inherit" onClick={() => navigate('cart')}>
              <Badge badgeContent={totalCount} color="error"><CartIcon /></Badge>
            </IconButton>
          </Box>
        </Toolbar>
      </AppBar>

      {/* Боковое меню */}
      <Box component="nav" sx={{ width: { sm: drawerWidth }, flexShrink: { sm: 0 } }}>
        <Drawer variant="temporary" open={mobileOpen} onClose={handleDrawerToggle} ModalProps={{ keepMounted: true }} sx={{ display: { xs: 'block', sm: 'none' }, '& .MuiDrawer-paper': { width: drawerWidth, boxSizing: 'border-box' } }}>
          {drawer}
        </Drawer>
        <Drawer variant="permanent" sx={{ display: { xs: 'none', sm: 'block' }, '& .MuiDrawer-paper': { width: drawerWidth, boxSizing: 'border-box' } }} open>
          {drawer}
        </Drawer>
      </Box>

      {/* Основной контент */}
      <Box component="main" sx={{ flexGrow: 1, p: 3, width: { sm: `calc(100% - ${drawerWidth}px)` }, backgroundColor: '#F8F7F7', minHeight: '100vh' }}>
        <Toolbar />
        <Container maxWidth="xl">
          <Routes>
            <Route index element={<ClientOverview />} />
            <Route path="menu" element={<ClientMenu />} />
            <Route path="cart" element={<ClientCart />} />
            <Route path="orders" element={<ClientOrders />} />
            <Route path="profile" element={<ClientProfile />} />
            <Route path="favorites" element={<ClientFavorites />} />
            <Route path="shops" element={<ClientShops />} />
            <Route path="payment" element={<ClientPayment />} />
            <Route path="notifications" element={<ClientNotifications />} />
            <Route path="settings" element={<Settings />} />
            <Route path="help" element={<Help />} />
            <Route path="*" element={<Navigate to="." replace />} />
          </Routes>
        </Container>
      </Box>
    </Box>
  );
};

export default ClientDashboard;
