import React from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Divider,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
} from '@mui/material';
import {
  AttachMoney as MoneyIcon,
  TrendingUp as TrendingUpIcon,
  ReceiptLong as ReceiptIcon,
} from '@mui/icons-material';

const StatCard = ({ title, value, icon }) => (
  <Card
    sx={{
      height: '100%',
      borderRadius: 3,
      boxShadow: '0 4px 20px rgba(0,0,0,0.08)',
    }}
  >
    <CardContent>
      <Box
        sx={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          mb: 2,
        }}
      >
        <Typography
          sx={{
            fontFamily: 'Helvetica',
            fontWeight: 600,
            color: '#915F25',
          }}
        >
          {title}
        </Typography>

        <Box
          sx={{
            width: 44,
            height: 44,
            borderRadius: '50%',
            backgroundColor: 'rgba(226, 149, 66, 0.15)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            color: '#E29542',
          }}
        >
          {icon}
        </Box>
      </Box>

      <Typography
        variant="h4"
        sx={{
          fontFamily: 'Playfair Display',
          fontWeight: 700,
          color: '#0F0F0F',
        }}
      >
        {value}
      </Typography>
    </CardContent>
  </Card>
);

const revenueData = [
  { date: '2026-01-01', shop: 'Кофейня Уралмаш', amount: '₽ 12 450', payment: 'Наличные' },
  { date: '2026-01-01', shop: 'Кофейня на ВИЗе', amount: '₽ 8 320', payment: 'Карта' },
  { date: '2026-01-02', shop: 'Кофейня на Тверской', amount: '₽ 14 120', payment: 'Карта' },
  { date: '2026-01-02', shop: 'Кофейня в центре', amount: '₽ 6 780', payment: 'Наличные' },
];

const AdminRevenue = () => {
  return (
    <Box>
      {/* Заголовок */}
      <Typography
        variant="h4"
        sx={{
          fontFamily: 'Playfair Display',
          fontWeight: 700,
          mb: 1,
          color: '#0F0F0F',
        }}
      >
        Финансы
      </Typography>

      <Typography
        sx={{
          fontFamily: 'Helvetica',
          color: '#915F25',
          mb: 4,
        }}
      >
        Общая статистика доходов и заказов
      </Typography>

      {/* Карточки */}
      <Grid container spacing={3} mb={5}>
        <Grid item xs={12} md={4}>
          <StatCard
            title="Выручка за сегодня"
            value="₽ 12 450"
            icon={<MoneyIcon />}
          />
        </Grid>

        <Grid item xs={12} md={4}>
          <StatCard
            title="Выручка за месяц"
            value="₽ 348 200"
            icon={<TrendingUpIcon />}
          />
        </Grid>

        <Grid item xs={12} md={4}>
          <StatCard
            title="Средний чек"
            value="₽ 420"
            icon={<ReceiptIcon />}
          />
        </Grid>
      </Grid>

      {/* Таблица доходов */}
      <Card
        sx={{
          borderRadius: 3,
          boxShadow: '0 4px 20px rgba(0,0,0,0.08)',
        }}
      >
        <CardContent>
          <Typography
            variant="h6"
            sx={{
              fontFamily: 'Playfair Display',
              fontWeight: 700,
              mb: 3,
            }}
          >
            Детализация доходов
          </Typography>

          <TableContainer component={Paper} sx={{ boxShadow: 'none' }}>
            <Table>
              <TableHead>
                <TableRow sx={{ backgroundColor: 'rgba(226,149,66,0.1)' }}>
                  <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Дата</TableCell>
                  <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Кофейня</TableCell>
                  <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Сумма</TableCell>
                  <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Способ оплаты</TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {revenueData.map((row, index) => (
                  <TableRow key={index} hover>
                    <TableCell sx={{ fontFamily: 'Helvetica' }}>{row.date}</TableCell>
                    <TableCell sx={{ fontFamily: 'Helvetica' }}>{row.shop}</TableCell>
                    <TableCell sx={{ fontFamily: 'Helvetica' }}>{row.amount}</TableCell>
                    <TableCell sx={{ fontFamily: 'Helvetica' }}>{row.payment}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </CardContent>
      </Card>
    </Box>
  );
};

export default AdminRevenue;
