// frontend/src/pages/client/components/Orders.jsx
import React, { useState, useEffect } from 'react';
import {
  Grid, Card, CardContent,
  Typography, Box, Button,
  Chip, Accordion, AccordionSummary, AccordionDetails,
  List, ListItem, ListItemText,
} from '@mui/material';
import {
  ExpandMore as ExpandMoreIcon,
  LocalCafe as CoffeeIcon,
  History as HistoryIcon,
  Favorite as FavoriteIcon,
  CheckCircle as CheckCircleIcon,
  AccessTime as TimeIcon,
  Repeat as RepeatIcon,
  Store as StoreIcon,
  Star as StarIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import {useApi} from '../../../api';
import { useCart } from '../../../context/CartContext';
import api from '../../../api';

const ClientOverview = () => {
  const { addItem } = useCart();

  const {data, loading, err} = useApi('orders/orders/?ordering=-order_date');
  const {data: dataRecipes, loading: loadRecipes, error: errRecipes} = useApi('recipes/recipes/?status=active');
  const recipes = dataRecipes?.results ?? [];
  const orders = data?.results ?? [];

  // console.log(orders);

  const userStats = [
    { title: 'Всего заказов', value: orders.length, icon: <HistoryIcon />, color: '#2196f3' },
    { title: 'Избранное', value: '8', icon: <FavoriteIcon />, color: '#f44336' },
    { title: 'Посещений', value: orders.filter(order => order.status === 'completed').length, icon: <CoffeeIcon />, color: '#4caf50' },
  ];

  const repeatOrder = async (order) => {
    for (const item of order.items){
      const recipe = await api.get(`recipes/recipes/${item.recipe}`)
      // console.log(recipe.data);
      addItem(recipe.data);
    }
  }

  const recommendedItem = !loadRecipes ? recipes[Math.floor(Math.random() * recipes.length)] : null;

  const statusConfig = {
    completed: { label: 'Выполнен', color: 'success', icon: <CheckCircleIcon /> },
    ready: { label: 'Готов', color: 'success', icon: <CheckCircleIcon /> },
    preparing: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    pending: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    confirmed: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    cancelled: { label: 'Отменен', color: 'error', icon: <TimeIcon /> },
  };
  
  if (loading){
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography>Загрузка заказов...</Typography>
      </Box>
    );
  }
  if (err) {
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography color="error">
          Ошибка при загрузке заказов
        </Typography>
      </Box>
    );
  }

  return (
    <Box>
      <Typography
        variant="h4"
        sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}
      >
        Добро пожаловать!
      </Typography>

      {/* ===== Статистика ===== */}
      <Grid container spacing={1} sx={{ mb: 4, justifyContent: 'space-evenly' }}>
        {userStats.map((stat, index) => (
          <Grid item xs={12} sm={8} md={4} key={index}>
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
                  <Box sx={{ display: 'flex', alignItems: 'center', gap: 3 }}>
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
                      <Typography
                        variant="h5"
                        sx={{ fontWeight: 'bold', fontFamily: 'Playfair Display' }}
                      >
                        {stat.value}
                      </Typography>
                      <Typography
                        color="text.secondary"
                        sx={{ fontFamily: 'Helvetica', fontSize: '0.9rem' }}
                      >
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

      {/* ===== Основной контент ===== */}
      <Grid container spacing={3}>
        {/* Последние заказы */}
        <Grid item xs={12} md={8}>
          <Card
            sx={{
              borderRadius: 3,
              boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
              border: '1px solid rgba(145, 95, 37, 0.1)',
              p: 3,
            }}
          >
            <Typography
              variant="h6"
              sx={{ mb: 3, fontFamily: 'Playfair Display' }}
            >
              Последние заказы
            </Typography>

            <Box sx={{ textAlign: 'center', py: 4 }}>
              { orders.length === 0 ?(<>
                <CoffeeIcon sx={{ fontSize: 48, color: '#E29542', mb: 2 }} /><Typography
                  sx={{
                    fontFamily: 'Helvetica',
                    color: 'text.secondary',
                    mb: 3,
                  }}
                >
                  У вас пока нет заказов
                </Typography><Button
                  variant="contained"
                  sx={{
                    backgroundColor: '#E29542',
                    '&:hover': { backgroundColor: '#915F25' },
                  }}
                >
                    Сделать первый заказ
                  </Button></>
                ) : (
                  <Grid container spacing={3}>
                    {orders.slice(0, 2).map((order, index) => (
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
                                    Заказ {order.order_number.slice(0,4)}{order.order_number.slice(21,26)}
                                  </Typography>
                                  <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                                    {new Intl.DateTimeFormat('ru', {dateStyle: 'long', timeStyle: "short"}).format(new Date(order.created_at))}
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
                                    {order.total_amount}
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
                                              primary={item.recipe_name}
                                              secondary={`${item.quantity} × ${item.unit_price}₽`}
                                              primaryTypographyProps={{ fontFamily: 'Helvetica' }}
                                              secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                                            />
                                          </ListItem>
                                        ))}
                                      </List>
                                    </Grid>
                                    
                                    <Grid item xs={12} md={6}>
                                      <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600, mb: 2 }}>
                                        Информация о кофейне
                                      </Typography>
                                      
                                      <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
                                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                          <StoreIcon sx={{ color: '#915F25' }} />
                                          <Typography sx={{ fontFamily: 'Helvetica' }}>
                                            {order.coffee_shop_name}
                                          </Typography>
                                        </Box>
                                        
                                        {/* <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                          <DeliveryIcon sx={{ color: '#915F25' }} />
                                          <Typography sx={{ fontFamily: 'Helvetica' }}>
                                            {order.delivery}
                                          </Typography>
                                        </Box> */}
                                        
                                        {/* {order.rating && (
                                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                                            <StarIcon sx={{ color: '#ff9800' }} />
                                            <Typography sx={{ fontFamily: 'Helvetica' }}>
                                              Оценка: {order.rating}/5
                                            </Typography>
                                          </Box>
                                        )} */}
                                      </Box>
                                    </Grid>
                                  </Grid>
                                </AccordionDetails>
                              </Accordion>

                              <Box sx={{ display: 'flex', justifyContent: 'flex-end', gap: 2, mt: 3 }}>
                                {/* {order.status === 'completed' && !order.rating && (
                                  <Button
                                    variant="outlined"
                                    startIcon={<StarIcon />}
                                    sx={{ borderColor: '#915F25', color: '#915F25' }}
                                  >
                                    Оценить заказ
                                  </Button>
                                )} */}
                                
                                {order.status === 'completed' && (
                                  <Button
                                    variant="outlined"
                                    startIcon={<RepeatIcon />}
                                    sx={{ borderColor: '#915F25', color: '#915F25' }}
                                    onClick={() => {repeatOrder(order)}}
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
                )
              }
            </Box>
          </Card>
        </Grid>

        {/* Рекомендуем */}
        <Grid item xs={12} md={4}>
          <Card
            sx={{
              borderRadius: 3,
              boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
              border: '1px solid rgba(145, 95, 37, 0.1)',
              p: 3,
            }}
          >
            <Typography
              variant="h6"
              sx={{ mb: 3, fontFamily: 'Playfair Display' }}
            >
              Рекомендуем попробовать
            </Typography>
            { !recommendedItem && (
              <Typography
              sx={{ fontFamily: 'Helvetica', fontWeight: 'bold', mb: 1 }}
              >
                Выбираем, что Вам порекоммендовать..
              </Typography>
            )}
            { recommendedItem && (
              <Box sx={{ textAlign: 'center', py: 2 }}>
                <Typography
                  sx={{ fontFamily: 'Helvetica', fontWeight: 'bold', mb: 1 }}
                >
                  {recommendedItem.recipe_name}
                </Typography>

                <Typography
                  sx={{
                    fontFamily: 'Helvetica',
                    color: 'text.secondary',
                    mb: 2,
                    fontSize: '0.9rem',
                  }}
                >
                  {recommendedItem.description}
                </Typography>

                <Typography
                  sx={{ fontFamily: 'Helvetica', fontWeight: 600, mb: 2 }}
                >
                  {recommendedItem.price} ₽
                </Typography>

                <Button
                  variant="outlined"
                  size="small"
                  onClick={() => addItem(recommendedItem)}
                  sx={{
                    borderColor: '#915F25',
                    color: '#915F25',
                    '&:hover': {
                      borderColor: '#E29542',
                      backgroundColor: 'rgba(226,149,66,0.08)',
                    },
                  }}
                >
                  Добавить в корзину
                </Button>
              </Box>
            )}
          </Card>
        </Grid>
      </Grid>
    </Box>
  );
};

export default ClientOverview;
