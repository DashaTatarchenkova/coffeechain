// frontend/src/pages/client/components/Cart.jsx
import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Button,
  IconButton,
  TextField,
  Divider,
  Chip,
  Stepper,
  Step,
  StepLabel,
  Paper,
  List,
  ListItem,
  MenuItem,
} from '@mui/material';
import {
  Add as AddIcon,
  Remove as RemoveIcon,
  Delete as DeleteIcon,
  ShoppingCart as CartIcon,
  CheckCircle as CheckCircleIcon,
  ArrowBack as ArrowBackIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useNavigate } from 'react-router-dom';

import { useCart } from '../../../context/CartContext';
import { useAuth } from '../../../context/AuthContext';
import api, { useApi } from '../../../api';

const ClientCart = () => {
  const [activeStep, setActiveStep] = useState(0);

  const [pickupPoint, setPickupPoint] = useState('');
  const [pickupTime, setPickupTime] = useState(null);

  const [cardNumber, setCardNumber] = useState('');
  const [cardExpiry, setCardExpiry] = useState('');
  const [cardCVV, setCardCVV] = useState('');

  const [errors, setErrors] = useState({
    cardNumber: '',
    cardExpiry: '',
    cardCVV: '',
  });

  const validateCardData = () => {
    let valid = true;
    const newErrors = { cardNumber: '', cardExpiry: '', cardCVV: '' };
  
    // Проверка номера карты: 16 цифр
    if (!/^\d{16}$/.test(cardNumber.replace(/\s+/g, ''))) {
      newErrors.cardNumber = 'Введите корректный номер карты (16 цифр)';
      valid = false;
    }
  
    // Проверка MM/YY
    if (!/^(0[1-9]|1[0-2])\/\d{2}$/.test(cardExpiry)) {
      newErrors.cardExpiry = 'Введите корректный срок (MM/YY)';
      valid = false;
    }
  
    // Проверка CVV: 3 цифры
    if (!/^\d{3}$/.test(cardCVV)) {
      newErrors.cardCVV = 'Введите корректный CVV (3 цифры)';
      valid = false;
    }
    setErrors(newErrors);
    return valid;
  };

  const { cartItems, addItem, removeItem, handleRemoveItem, paymentMethod, setPaymentMethod } = useCart();
  const { user } = useAuth();
  const navigate = useNavigate();

  // console.log(user);

  const steps = ['Корзина', 'Самовывоз', 'Оплата', 'Подтверждение'];

  const { data: dataShops, loading: loadShops, error: errShops } = useApi('coffeeshops/shops/');
  const pickupPoints = dataShops?.results ?? [];

  // console.log(cartItems);

  const totalPrice = cartItems.reduce(
    (sum, item) => sum + item.price * item.quantity,
    0
  );

  const handleNext = () => setActiveStep((prev) => prev + 1);
  const handleBack = () => setActiveStep((prev) => prev - 1);
  const makeOrder = async () => {
    if (paymentMethod === 'card' && !validateCardData()) return;

    let sendingData = {
      client: user.client_id,
      coffee_shop: pickupPoint,
      order_type: 'online',
      paymentMethod: paymentMethod,
    }
    const response = await api.post('orders/orders/', sendingData);
    const order = response.data.id;
    for (const item of cartItems) {
      await api.post('orders/order-items/', {
        order: order,
        recipe: item.id,
        quantity: item.quantity,
        customizations: [],
      });
      handleRemoveItem(item.id);
    }

    setActiveStep(activeStep + 1);
}

  const renderStepContent = (step) => {
    switch (step) {
      // КОРЗИНА 
      case 0:
        return (
          <Grid container spacing={3}>
            <Grid item xs={12} md={8}>
              <Card sx={{ borderRadius: 3 }}>
                <CardContent>
                  <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                    Товары в корзине ({cartItems.length})
                  </Typography>

                  {cartItems.length === 0 ? (
                    <Box sx={{ textAlign: 'center', py: 4 }}>
                      <CartIcon sx={{ fontSize: 64, color: '#E29542', mb: 2 }} />
                      <Typography sx={{ mb: 3 }}>
                        Ваша корзина пуста
                      </Typography>
                      <Button
                        variant="contained"
                        onClick={() => navigate('/client/menu')}
                        sx={{ backgroundColor: '#E29542' }}
                      >
                        Перейти в меню
                      </Button>
                    </Box>
                  ) : (
                    <List>
                      {cartItems.map((item, index) => (
                        <motion.div
                          key={item.id}
                          initial={{ opacity: 0, x: -20 }}
                          animate={{ opacity: 1, x: 0 }}
                          transition={{ duration: 0.3, delay: index * 0.1 }}
                        >
                          <ListItem sx={{ py: 2 }}>
                            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, width: '100%' }}>
                              <Box sx={{ flexGrow: 1 }}>
                                <Typography sx={{ fontWeight: 600 }}>
                                  {item.recipe_name}
                                </Typography>
                                <Typography color="text.secondary">
                                  {item.price} ₽
                                </Typography>
                              </Box>

                              <IconButton onClick={() => removeItem(item.id)}>
                                <RemoveIcon />
                              </IconButton>
                              <Typography>{item.quantity}</Typography>
                              <IconButton onClick={() => addItem(item.id)}>
                                <AddIcon />
                              </IconButton>

                              <IconButton
                                onClick={() => handleRemoveItem(item.id)}
                                sx={{ color: 'error.main' }}
                              >
                                <DeleteIcon />
                              </IconButton>
                            </Box>
                          </ListItem>
                        </motion.div>
                      ))}
                    </List>
                  )}
                </CardContent>
              </Card>
            </Grid>

            <Grid item xs={12} md={4}>
              <Card sx={{ borderRadius: 3 }}>
                <CardContent>
                  <Typography variant="h6" sx={{ mb: 3 }}>
                    Итого
                  </Typography>

                  <Box sx={{ display: 'flex', justifyContent: 'space-between' }}>
                    <Typography>Сумма:</Typography>
                    <Typography fontWeight={600}>
                      {totalPrice.toLocaleString('ru-RU')} ₽
                    </Typography>
                  </Box>

                  <Button
                    fullWidth
                    sx={{ mt: 3, backgroundColor: '#E29542' }}
                    variant="contained"
                    disabled={cartItems.length === 0}
                    onClick={handleNext}
                  >
                    Оформить заказ
                  </Button>
                </CardContent>
              </Card>
            </Grid>
          </Grid>
        );

      // САМОВЫВОЗ 
      case 1:
        return (
          <Card sx={{ borderRadius: 3, p: 3 }}>
            <Typography variant="h6" sx={{ mb: 3 }}>
              Самовывоз
            </Typography>

            <Grid container spacing={3}>
              <Grid item xs={12}>
                <TextField
                  select
                  fullWidth
                  label="Точка самовывоза"
                  value={pickupPoint}
                  onChange={(e) => setPickupPoint(e.target.value)}
                >
                  {pickupPoints.map((point) => (
                    <MenuItem key={point.id} value={point.id} sx={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-start'}}>
                      <Typography fontWeight={600}>{point.name}</Typography>
                      <Typography variant="body2" color="text.secondary">
                        {point.address}
                      </Typography>
                    </MenuItem>
                  ))}
                </TextField>
              </Grid>

              <Grid item xs={12}>
                <Typography sx={{ mb: 2, fontWeight: 600 }}>
                  Время самовывоза
                </Typography>

                <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                  {[
                    'Как можно скорее',
                    '10:00–12:00',
                    '12:00–14:00',
                    '14:00–16:00',
                    '16:00–18:00',
                    '18:00–20:00',
                  ].map((time) => (
                    <Chip
                      key={time}
                      label={time}
                      clickable
                      disabled={!pickupPoint}
                      onClick={() => setPickupTime(time)}
                      sx={{
                        border:
                          pickupTime === time
                            ? '2px solid #E29542'
                            : '1px solid rgba(0,0,0,0.2)',
                        backgroundColor:
                          pickupTime === time
                            ? 'rgba(226,149,66,0.15)'
                            : 'transparent',
                      }}
                    />
                  ))}
                </Box>
              </Grid>
            </Grid>
          </Card>
        );

      //ОПЛАТА
      case 2:
        const methods = [
          { id: 'card', title: 'Картой онлайн', description: 'Оплата банковской картой на сайте' },
          { id: 'sbp', title: 'СБП', description: 'Оплата через Систему быстрых платежей' },
          { id: 'cash', title: 'При получении', description: 'Наличными или картой в кофейне' },
        ];
        
      return (
          <Card sx={{ borderRadius: 3, p: 3 }}>
            <Typography variant="h6" sx={{ mb: 3 }}>
              Способ оплаты
            </Typography>
            <Box sx={{ display: 'flex', gap: 2, mb: 3 }}>
            {methods.map((method) =>  (
                <Chip
                  key={method.id}
                  label={method.title}
                  clickable
                  color={paymentMethod.id === method.id ? 'primary' : 'default'}
                  onClick={() => setPaymentMethod(method.id)}
                  sx={{
                    border:
                      paymentMethod === method.id
                        ? '2px solid #E29542'
                        : '1px solid rgba(0,0,0,0.2)',
                    backgroundColor:
                      paymentMethod === method.id
                        ? 'rgba(226,149,66,0.15)'
                        : 'transparent',
                        color: 'text.primary',         
                        fontWeight: 400,
                        transition: '0.2s',
                  }}
                />
              ))}
            </Box>

            {paymentMethod === 'card' && (
              <Grid container spacing={2}>
                <Grid item xs={12}>
                  <TextField fullWidth label="Номер карты" 
                              value={cardNumber}
                              onChange={(e) => setCardNumber(e.target.value)}
                              error={!!errors.cardNumber}
                              helperText={errors.cardNumber}/>
                </Grid>
                <Grid item xs={6}>
                  <TextField fullWidth label="MM/YY" 
                              value={cardExpiry}
                              onChange={(e) => setCardExpiry(e.target.value)}
                              error={!!errors.cardExpiry}
                              helperText={errors.cardExpiry}/>
                </Grid>
                <Grid item xs={6}>
                  <TextField fullWidth label="CVV" 
                              value={cardCVV}
                              onChange={(e) => setCardCVV(e.target.value)}
                              error={!!errors.cardCVV}
                              helperText={errors.cardCVV}/>
                </Grid>
              </Grid>
            )}
          </Card>
        );

      //  ПОДТВЕРЖДЕНИЕ 
      case 3:
        return (
          <Box sx={{ textAlign: 'center', py: 6 }}>
            <CheckCircleIcon sx={{ fontSize: 80, color: '#4caf50', mb: 2 }} />
            <Typography variant="h4" sx={{ mb: 2 }}>
              Заказ оформлен!
            </Typography>
            <Typography color="text.secondary">
              Мы будем ждать вас в выбранное время ☕
            </Typography>
            <Typography sx={{ mt: 2 }}>
            Способ оплаты: {paymentMethod === 'card' ? 'Картой онлайн' :
                              paymentMethod === 'sbp' ? 'СБП' : 'Наличными/Картой при получении'}
            </Typography>
          </Box>
        );

      default:
        return null;
    }
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4 }}>
        Оформление заказа
      </Typography>

      <Stepper activeStep={activeStep} sx={{ mb: 5 }}>
        {steps.map((label) => (
          <Step key={label}>
            <StepLabel>{label}</StepLabel>
          </Step>
        ))}
      </Stepper>

      {renderStepContent(activeStep)}
      {activeStep > 0 && activeStep < 2 && (
        <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 4 }}>
          <Button onClick={handleBack}>Назад</Button>
          <Button
            variant="contained"
            sx={{ backgroundColor: '#E29542' }}
            onClick={handleNext}
            disabled={
              (activeStep === 1 && (!pickupPoint || !pickupTime)) ||
              (activeStep === 2 && !paymentMethod)
            }
          >
            Продолжить
          </Button>
        </Box>
      )}
      {activeStep === 2 && (
        <Box sx={{ display: 'flex', justifyContent: 'space-between', mt: 4 }}>
          <Button onClick={handleBack}>Назад</Button>
          <Button
            variant="contained"
            sx={{ backgroundColor: '#E29542' }}
            onClick={makeOrder}
          >
            Оформить заказ
          </Button>
        </Box>
      )}
    </Box>
  );
};

export default ClientCart;
