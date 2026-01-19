import React, { useState, useEffect } from 'react';
import {
  AppBar, Toolbar, Container,
  Box, Typography, Button,
  IconButton, Drawer, List,
  ListItem, ListItemText, useMediaQuery,
  useTheme, Badge, Avatar,
  Menu, MenuItem, Divider,
} from '@mui/material';
import {
  Menu as MenuIcon,
  Person as PersonIcon,
  ShoppingCart as CartIcon,
  Phone as PhoneIcon,
  Close as CloseIcon,
  Logout as LogoutIcon,
  Dashboard as DashboardIcon,
} from '@mui/icons-material';
import ClientCart from '../../pages/client/components/Cart';
import { Link as RouterLink, useNavigate } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';
import { motion } from 'framer-motion';
import { useCart }  from '../../context/CartContext'

const Header = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const navigate = useNavigate();
  const { user, logout, openLoginModal, openRegisterModal, isAuthenticated, isAdmin, isClient } = useAuth();
  const { totalCount: totalCount } = useCart();
  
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

  // Изменяем структуру menuItems - добавляем id
  const menuItems = [
    { text: 'О нас', href: '#about', id: 'about' },
    { text: 'Наше меню', href: '#menu', id: 'menu' },
    { text: 'Наши кофейни', href: '#locations', id: 'locations' },
    { text: 'Заказ онлайн', href: '#order', id: 'order' },
  ];

  const [activeSection, setActiveSection] = useState('');
  
  // Intersection Observer для отслеживания видимых секций
  useEffect(() => {
    const sectionIds = menuItems.map(item => item.id);
    
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            setActiveSection(entry.target.id);
          }
        });
      },
      {
        threshold: 0.3, // 30% секции должно быть видно (более чувствительно)
        rootMargin: '-80px 0px -50% 0px', // Учитываем хедер
      }
    );
    
    // Наблюдаем за всеми секциями
    sectionIds.forEach(id => {
      const element = document.getElementById(id);
      if (element) {
        observer.observe(element);
      }
    });
    
    return () => observer.disconnect();
  }, []);

  const handleAnchorClick = (href, id) => (e) => {
    e.preventDefault();
    const targetId = href.replace('#', '');
    const element = document.getElementById(targetId);
    
    // Устанавливаем активную секцию сразу при клике
    setActiveSection(id || targetId);
    
    if (element) {
      // Учитываем высоту хедера для плавной прокрутки
      const header = document.querySelector('.MuiAppBar-root');
      const headerHeight = header ? header.offsetHeight : 80;
      
      window.scrollTo({
        top: element.offsetTop - headerHeight,
        behavior: 'smooth'
      });
    }
    
    if (mobileOpen) {
      setMobileOpen(false);
    }
  };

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
            button
            onClick={handleAnchorClick(item.href, item.id)}
            sx={{
              py: 2,
              borderRadius: 1,
              backgroundColor: activeSection === item.id ? 'rgba(226, 149, 66, 0.15)' : 'transparent',
              borderLeft: activeSection === item.id ? '3px solid #E29542' : '3px solid transparent',
              '&:hover': {
                backgroundColor: 'rgba(226, 149, 66, 0.1)',
              },
            }}
          >
            <ListItemText
              primary={item.text}
              primaryTypographyProps={{
                fontFamily: 'Helvetica',
                fontWeight: activeSection === item.id ? 700 : 500,
                color: activeSection === item.id ? '#915F25' : '#0F0F0F',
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
                if (isClient) navigate('/client/profile');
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
          +7 (343) 311-24-80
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
                Урал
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
                      onClick={handleAnchorClick(item.href, item.id)}
                      sx={{
                        color: activeSection === item.id ? '#E29542' : '#0F0F0F',
                        fontFamily: 'Helvetica',
                        fontWeight: activeSection === item.id ? 700 : 500,
                        position: 'relative',
                        '&:hover': {
                          color: '#E29542',
                          backgroundColor: 'transparent',
                        },
                        // Подчеркивание для активной кнопки
                        '&::after': activeSection === item.id ? {
                          content: '""',
                          position: 'absolute',
                          bottom: -6,
                          left: '50%',
                          transform: 'translateX(-50%)',
                          width: '60%',
                          height: '2px',
                          backgroundColor: '#E29542',
                          borderRadius: '2px',
                        } : {},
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
                      +7 (343) 311-24-80
                    </Typography>
                  </Box>
                </motion.div>
              )}

              {/* Иконка корзины */}
              {isClient && (
                <motion.div whileHover={{ scale: 1.1 }} whileTap={{ scale: 0.9 }}>
                  <IconButton onClick={() => {navigate('/client/cart')}} sx={{ color: '#0F0F0F' }}>
                    <Badge badgeContent={totalCount} color="error">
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
                      <MenuItem onClick={() => {handleMenuClose; navigate('/client/cart')}} sx={{ py: 1.5 }}>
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