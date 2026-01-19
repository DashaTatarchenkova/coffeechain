// frontend/src/pages/LandingPage.jsx
import React, { useState } from 'react';
import {
  AppBar, Toolbar,
  Container, Box,
  Typography, Button,
  Grid, Card,
  CardContent, CardMedia,
  IconButton, Drawer,
  List, ListItem,
  ListItemText, useMediaQuery,
  useTheme, TextField,
  Modal, Fade,
  Backdrop, Divider,
  Chip, Stack,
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
import { useNavigate } from 'react-router-dom';
import { useApi } from '../api';


const LandingPage = () => {
  const theme = useTheme();
  const isMobile = useMediaQuery(theme.breakpoints.down('md'));
  const { isAdmin, openLoginModal, openRegisterModal, isAuthenticated, isClient } = useAuth();
  const [mobileOpen, setMobileOpen] = useState(false);

  const [numItem, setNumItem] = useState(3);
  const [numShops, setNumShops] = useState(2);
  const navigate = useNavigate();

  const {data: dataRecipes, loading: loadResipes, error: errResipes} = useApi('recipes/recipes/?status=active');
  const menuItems = dataRecipes?.results ?? [];

  const {data: dataShops, load: loadShops, error: errShops} = useApi('coffeeshops/shops/?status=active');
  const coffeeShops = dataShops?.results ?? [];

  const handleDrawerToggle = () => {
    setMobileOpen(!mobileOpen);
  };

  const coffeeTypes = [
    { name: 'Арабска 100% Гватемала', description: 'Мягкий вкус с ореховыми нотами' },
    { name: 'Арабска 70% Робуста 30% Бразилия и Индия', description: 'Плотный, насыщенный вкус с ярким характером' },
    { name: 'Арабска 100% Эфиопия', description: 'Особенное фруктовое послевкусие и лёгкая кислотность' },
  ];

  // const coffeeShops = [
  //   { address: 'Екатеринбург, ул. Малышева, д.21', phone: '+7 (343) 311-24-80', hours: '08:00 - 23:00' },
  //   { address: 'Екатеринбург, пр. Ленина, 49', phone: '+7 (343) 311-24-81', hours: '08:00 - 23:00' },
  // ];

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
      title: 'День Урал',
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
          background: `linear-gradient(rgba(20, 20, 20, 0.7), rgba(20, 20, 20, 0.6)), url(${require('../assets/images/head.jpg')})`,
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
              Вдохновлен Уралом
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
              Посетите кофейни «Урал», где можно попробовать насыщенный вкус кофе благодаря особой технологии обжарки кофейных зерен, вдохновлённой силой и характером уральских гор.
            </Typography>
            
            <Box sx={{ textAlign: 'center', mt: 6 }}>
              <Button
                variant="contained"
                size="large"
                onClick={() => {
                  if (!isAuthenticated) {
                    openLoginModal(); // Неавторизованного просим войти
                  } else if (isClient){
                    navigate('/client/menu')
                  } else if (isAdmin){
                    navigate('/admin')
                  }
                }}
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
      <Container maxWidth="lg" sx={{ py: 10 }} id="about">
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
      <Box sx={{ backgroundColor: '#FFFFFF', py: 10 }} id="menu">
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
          {/* {console.log(menuItems)} */}
          <Grid container spacing={4}>
            {loadResipes && (
              <Box sx={{ textAlign: 'center', py: 8 }}>
                <Typography>Загрузка рецептов...</Typography>
              </Box>)
            }
            {errResipes && (
              <Box sx={{ textAlign: 'center', py: 8 }}>
                <Typography color="error">Ошибка при загрузке рецептов...</Typography>
              </Box>)
            }
            {!loadResipes && !errResipes && menuItems.slice(0, numItem).map((item, index) => (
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
                          fontSize: '1.2rem',
                          minHeight: 48, 
                        }}
                      >
                        {item.recipe_name}
                      </Typography>

                      <Typography
                        sx={{
                          mb: 2,
                          color: '#915F25',
                          fontFamily: 'Helvetica',
                          minHeight: 64, 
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
          
          <Box  sx={{ textAlign: 'center', mt: 6, xw: 4 }}>
            { menuItems.length > numItem && (
            <Button
              onClick={() => setNumItem(numItem+6)}
              variant="outlined"
              size="large"
              sx={{
                py: 1.5,
                px: 4,
                mr: 5,
                borderColor: '#915F25',
                color: '#915F25',
                '&:hover': {
                  borderColor: '#E29542',
                  backgroundColor: 'rgba(226, 149, 66, 0.1)',
                },
              }}
            >
              Показать больше
            </Button>
            ) 
            }
            { numItem > 3 && (
            <Button
              onClick={() => setNumItem(numItem-6)}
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
              Показать меньше
            </Button>
            ) 
            }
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
      <Box sx={{ 
          background: `linear-gradient(rgba(20, 20, 20, 0.6), rgba(20, 20, 20, 0.5)), url(${require('../assets/images/foot.jpg')})`, backgroundSize: 'cover', backgroundPosition: 'center', backgroundColor: '#0F0F0F', color: '#F8F7F7', py: 10 }} id="locations">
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
            {loadShops && (
              <Box sx={{ textAlign: 'center', py: 8 }}>
                <Typography>Загрузка кофеен...</Typography>
              </Box>
            )}
            {errShops && (
              <Box sx={{ textAlign: 'center', py: 8 }}>
                <Typography color="error">Ошибка при загрузке кофеен</Typography>
              </Box>
            )}
            {!loadShops && !errShops && coffeeShops.slice(0, numShops).map((shop, index) => (
              <Grid item xs={12} md={6} key={index}>
                <motion.div
                  initial={{ opacity: 0, y: 30 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.6, delay: index * 0.2 }}
                >
                  <Card
                    sx={{
                      p: 4,
                      backgroundColor: 'rgba(200, 200, 200, 0.65)',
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
                          8:00 - 23:00
                        </Typography>
                      </Box>
                    </Stack>
                  </Card>
                </motion.div>
              </Grid>
            ))}
          </Grid>
          <Box  sx={{ textAlign: 'center', mt: 6, xw: 4 }}>
            { coffeeShops.length > numShops && (
            <Button
              onClick={() => setNumShops(numShops+4)}
              variant="outlined"
              size="large"
              sx={{
                py: 1.5,
                px: 4,
                mr: 5,
                borderColor: '#915F25',
                color: '#915F25',
                '&:hover': {
                  borderColor: '#E29542',
                  backgroundColor: 'rgba(226, 149, 66, 0.1)',
                },
              }}
            >
              Показать больше
            </Button>
            ) 
            }
            { numShops > 2 && (
            <Button
              onClick={() => setNumShops(numShops-4)}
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
              Показать меньше
            </Button>
            ) 
            }
          </Box>
        </Container>
      </Box>

      {/* Online Order Section */}
      <Container maxWidth="lg" sx={{ py: 10 }} id="order">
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
                Вы можете оформить заказ онлайн заранее, выбрать напиток и удобное время — мы приготовим кофе точно к вашему приходу. Это удобно, если вы спешите, не хотите стоять в очереди или просто цените своё время.
              </Typography>
              
              <Typography
                sx={{
                  mb: 4,
                  color: '#666',
                  lineHeight: 1.8,
                  fontFamily: 'Helvetica',
                }}
              >
                Наши бариста всегда готовы подсказать и помочь с выбором: подобрать сорт, степень насыщенности или напиток под ваше настроение и формат дня.
              </Typography>
              
              <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                <Button
                  variant="contained"
                  size="large"
                  onClick={() => {
                    if (!isAuthenticated) {
                      openLoginModal(); // Неавторизованного просим войти
                    } else if (isClient){
                      navigate('/client/menu')
                    } else if (isAdmin){
                      navigate('/admin')
                    }
                  }}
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
                    height: '80vh',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    borderRadius: '200vh',
                    zIndex: 0,
                  },
                }}
              >
                <Box
                  component="img"
                  src={require('../assets/images/coffee.jpeg')}
                  alt="Кофейня Урал"
                  sx={{
                    maxHeight: '80vh',
                    width: '100%',
                    borderRadius: '200vh',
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
