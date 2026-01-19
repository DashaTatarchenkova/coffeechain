import React, { useState } from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Tabs,
  Tab,
  Grid,
  Button,
  Chip,
  List,
  ListItem,
  ListItemText,
  Checkbox
} from '@mui/material';

import {
  Inventory2 as InventoryIcon,
  History as HistoryIcon,
  WarningAmber as WarningIcon,
  CheckCircle as OkIcon,
  Repeat as RepeatIcon
} from '@mui/icons-material';
import { useApi } from '../../../api';

import { motion } from 'framer-motion';
const AdminOrders = () => {
  const [tab, setTab] = useState(0);

  const { data: dataProduct, loading: loadProduct, error: errProduct } = useApi('products/products/');
  const { data: dataOrders, loading: loadOrders, error: errOrders } = useApi('purchases/purchases/');

  // === MOCK DATA ===
  const stock = dataProduct?.results ?? [];
  const orders = dataOrders?.results ?? [];

  // const orders = [
  //   { id: 201, created_at: '12 марта 2024', total_price: '12 500 ₽', supplier_name: 'CoffeeTrade' },
  //   { id: 198, created_at: '05 марта 2024', total_price: '9 800 ₽', supplier_name: 'MilkCorp' }
  // ];

  const statusConfig = {
    out_of_stock: { label: 'Критично', color: 'error', icon: <WarningIcon /> },
    near_of_stock: { label: 'Мало', color: 'warning', icon: <WarningIcon /> },
    active: { label: 'OK', color: 'success', icon: <OkIcon /> }
  };

  return (
    <Box>
      {/* ===== Заголовок ===== */}
      <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 4 }}>
        <Typography
          variant="h4"
          sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}
        >
          Управление заказами
        </Typography>

        <Button
          href='http://localhost:8000/admin/purchases/purchase/add/'
          variant="contained"
          sx={{
            backgroundColor: '#E29542',
            '&:hover': { backgroundColor: '#915F25' }
          }}
        >
          Сделать заказ
        </Button>
      </Box>

      {/* ===== Основная карточка ===== */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.3 }}
      >
        <Card
          sx={{
            borderRadius: 3,
            boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
            border: '1px solid rgba(145, 95, 37, 0.1)',
          }}
        >
          <CardContent sx={{ p: 3 }}>
            {/* ===== Tabs ===== */}
            <Tabs
              value={tab}
              onChange={(_, value) => setTab(value)}
              textColor="warning"
              indicatorColor="warning"
              sx={{ mb: 3 }}
            >
              <Tab
                icon={<InventoryIcon />}
                iconPosition="start"
                label="Остатки"
                sx={{ fontFamily: 'Helvetica' }}
              />
              <Tab
                icon={<HistoryIcon />}
                iconPosition="start"
                label="История заказов"
                sx={{ fontFamily: 'Helvetica' }}
              />
            </Tabs>

            {/* ===== ОСТАТКИ ===== */}
            {tab === 0 && (
              <Grid container spacing={2}>
                {loadProduct && (
                  <Grid item xs={12}>
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ duration: 0.2 }}
                    >
                      <Box sx={{ textAlign: 'center', py: 8 }}>
                        <Typography>Загрузка продуктов...</Typography>
                      </Box>
                    </motion.div>
                  </Grid>
                )}
                {errProduct && (
                  <Grid item xs={12}>
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ duration: 0.2 }}
                    >
                      <Box sx={{ textAlign: 'center', py: 8 }}>
                        <Typography color="error">Ошибка загрузки продуктов</Typography>
                      </Box>
                    </motion.div>
                  </Grid>
                )}
                {!loadProduct && !errProduct && stock.map((item, index) => (
                  <Grid item xs={12} key={item.id}>
                    <motion.div
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ duration: 0.2, delay: index * 0.05 }}
                    >
                      <Card sx={{ borderRadius: 2 }}>
                        <CardContent
                          sx={{
                            display: 'flex',
                            alignItems: 'center',
                            justifyContent: 'space-between'
                          }}
                        >
                          <Box>
                            <Typography
                              sx={{
                                fontFamily: 'Helvetica',
                                fontWeight: 600
                              }}
                            >
                              {item.name}
                            </Typography>
                            <Typography
                              sx={{
                                fontFamily: 'Helvetica',
                                color: 'text.secondary'
                              }}
                            >
                              Остаток: {item.amount}
                            </Typography>
                          </Box>

                          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                            <Chip
                              icon={statusConfig[item.status].icon}
                              label={statusConfig[item.status].label}
                              color={statusConfig[item.status].color}
                            />

                            <Checkbox
                              color="warning"
                              defaultChecked={item.status === 'critical'}
                            />
                          </Box>
                        </CardContent>
                      </Card>
                    </motion.div>
                  </Grid>
                ))}
              </Grid>
            )}

            {/* ===== ИСТОРИЯ ЗАКАЗОВ ===== */}
            {tab === 1 && (
              <List>
                {loadOrders && (
                  <motion.div
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.2 }}
                  >
                    <ListItem
                      sx={{
                        borderRadius: 2,
                        mb: 2,
                        border: '1px solid rgba(145, 95, 37, 0.15)',
                      }} >
                      <ListItemText
                        primary={'Загрузка заказов...'}
                      primaryTypographyProps={{
                        fontFamily: 'Helvetica',
                        fontWeight: 600
                      }}/>
                    </ListItem>
                  </motion.div>
                )}
                {errOrders && (
                  <motion.div
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.2 }}
                  >
                    <ListItem
                      sx={{
                        borderRadius: 2,
                        mb: 2,
                        border: '1px solid rgba(145, 95, 37, 0.15)',
                      }} >
                      <ListItemText
                        primary={'Ошибка загрузки заказов...'}
                        primaryTypographyProps={{
                          fontFamily: 'Helvetica',
                          fontWeight: 600
                        }} />
                    </ListItem>
                  </motion.div>
                )}
                {!loadOrders && !errOrders && orders.map((order, index) => (
                  <motion.div
                    key={order.id}
                    initial={{ opacity: 0, y: 10 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.2, delay: index * 0.05 }}
                  >
                    <ListItem
                      sx={{
                        borderRadius: 2,
                        mb: 2,
                        border: '1px solid rgba(145, 95, 37, 0.15)',
                      }}
                      secondaryAction={
                        <Button
                          variant="outlined"
                          startIcon={<RepeatIcon />}
                          sx={{
                            borderColor: '#915F25',
                            color: '#915F25'
                          }}
                        >
                          Повторить
                        </Button>
                      }
                    >
                      <ListItemText
                        primary={`Заказ #${order.purchase_number}`}
                        secondary={`${new Intl.DateTimeFormat('ru', {dateStyle: 'short', timeStyle: "short"}).format(new Date(order.created_at))} • ${order.supplier_name} • ${order.total_price}`}
                        primaryTypographyProps={{
                          fontFamily: 'Helvetica',
                          fontWeight: 600
                        }}
                        secondaryTypographyProps={{
                          fontFamily: 'Helvetica'
                        }}
                      />
                    </ListItem>
                  </motion.div>
                ))}
              </List>
            )}
          </CardContent>
        </Card>
      </motion.div>
    </Box>
  );
};

export default AdminOrders;


