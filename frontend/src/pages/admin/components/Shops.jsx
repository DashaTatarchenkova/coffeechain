import React, { useState, useEffect } from 'react';
import {
  Box, Typography, Grid,
  Card, CardContent, CardActions,
  Button, Chip, IconButton,
  Dialog, DialogTitle, DialogContent,
  DialogActions, TextField, MenuItem,
  Table, TableBody, TableCell,
  TableContainer, TableHead, TableRow,
  Paper, Avatar,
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
import api, { useApi } from '../../../api';

const StatItem = ({ title, value }) => (
  <Grid item xs={12} sm={6} md={4}>
    <Paper sx={{ p: 2, textAlign: 'center' }}>
      <Typography variant="caption" color="text.secondary">
        {title}
      </Typography>
      <Typography variant="h6" fontWeight="bold">
        {value ?? '—'}
      </Typography>
    </Paper>
  </Grid>
);


const AdminShops = () => {
  // Диалоговые окна
  const [openDialog, setOpenDialog] = useState(false);
  const [statsDialogOpen, setStatsDialogOpen] = useState(false);
  const [selectedShop, setSelectedShop] = useState(null);


  const [shopStats, setShopStats] = useState({});
  const [statsLoading, setStatsLoading] = useState(false);

  const {data: dataShops, loading: loadShops, error: errShops } = useApi('coffeeshops/shops/');
  const shops = dataShops?.results ?? []
  useEffect(() => {
    if (!shops.length) return;
  
    const fetchStats = async () => {
      setStatsLoading(true);
      try {
        const responses = await Promise.all(
          shops.map(shop =>
            api.get(`coffeeshops/shops/${shop.id}/stats`)
          )
        );
  
        const statsMap = {};
        responses.forEach((res, index) => {
          statsMap[shops[index].id] = res.data;
        });
  
        setShopStats(statsMap);
      } catch (e) {
        console.error('Ошибка загрузки статистики', e);
      } finally {
        setStatsLoading(false);
      }
    };
  
    fetchStats();
  }, [shops]);

  const handleOpenStatsDialog = (shop) => {
    setSelectedShop(shop);
    setStatsDialogOpen(true);
  };
  
  const handleCloseStatsDialog = () => {
    setStatsDialogOpen(false);
    setSelectedShop(null);
  };

  if (loadShops){
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography>Загрузка кофеен...</Typography>
      </Box>
    );
  }
  if (errShops) {
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography color="error">
          Ошибка при загрузке кофеен
        </Typography>
      </Box>
    );
  }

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
        {!loadShops && !errShops && shops.map((shop, index) => (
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
                          label={shop.status === 'active' ? 'Активна' : shop.status === 'closed' ? 'Закрыта' : 'На обслуживании'}
                          size="small"
                          color={shop.status === 'active' ? 'success' : shop.status === 'closed' ? 'error' : 'warning'}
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
                        8:00 - 23:00
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <PeopleIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        Менеджер: {shop.manager?.full_name ?? 'Ещё не назначен'}
                      </Typography>
                    </Box>
                  </Box>
                  <Grid container spacing={2}>
                    <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#ff9800' }}>
                          {shopStats[shop.id]?.total_revenue ?? '0'}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Выручка
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#2196f3' }}>
                          {shopStats[shop.id]?.total_orders ?? '0'}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Заказы
                        </Typography>
                      </Box>
                    </Grid>
                    <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#4caf50' }}>
                          {shopStats[shop.id]?.marginal_profit ?? '0'}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Маржа
                        </Typography>
                      </Box>
                    </Grid>
                    {/* <Grid item xs={4}>
                      <Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#ff9800' }}>
                          {shop.rating}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Рейтинг
                        </Typography>
                      </Box>
                    </Grid> */}
                  </Grid>
                </CardContent>
                
                <CardActions sx={{ p: 2, pt: 0 }}>
                  <Button
                    fullWidth
                    variant="outlined"
                    size="small"
                    onClick={() => handleOpenStatsDialog(shop)}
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

      {/* Диалог детальной статистики */}
      <Dialog
        open={statsDialogOpen}
        onClose={handleCloseStatsDialog}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle sx={{ fontFamily: 'Playfair Display' }}>
          Детальная статистика — {selectedShop?.name}
        </DialogTitle>

        <DialogContent>
          {selectedShop && (
            <Grid container spacing={3} sx={{ mt: 1 }}>
              {/* Итоговые показатели */}
              <Grid item xs={12}>
                <Typography variant="h6">Итоговые показатели</Typography>
              </Grid>

              <StatItem title="Заказы" value={shopStats[selectedShop.id]?.total_orders} />
              <StatItem title="Выручка" value={shopStats[selectedShop.id]?.total_revenue} />
              <StatItem title="Маржа" value={shopStats[selectedShop.id]?.marginal_profit} />

              {/* План */}
              <Grid item xs={12}>
                <Typography variant="h6">План</Typography>
              </Grid>

              <StatItem title="План (месяц)" value={shopStats[selectedShop.id]?.monthly_target} />
              <StatItem
                title="Выполнение плана"
                value={`${shopStats[selectedShop.id]?.plan_completion_percent ?? 0}%`}
              />

              {/* Сегодня */}
              <Grid item xs={12}>
                <Typography variant="h6">Сегодня</Typography>
              </Grid>

              <StatItem title="Заказы сегодня" value={shopStats[selectedShop.id]?.today_orders} />
              <StatItem title="Выручка сегодня" value={shopStats[selectedShop.id]?.today_revenue} />

              {/* Неделя */}
              <Grid item xs={12}>
                <Typography variant="h6">Неделя</Typography>
              </Grid>

              <StatItem title="Заказы за неделю" value={shopStats[selectedShop.id]?.week_orders} />
              <StatItem title="Выручка за неделю" value={shopStats[selectedShop.id]?.week_revenue} />

              {/* Месяц */}
              <Grid item xs={12}>
                <Typography variant="h6">Месяц</Typography>
              </Grid>

              <StatItem title="Заказы за месяц" value={shopStats[selectedShop.id]?.month_orders} />
              <StatItem title="Выручка за месяц" value={shopStats[selectedShop.id]?.month_revenue} />

              {/* Средние */}
              <Grid item xs={12}>
                <Typography variant="h6">Средние значения</Typography>
              </Grid>

              <StatItem title="Среднедневная выручка" value={shopStats[selectedShop.id]?.avg_daily_revenue} />
              <StatItem title="Средненедельная выручка" value={shopStats[selectedShop.id]?.avg_weekly_revenue} />
              <StatItem title="Среднемесячная выручка" value={shopStats[selectedShop.id]?.avg_monthly_revenue} />
            </Grid>
          )}
        </DialogContent>

        <DialogActions>
          <Button onClick={handleCloseStatsDialog}>Закрыть</Button>
        </DialogActions>
      </Dialog>

    </Box>
  );
};

export default AdminShops;
