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
  Button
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
import { useNotifications } from '../../context/NotificationContext';


// Импорт компонентов панели администратора
import AdminOverview from './components/Overview';
import AdminOrders from './components/Orders';
import AdminProducts from './components/Products';
import AdminShops from './components/Shops';
import AdminUsers from './components/Users';
import AdminRevenue from './components/Revenue';
import AdminSettings from './components/Settings';
import AdminProfile from './components/Profile';
import AdminNotifications from './components/Notifications';



const drawerWidth = 280;

const AdminDashboard = () => {
  const [mobileOpen, setMobileOpen] = React.useState(false);
  const [anchorEl, setAnchorEl] = React.useState(null);

  const { unreadCount } = useNotifications();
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
            Урал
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
            <IconButton color="inherit" onClick={() => navigate('notifications')}>
              <Badge badgeContent={unreadCount} color="error">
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
              
              <MenuItem onClick={() => navigate('/admin/profile')} sx={{ py: 1.5 }}>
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
            <Route path="revenue" element={<AdminRevenue />} /> 
            <Route path="notifications" element={<AdminNotifications />} />
            <Route path="settings" element={<AdminSettings />} /> 
            <Route path="profile" element={<AdminProfile />} /> 
            <Route path="*" element={<Navigate to="/admin" replace />} />
          </Routes>
        </Container>
      </Box>
    </Box>
  );
};


export default AdminDashboard;
