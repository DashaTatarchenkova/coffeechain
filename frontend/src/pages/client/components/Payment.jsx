import React, { useState } from 'react';
import {
  Box,
  Card,
  Typography,
  Grid,
  Button,
  Radio,
  Stack,
  Icon,
} from '@mui/material';
import {
  CreditCard as CardIcon,
  Payments as CashIcon,
  QrCode2 as QrIcon,
} from '@mui/icons-material';
import { useCart } from '../../../context/CartContext';

const methods = [
  {
    id: 'card',
    title: 'Картой онлайн',
    description: 'Оплата банковской картой на сайте',
    icon: <CardIcon />,
  },
  {
    id: 'sbp',
    title: 'СБП',
    description: 'Оплата через Систему быстрых платежей',
    icon: <QrIcon />,
  },
  {
    id: 'cash',
    title: 'При получении',
    description: 'Наличными или картой в кофейне',
    icon: <CashIcon />,
  },
];

const PaymentPage = () => {
  const { paymentMethod, setPaymentMethod } = useCart();
  const [ choosenMethod, setMethod ]  = useState(paymentMethod? paymentMethod : '' );

  return (
    <Box>
      <Typography
        variant="h4"
        sx={{ mb: 4, fontFamily: 'Playfair Display' }}
      >
        Способ оплаты
      </Typography>

      <Grid container spacing={3}>
        {methods.map((method) => {
          const selected = choosenMethod === method.id;

          return (
            <Grid item xs={12} md={4} key={method.id}>
              <Card
                onClick={() => {setMethod(method.id)}}
                sx={{
                  p: 3,
                  cursor: 'pointer',
                  borderRadius: 3,
                  border: selected
                    ? '2px solid #E29542'
                    : '1px solid rgba(145,95,37,0.15)',
                  backgroundColor: selected
                    ? 'rgba(226,149,66,0.08)'
                    : '#fff',
                  transition: '0.2s',
                }}
              >
                <Stack direction="row" spacing={2} alignItems="center">
                  <Radio checked={selected} />
                  <Box sx={{ color: '#E29542' }}>{method.icon}</Box>
                </Stack>

                <Typography
                  sx={{
                    mt: 2,
                    fontFamily: 'Playfair Display',
                    fontWeight: 600,
                  }}
                >
                  {method.title}
                </Typography>

                <Typography
                  sx={{
                    fontFamily: 'Helvetica',
                    fontSize: '0.9rem',
                    color: 'text.secondary',
                    mt: 1,
                  }}
                >
                  {method.description}
                </Typography>
              </Card>
            </Grid>
          );
        })}
      </Grid>
      <Box sx={{ mt: 5, textAlign: 'right' }}>
        <Button
          variant="contained"
          onClick={() => {setPaymentMethod(choosenMethod)}}
          disabled={!choosenMethod}
          sx={{
            backgroundColor: '#E29542',
            '&:hover': { backgroundColor: '#915F25' },
          }}
        >
          Подтвердить способ оплаты
        </Button>
      </Box>
    </Box>
  );
};

export default PaymentPage;
