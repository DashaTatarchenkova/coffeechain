// frontend/src/pages/client/components/Orders.jsx
import React, { useState, useEffect } from 'react';
import api, {useApi} from '../../../api';
import {
  Box, Typography,
  Grid, Card,
  CardContent, Chip,
  Button, Tabs,
  Tab, Accordion,
  AccordionSummary, AccordionDetails,
  List, ListItem,
  ListItemText,
} from '@mui/material';
import {
  ExpandMore as ExpandMoreIcon,
  Visibility as ViewIcon,
  Repeat as RepeatIcon,
  Star as StarIcon,
  Store as StoreIcon,
  CheckCircle as CheckCircleIcon,
  AccessTime as TimeIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useCart } from '../../../context/CartContext';

const ClientOrders = () => {
  const [tabValue, setTabValue] = useState(0);

  const {data, loading, err} = useApi('orders/orders/');
  const { addItem } = useCart();
  const orders = data?.results ?? [];

  const repeatOrder = async (order) => {
    for (const item of order.items){
      const recipe = await api.get(`recipes/recipes/${item.recipe}`)
      // console.log(recipe.data);
      addItem(recipe.data);
    }
  }
  // console.log(orders);
  const statusConfig = {
    completed: { label: 'Выполнен', color: 'success', icon: <CheckCircleIcon /> },
    ready: { label: 'Готов', color: 'success', icon: <CheckCircleIcon /> },
    preparing: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    pending: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    confirmed: { label: 'Готовится', color: 'info', icon: <TimeIcon /> },
    cancelled: { label: 'Отменен', color: 'error', icon: <TimeIcon /> },
  };

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const filteredOrders = orders.filter(order => {
    if (tabValue === 0) return true;
    if (tabValue === 1) return order.status === 'completed';
    if (tabValue === 2) return order.status === 'ready';
    if (tabValue === 3) return ((order.status === 'preparing') || (order.status === 'pending') || (order.status === 'confirmed'));
    if (tabValue === 4) return order.status === 'cancelled';
    return true;
  });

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
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        История заказов
      </Typography>

      <Card sx={{ 
        mb: 4, 
        borderRadius: 3, 
        position: 'sticky', 
        top: '65px',
        zIndex: 10
      }}>
        <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
          <Tabs value={tabValue} onChange={handleTabChange}>
            <Tab label="Все заказы" />
            <Tab label="Выполненные" />
            <Tab label="Готовые" />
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
            Сделать заказ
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
      )}

      {(orders.length - filteredOrders.length) > 0 && (
        <Box sx={{ mt: 4, display: 'flex', justifyContent: 'center' }}>
          <Button
            onClick={() => {setTabValue(0)}}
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
