import React, { useState, useEffect } from 'react';
import {
  Grid, Paper, Typography, Box, Card, CardContent, Button,
  TextField, MenuItem,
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
import { useApi } from '../../../api';
import { useShop } from '../../../context/ShopContext';

const AdminOverview = () => {
  const [pickupPoint, setPickupPoint] = useState('summary');
  const { data: dataShops, loading: loadShops, error: errShops } = useApi('coffeeshops/shops/');
  const pickupPoints = dataShops?.results ?? [];
  const { handleSetShop, pickedShop, shopStats } = useShop();

  useEffect(() => {if (pickupPoint) 
    handleSetShop(pickupPoint);
  },[pickupPoint, handleSetShop]);
  // console.log(shopStats);s
    const stats = !loadShops && !errShops ? [
      { title: 'Общая выручка', value: `${shopStats.total_revenue}₽`, icon: <MoneyIcon />, color: '#ff9800'},
      { title: 'Всего заказов', value: `${shopStats.total_orders}`, icon: <CartIcon />, color: '#2196f3'},
      { title: 'Чистая прибыль', value: `${shopStats.marginal_profit}₽`, icon: <MoneyIcon />, color: '#4caf50'},
      ...(pickupPoint === 'summary' ? [{ title: 'Кофейни', value: `${shopStats.total_shops}`, icon: <StoreIcon />, color: '#9c27b0' }] : [])
    ] : [];

  return (
    <Box>

      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
          Обзор системы
        </Typography>

        <Box sx={{ width: 350 }}>
          <TextField
            select
            fullWidth
            label="Выбрать кофейню"
            value={pickupPoint}
            onChange={(e) => setPickupPoint(e.target.value)}
            variant="outlined"
            InputLabelProps={{ shrink: true }}
          >
            <MenuItem
                key={'summary'}
                value={'summary'}
                sx={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start' }}
              >
                <Typography fontWeight={600}>Все кофейни</Typography>
              </MenuItem>
            {pickupPoints.map((point) => (
              <MenuItem
                key={point.id}
                value={point.id}
                sx={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start' }}
              >
                <Typography fontWeight={600}>{point.name}</Typography>
                <Typography variant="body2" color="text.secondary">
                  {point.address}
                </Typography>
              </MenuItem>
            ))}
          </TextField>
        </Box>
      </Box>


      <Grid container spacing={2}>
        {loadShops && (
          <Box sx={{ textAlign: 'center', py: 8 }}>
            <Typography>Загрузка кофеен...</Typography>
          </Box>
        )}
        {errShops && (
          <Box sx={{ textAlign: 'center', py: 8 }}>
            <Typography color="error">
              Ошибка при загрузке кофеен
            </Typography>
          </Box>
        )}
        {!loadShops && !errShops && stats.map((stat, index) => (
          <Grid item xs={12} sm={6} md={pickupPoint === 'all' ? 3 : 4} key={index}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
              sx={{
                height: '100%'            
              }}
            >
              <Card
                sx={{
                  borderRadius: 3,
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                  border: '1px solid rgba(145, 95, 37, 0.1)',
                  height: '100%'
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
                      {/* <Typography
                        variant="body2"
                        sx={{
                          color: stat.change.startsWith('+') ? '#4caf50' : '#f44336',
                          fontWeight: 'medium',
                          fontFamily: 'Helvetica'
                        }}
                      >
                        {stat.change}
                      </Typography> */}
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
                href='http://localhost:8000/admin/purchases/purchase/add/'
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
                href='http://localhost:8000/admin/recipes/recipe/add/'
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
                href='http://localhost:3001/d/6bbfe7c6-e2ae-44f6-9716-4960b99f43bb/coffeechain-business-metrics?orgId=1&from=now-1y&to=now&timezone=browser'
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
