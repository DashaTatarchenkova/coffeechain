// frontend/src/pages/client/components/Menu.jsx
import React, { useState } from 'react';
import {
  Box, Typography, Grid, Card,
  CardContent, CardMedia, Button,
  Chip, TextField, InputAdornment, Tabs,
  Tab, IconButton, Badge, Drawer,
  List, ListItem, Divider,
  Accordion, AccordionSummary,
  AccordionDetails,
} from '@mui/material';
import {
  Search as SearchIcon,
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
import { useCart } from '../../../context/CartContext';
import { useFavorites } from '../../../context/FavoritesContext';
import { useApi } from '../../../api';

const ClientMenu = () => {
  const [tabValue, setTabValue] = useState(0);
  const [search, setSearch] = useState('');
  const [cartDrawerOpen, setCartDrawerOpen] = useState(false);
  const { toggleFavorite, isFavorite } = useFavorites();
  const { cartItems, addItem, removeItem, getItemCount, totalCount } = useCart();
  const navigate = useNavigate();

  const {data, loading, err} = useApi('recipes/recipes/?status=active');
  const menuItems = data?.results ?? [];

  const categories = [
    { label: 'Все', value: 'all' },
    { label: 'Кофе', value: 'coffee', icon: <CoffeeIcon /> },
    { label: 'Чай', value: 'tea', icon: <DrinkIcon /> },
    { label: 'Десерты', value: 'desserts', icon: <DessertIcon /> },
    { label: 'Выпечка', value: 'pastries', icon: <FoodIcon /> },
  ];

  const filteredItems = menuItems.filter(item => {
    const matchesSearch = item.recipe_name.toLowerCase().includes(search.toLowerCase()) ||
                          item.description.toLowerCase().includes(search.toLowerCase());
    const matchesCategory = tabValue === 0 || item.category === categories[tabValue].value;
    return matchesSearch && matchesCategory;
  });

  const cartTotal = cartItems.reduce((total, cartItem) => {
    const menuItem = menuItems.find(item => item.id === cartItem.id);
    return total + (menuItem?.price || 0) * cartItem.quantity;
  }, 0);

  // const cartTotal = data.count;

  // const handleToggleFavorite = (id) => {
  //   setFavorites(prev => prev.includes(id) ? prev.filter(f => f !== id) : [...prev, id]);
  // };

  if (loading){
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography>Загрузка меню...</Typography>
      </Box>
    );
  }
  if (err) {
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography color="error">
          Ошибка при загрузке меню
        </Typography>
      </Box>
    );
  }

  return (
    <Box>
      {/* Заголовок и поиск */}
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>Меню</Typography>
        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
          <TextField
            placeholder="Поиск в меню..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            size="small"
            sx={{ width: 300 }}
            InputProps={{ startAdornment: (<InputAdornment position="start"><SearchIcon sx={{ color: '#915F25' }} /></InputAdornment>) }}
          />
        </Box>
      </Box>

      {/* Категории */}
      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <Tabs value={tabValue} onChange={(e, val) => setTabValue(val)} variant="scrollable">
          {categories.map(cat => <Tab key={cat.value} label={cat.label} icon={cat.icon} iconPosition="start" sx={{ fontFamily: 'Helvetica' }} />)}
        </Tabs>
      </Card>

      {/* Сетка товаров */}
      <Grid container spacing={3} alignItems='stretch'>
        {filteredItems.map((item, index) => {
          const cartCount = getItemCount(item.id);
          const favorite = isFavorite(item.id);
          return (
            <Grid item xs={12} sm={6} md={4} lg={3} key={item.id}>
              <motion.div initial={{ opacity: 0, y: 20, height: '100%' }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.3, delay: index * 0.05 }} whileHover={{ y: -5 }}>
                {/* {console.log(item)} */}
                <Card sx={{ 
                  borderRadius: 3, 
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)', 
                  border: '1px solid rgba(145, 95, 37, 0.1)', 
                  height: '100%', 
                  display: 'flex', 
                  flexDirection: 'column' }}>
                  <Box sx={{ position: 'relative', display: 'flex', flexDirection: 'column' }}>
                    <CardMedia component="img" height="160" image={item.image} alt={item.name} sx={{ objectFit: 'cover' }} />
                    {item.popular && <Chip label="Популярное" color="warning" size="small" sx={{ position: 'absolute', top: 10, right: 10 }} />}
                    <IconButton
                      onClick={() => toggleFavorite(item)}
                      sx={{
                        position: 'absolute',
                        top: 10,
                        left: 10,
                        backgroundColor: 'rgba(255,255,255,0.9)',
                        '&:hover': { backgroundColor: 'white' }
                      }}
                    >
                      {favorite
                        ? <FavoriteIcon sx={{ color: '#f44336' }} />
                        : <FavoriteBorderIcon sx={{ color: '#915F25' }} />}
                    </IconButton>
                  </Box>
                  <CardContent sx={{ flexGrow: 1, display: 'flex', flexDirection: 'column', alignItems: 'stretch', justifyContent: 'flex-end' }}>
                    <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700, mb: 1, minHeight: 48 }}>{item.recipe_name}</Typography>
                    <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', fontSize: '0.9rem', mb: 2, minHeight: 56 }}>{item.description}</Typography>
                    <Box sx={{minHeight: 32, mb: 2}}>
                    {item.volume && 
                      <Chip 
                        label={item.volume} 
                        size="small" 
                        sx={{ backgroundColor: 'rgba(145,95,37,0.1)', color: '#915F25', fontFamily: 'Helvetica', mb: 2 }} 
                      />}
                    </Box>
                    <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <Typography sx={{ fontFamily: 'Playfair Display', fontWeight: 700, color: '#E29542', fontSize: '1.2rem' }}>
                        {item.price.toLocaleString('ru-RU')} ₽
                      </Typography>
                      {cartCount > 0 ? (
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                          <IconButton size="small" onClick={() => removeItem(item.id)} sx={{ border: '1px solid #915F25', color: '#915F25', '&:hover': { backgroundColor: 'rgba(145,95,37,0.1)' } }}>
                            <RemoveIcon fontSize="small" />
                          </IconButton>
                          <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, minWidth: 30, textAlign: 'center' }}>{cartCount}</Typography>
                          <IconButton size="small" onClick={() => addItem(item)} sx={{ border: '1px solid #915F25', color: '#915F25', '&:hover': { backgroundColor: 'rgba(145,95,37,0.1)' } }}>
                            <AddIcon fontSize="small" />
                          </IconButton>
                        </Box>
                      ) : (
                        <Button size="small" startIcon={<AddIcon />} onClick={() => addItem(item)} sx={{ backgroundColor: 'rgba(226,149,66,0.1)', color: '#E29542', '&:hover': { backgroundColor: 'rgba(226,149,66,0.2)' } }}>В корзину</Button>
                      )}
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            </Grid>
          );
        })}
      </Grid>

      {/* Корзина */}
      {/* <Drawer anchor="right" open={cartDrawerOpen} onClose={() => setCartDrawerOpen(false)} sx={{ '& .MuiDrawer-paper': { width: 380, boxSizing: 'border-box' } }}>
        <Box sx={{ p: 3, height: '100%', display: 'flex', flexDirection: 'column' }}>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
            <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>Корзина ({totalCount})</Typography>
            <IconButton onClick={() => setCartDrawerOpen(false)}><RemoveIcon /></IconButton>
          </Box>
          <Divider sx={{ mb: 3 }} />
          {cartItems.length === 0 ? (
            <Box sx={{ textAlign: 'center', py: 8, flexGrow: 1 }}>
              <CartIcon sx={{ fontSize: 64, color: '#E29542', mb: 3, opacity: 0.5 }} />
              <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary', mb: 3 }}>Ваша корзина пуста</Typography>
            </Box>
          ) : (
            <>
              <List sx={{ flexGrow: 1, overflow: 'auto' }}>
                {cartItems.map(cartItem => {
                  const menuItem = menuItems.find(i => i.id === cartItem.id);
                  if (!menuItem) return null;
                  return (
                    <ListItem key={cartItem.id} sx={{ py: 2 }}>
                      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, width: '100%' }}>
                        <Box sx={{ width: 60, height: 60, borderRadius: 1, overflow: 'hidden' }}>
                          <img src={menuItem.image} alt={menuItem.recipe_name} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
                        </Box>
                        <Box sx={{ flexGrow: 1 }}>
                          <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, fontSize: '0.9rem' }}>{menuItem.recipe_name}</Typography>
                          <Typography sx={{ fontFamily: 'Helvetica', color: '#E29542', fontSize: '0.9rem' }}>{menuItem.price.toLocaleString('ru-RU')} ₽</Typography>
                        </Box>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                          <IconButton size="small" onClick={() => removeItem(menuItem.id)}><RemoveIcon fontSize="small" /></IconButton>
                          <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, minWidth: 30, textAlign: 'center' }}>{cartItem.quantity}</Typography>
                          <IconButton size="small" onClick={() => addItem(menuItem)}><AddIcon fontSize="small" /></IconButton>
                        </Box>
                      </Box>
                    </ListItem>
                  );
                })}
              </List>

              <Box sx={{ mt: 'auto' }}>
                <Accordion sx={{ boxShadow: 'none', '&:before': { display: 'none' } }}>
                  <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Добавить промокод</Typography>
                  </AccordionSummary>
                  <AccordionDetails><TextField fullWidth placeholder="Введите промокод" size="small" /></AccordionDetails>
                </Accordion>

                <Box sx={{ mt: 3 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
                    <Typography sx={{ fontFamily: 'Helvetica' }}>Итого:</Typography>
                    <Typography sx={{ size: '100px', fontFamily: 'Helvetica', fontWeight: 600 }}>{cartTotal} ₽</Typography>
                  </Box>
                  <Button fullWidth variant="contained" size="large" onClick={() => { setCartDrawerOpen(false); navigate('/client/cart'); }} sx={{ mt: 2, py: 1.5, backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}>Оформить заказ</Button>
                  <Button fullWidth variant="outlined" size="large" onClick={() => setCartDrawerOpen(false)} sx={{ mt: 1, py: 1.5, borderColor: '#915F25', color: '#915F25', '&:hover': { borderColor: '#E29542' } }}>Продолжить покупки</Button>
                </Box>
              </Box>
            </>
          )}
        </Box>
      </Drawer> */}
    </Box>
  );
};

export default ClientMenu;
