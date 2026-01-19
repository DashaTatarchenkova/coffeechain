// frontend/src/pages/client/components/Profile.jsx
import React, { useState } from 'react';
import {
  Box, Typography,
  Grid, Card,
  CardContent, Avatar,
  TextField, Button,
  Divider, Chip,
  Tab, Tabs,
  List, ListItem,
  ListItemIcon, ListItemText,
  Switch, IconButton,
} from '@mui/material';
import {
  Person as PersonIcon,
  Email as EmailIcon,
  Phone as PhoneIcon,
  LocationOn as LocationIcon,
  CalendarToday as CalendarIcon,
  Star as StarIcon,
  Edit as EditIcon,
  Save as SaveIcon,
  Notifications as NotificationsIcon,
  Security as SecurityIcon,
  Favorite as FavoriteIcon,
  History as HistoryIcon,
  CreditCard as CreditCardIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import api from '../../../api';

const ClientProfile = () => {
  const [tabValue, setTabValue] = useState(0);
  const [isEditing, setIsEditing] = useState(false);
  const [userData, setUserData] = useState({
    firstName: 'Иван',
    lastName: 'Петров',
    email: 'ivan@example.com',
    phone: '+7 (999) 123-45-67',
    birthDate: '1990-05-15',
    address: 'Екатеринбург, ул. Малышева, д.21, кв.12',
    notifications: true,
    newsletter: true,
  });

  // Смена пароля
  const [currentPassword, setCurrentPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [passwordError, setPasswordError] = useState('');
  const [passwordSuccess, setPasswordSuccess] = useState('');

  const stats = [
    { label: 'Всего заказов', value: '24', icon: <HistoryIcon />, color: '#2196f3' },
    { label: 'Избранное', value: '8', icon: <FavoriteIcon />, color: '#f44336' },
    { label: 'Сумма покупок', value: '₽45,240', icon: <CreditCardIcon />, color: '#4caf50' },
  ];

  const handleTabChange = (event, newValue) => {
    setTabValue(newValue);
  };

  const handleEditToggle = () => {
    setIsEditing(!isEditing);
  };

  const handleSave = () => {
    // Логика сохранения данных
    setIsEditing(false);
  };

  const handleInputChange = (field, value) => {
    setUserData(prev => ({ ...prev, [field]: value }));
  };

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Мой профиль
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={4}>
          <Card sx={{ borderRadius: 3, mb: 3 }}>
            <CardContent sx={{ textAlign: 'center' }}>
              <Avatar
                sx={{
                  width: 120,
                  height: 120,
                  backgroundColor: '#E29542',
                  fontSize: '3rem',
                  mx: 'auto',
                  mb: 3,
                  border: '4px solid #915F25',
                }}
              >
                {userData.firstName.charAt(0)}
              </Avatar>
              
              <Typography variant="h5" sx={{ fontFamily: 'Playfair Display', fontWeight: 700, mb: 1 }}>
                {userData.firstName} {userData.lastName}
              </Typography>
              
              <Chip
                label="Премиум клиент"
                color="warning"
                size="small"
                sx={{ mb: 3, fontFamily: 'Helvetica' }}
              />
              
              <Box sx={{ display: 'flex', justifyContent: 'center', gap: 2 }}>
                <IconButton
                  onClick={handleEditToggle}
                  sx={{ 
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    color: '#E29542',
                    '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.2)' }
                  }}
                >
                  <EditIcon />
                </IconButton>
                
                {isEditing && (
                  <IconButton
                    onClick={handleSave}
                    sx={{ 
                      backgroundColor: '#E29542',
                      color: 'white',
                      '&:hover': { backgroundColor: '#915F25' }
                    }}
                  >
                    <SaveIcon />
                  </IconButton>
                )}
              </Box>
            </CardContent>
          </Card>

          <Card sx={{ borderRadius: 3 }}>
            <CardContent>
              <Typography variant="h6" sx={{ mb: 3, fontFamily: 'Playfair Display' }}>
                Статистика
              </Typography>
              
              <Grid container spacing={2}>
                {stats.map((stat, index) => (
                  <Grid item xs={6} key={index}>
                    <motion.div
                      initial={{ opacity: 0, scale: 0.9 }}
                      animate={{ opacity: 1, scale: 1 }}
                      transition={{ duration: 0.3, delay: index * 0.1 }}
                    >
                      <Box sx={{ textAlign: 'center', p: 2, borderRadius: 2, backgroundColor: 'rgba(145, 95, 37, 0.05)' }}>
                        <Box sx={{ color: stat.color, mb: 1 }}>
                          {stat.icon}
                        </Box>
                        <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>
                          {stat.value}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>
                          {stat.label}
                        </Typography>
                      </Box>
                    </motion.div>
                  </Grid>
                ))}
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={8}>
          <Card sx={{ borderRadius: 3, mb: 3 }}>
            <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
              <Tabs value={tabValue} onChange={handleTabChange}>
                <Tab label="Основное" icon={<PersonIcon />} iconPosition="start" />
                <Tab label="Настройки" icon={<NotificationsIcon />} iconPosition="start" />
                <Tab label="Безопасность" icon={<SecurityIcon />} iconPosition="start" />
              </Tabs>
            </Box>
            
            <CardContent>
              {tabValue === 0 && (
                <Grid container spacing={3}>
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Имя"
                      value={userData.firstName}
                      onChange={(e) => handleInputChange('firstName', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <PersonIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Фамилия"
                      value={userData.lastName}
                      onChange={(e) => handleInputChange('lastName', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <PersonIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Email"
                      value={userData.email}
                      onChange={(e) => handleInputChange('email', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <EmailIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Телефон"
                      value={userData.phone}
                      onChange={(e) => handleInputChange('phone', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <PhoneIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Дата рождения"
                      type="date"
                      value={userData.birthDate}
                      onChange={(e) => handleInputChange('birthDate', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <CalendarIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                  
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Адрес"
                      value={userData.address}
                      onChange={(e) => handleInputChange('address', e.target.value)}
                      disabled={!isEditing}
                      InputProps={{
                        startAdornment: <LocationIcon sx={{ mr: 1, color: '#915F25' }} />,
                      }}
                    />
                  </Grid>
                </Grid>
              )}
              
              {tabValue === 1 && (
                <List>
                  <ListItem>
                    <ListItemIcon>
                      <NotificationsIcon sx={{ color: '#915F25' }} />
                    </ListItemIcon>
                    <ListItemText
                      primary="Уведомления"
                      secondary="Получать уведомления о статусе заказов"
                      primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 600 }}
                      secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    />
                    <Switch
                      checked={userData.notifications}
                      onChange={(e) => handleInputChange('notifications', e.target.checked)}
                      color="warning"
                    />
                  </ListItem>
                  
                  <ListItem>
                    <ListItemIcon>
                      <EmailIcon sx={{ color: '#915F25' }} />
                    </ListItemIcon>
                    <ListItemText
                      primary="Email рассылка"
                      secondary="Получать новости и специальные предложения"
                      primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 600 }}
                      secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    />
                    <Switch
                      checked={userData.newsletter}
                      onChange={(e) => handleInputChange('newsletter', e.target.checked)}
                      color="warning"
                    />
                  </ListItem>
                </List>
              )}
              
              {tabValue === 2 && (
                <Grid container spacing={3}>
                  <Grid item xs={12}>
                    <Typography variant="h6" sx={{ mb: 2, fontFamily: 'Playfair Display' }}>
                      Смена пароля
                    </Typography>
                  </Grid>
                  
                  <Grid item xs={12}>
                    <TextField
                      fullWidth
                      label="Текущий пароль"
                      type="password"
                      value={currentPassword}
                      onChange={(e) => setCurrentPassword(e.target.value)}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Новый пароль"
                      type="password"
                      value={newPassword}
                      onChange={(e) => setNewPassword(e.target.value)}
                    />
                  </Grid>
                  
                  <Grid item xs={12} md={6}>
                    <TextField
                      fullWidth
                      label="Подтверждение пароля"
                      type="password"
                      value={confirmPassword}
                      onChange={(e) => setConfirmPassword(e.target.value)}
                    />
                  </Grid>

                  {passwordError && (
                    <Grid item xs={12}>
                      <Typography color="error">{passwordError}</Typography>
                    </Grid>
                  )}

                  {passwordSuccess && (
                    <Grid item xs={12}>
                      <Typography color="success.main">{passwordSuccess}</Typography>
                    </Grid>
                  )}

                  <Grid item xs={12}>
                    <Button
                      variant="contained"
                      sx={{ backgroundColor: '#E29542', '&:hover': { backgroundColor: '#915F25' } }}
                      onClick={async () => {
                        setPasswordError('');
                        setPasswordSuccess('');
                
                        // Проверка совпадения нового пароля и подтверждения
                        if (newPassword !== confirmPassword) {
                          setPasswordError('Новый пароль и подтверждение не совпадают');
                          return;
                        }
                
                        const change_password = {
                          old_password: currentPassword,
                          new_password: newPassword,
                          confirm_password: confirmPassword
                        };
                
                        try {
                          const response = await api.post('users/change-password/', change_password);
                          if (response.status === 200) {
                            setPasswordSuccess('Пароль успешно обновлён!');
                            setCurrentPassword('');
                            setNewPassword('');
                            setConfirmPassword('');
                          }
                        } catch (err) {
                          setPasswordError(
                            err.response?.data?.old_password ||
                            err.response?.data?.new_password ||
                            err.response?.data?.confirm_password ||
                            'Ошибка при обновлении пароля'
                          );
                        }
                      }}
                    >
                      Обновить пароль
                    </Button>
                  </Grid>
                </Grid>
              )}
            </CardContent>
          </Card>

        </Grid>
      </Grid>
    </Box>
  );
};

export default ClientProfile;
