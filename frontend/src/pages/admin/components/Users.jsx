import React, { useState, useEffect } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Avatar,
  Chip,
  IconButton,
  TextField,
  InputAdornment,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  MenuItem,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Tabs,
  Tab,
} from '@mui/material';
import {
  Search as SearchIcon,
  FilterList as FilterIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  Person as PersonIcon,
  Email as EmailIcon,
  Phone as PhoneIcon,
  CalendarToday as CalendarIcon,
  Add as AddIcon,
  CheckCircle as CheckCircleIcon,
  Block as BlockIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useApi } from '../../../api';

const AdminUsers = () => {
  const [tabValue, setTabValue] = useState(0);
  const [search, setSearch] = useState('');
  const [openDialog, setOpenDialog] = useState(false);
  const [clients, setClientsByUserId] = useState({});

  const {data: dataUser, loading: loadingUser , error: errorUser} = useApi('users/users/');
  const {data: dataClient, loading: loadingClient , error: errorClient} = useApi('clients/clients/');
  const users = dataUser?.results ?? [];
  
  useEffect(() => {
    if (dataClient?.results) {
      const mappedClients = dataClient.results.reduce((acc, client) => {
        if (client.user_id) {
          acc[client.user_id] = {
            total_orders: client.total_orders,
            total_spent: client.total_spent,
          };
        }
        return acc;
      }, {});
      setClientsByUserId(mappedClients);
    }
  }, [dataClient]);

  // console.log(users);
  // console.log(clients);
  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const handleOpenDialog = () => {
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
  };

  const filteredUsers = users.filter(user => {
    const matchesSearch = user.first_name.toLowerCase().includes(search.toLowerCase()) ||
                         user.email.toLowerCase().includes(search.toLowerCase());
    const matchesTab = tabValue === 0 || 
                      (tabValue === 1 && user.user_type === 'client') ||
                      (tabValue === 2 && user.user_type === 'staff') ||
                      (tabValue === 3 && user.user_type === 'admin');
    return matchesSearch && matchesTab;
  });

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
          Управление пользователями
        </Typography>
        <Button
        href='http://localhost:8000/admin/users/customuser/'
          variant="contained"
          startIcon={<AddIcon />}
          onClick={handleOpenDialog}
          sx={{
            backgroundColor: '#E29542',
            '&:hover': { backgroundColor: '#915F25' }
          }}
        >
          Добавить пользователя
        </Button>
      </Box>

      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <CardContent>
          <Grid container spacing={2} alignItems="center">
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                placeholder="Поиск пользователей..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <SearchIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                  },
                }}
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <Box sx={{ display: 'flex', justifyContent: 'flex-end', gap: 2 }}>
                <TextField
                  select
                  size="small"
                  defaultValue="all"
                  sx={{ minWidth: 150 }}
                >
                  <MenuItem value="all">Все статусы</MenuItem>
                  <MenuItem value="active">Активные</MenuItem>
                  <MenuItem value="inactive">Неактивные</MenuItem>
                </TextField>
                <Button
                  variant="outlined"
                  startIcon={<FilterIcon />}
                  sx={{ borderColor: '#915F25', color: '#915F25' }}
                >
                  Фильтры
                </Button>
              </Box>
            </Grid>
          </Grid>
        </CardContent>
      </Card>

      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
          <Tabs value={tabValue} onChange={handleTabChange}>
            <Tab label="Все пользователи" />
            <Tab label="Клиенты" />
            <Tab label="Сотрудники" />
            <Tab label="Администраторы" />
          </Tabs>
        </Box>
      </Card>

      <TableContainer component={Paper} sx={{ borderRadius: 3 }}>
        <Table>
          <TableHead sx={{ backgroundColor: '#f5f5f5' }}>
            <TableRow>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Пользователь</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Роль</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Статус</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Заказы</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Сумма покупок</TableCell>
              <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Дата регистрации</TableCell>
              {/* <TableCell sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>Действия</TableCell> */}
            </TableRow>
          </TableHead>
          {(loadingUser || loadingClient) && (
            <Box sx={{ textAlign: 'center', py: 8 }}>
              <Typography>Загрузка пользователей...</Typography>
            </Box>
          )}
          {(errorUser || errorClient) && (
            <Box sx={{ textAlign: 'center', py: 8 }}>
              <Typography color="error">Ошибка загрузки пользователей</Typography>
            </Box>
          )}
          {(!loadingClient || !loadingClient) && (!errorClient || !errorUser) &&
            (<TableBody>
              {filteredUsers.map((user) => (
                <TableRow key={user.id} hover>
                  <TableCell>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                      <Avatar
                        sx={{
                          backgroundColor: user.avatarColor,
                          color: 'white',
                        }}
                      >
                        {user.username.charAt(0)}
                      </Avatar>
                      <Box>
                        <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 500 }}>
                          {user.first_name + ' ' + user.last_name}
                        </Typography>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 0.5 }}>
                          <EmailIcon sx={{ fontSize: 14, color: '#915F25' }} />
                          <Typography variant="body2" sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                            {user.email}
                          </Typography>
                        </Box>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 1, mt: 0.5 }}>
                          <PhoneIcon sx={{ fontSize: 14, color: '#915F25' }} />
                          <Typography variant="body2" sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                            {user.phone}
                          </Typography>
                        </Box>
                      </Box>
                    </Box>
                  </TableCell>
                  <TableCell>
                    <Chip
                      label={user.user_type === 'admin' ? 'Администратор' : user.user_type === 'staff' ? 'Сотрудник' : 'Клиент'}
                      size="small"
                      sx={{
                        backgroundColor: user.user_type === 'admin' ? 'rgba(226, 149, 66, 0.1)' : user.user_type === 'staff' ? 'rgba(226, 149, 66, 0.1)' : 'rgba(33, 150, 243, 0.1)',
                        color: user.user_type === 'admin' ? '#E29542' : user.user_type === 'staff' ? '#E29542' : '#2196f3',
                        fontFamily: 'Helvetica',
                      }}
                    />
                  </TableCell>
                  <TableCell>
                    <Chip
                      label={user.is_active ? 'Активен' : 'Неактивен'}
                      size="small"
                      icon={user.is_active ? <CheckCircleIcon /> : <BlockIcon />}
                      color={user.is_active ? 'success' : 'default'}
                      sx={{ fontFamily: 'Helvetica' }}
                    />
                  </TableCell>
                  <TableCell>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 500 }}>
                      {clients[user.id]?.total_orders ?? ''}
                    </Typography>
                  </TableCell>
                  <TableCell>
                    <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 500, color: '#4caf50' }}>
                      {clients[user.id]?.total_spent ?? ''}
                    </Typography>
                  </TableCell>
                  <TableCell>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <CalendarIcon sx={{ fontSize: 16, color: '#915F25' }} />
                      <Typography sx={{ fontFamily: 'Helvetica' }}>
                        {new Intl.DateTimeFormat('ru', {dateStyle: 'short', timeStyle: "short"}).format(new Date(user.created_at))}
                      </Typography>
                    </Box>
                  </TableCell>
                  {/* <TableCell>
                    <Box sx={{ display: 'flex', gap: 1 }}>
                      <IconButton size="small" sx={{ color: '#2196f3' }}>
                        <EditIcon fontSize="small" />
                      </IconButton>
                      <IconButton size="small" sx={{ color: '#f44336' }}>
                        <DeleteIcon fontSize="small" />
                      </IconButton>
                    </Box>
                  </TableCell> */}
                </TableRow>
              ))}
            </TableBody>)
          }
        </Table>
      </TableContainer>

      {/* Диалог добавления пользователя */}
      <Dialog open={openDialog} onClose={handleCloseDialog} maxWidth="sm" fullWidth>
        <DialogTitle sx={{ fontFamily: 'Playfair Display' }}>
          Добавить пользователя
        </DialogTitle>
        <DialogContent>
          <Box sx={{ pt: 2, display: 'flex', flexDirection: 'column', gap: 2 }}>
            <TextField fullWidth label="Имя" variant="outlined" />
            <TextField fullWidth label="Email" variant="outlined" type="email" />
            <TextField fullWidth label="Телефон" variant="outlined" />
            <TextField select fullWidth label="Роль" defaultValue="client" variant="outlined">
              <MenuItem value="client">Клиент</MenuItem>
              <MenuItem value="admin">Администратор</MenuItem>
            </TextField>
            <TextField fullWidth label="Пароль" variant="outlined" type="password" />
            <TextField fullWidth label="Подтверждение пароля" variant="outlined" type="password" />
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={handleCloseDialog} sx={{ color: '#915F25' }}>
            Отмена
          </Button>
          <Button
            onClick={handleCloseDialog}
            variant="contained"
            sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
          >
            Создать
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default AdminUsers;
