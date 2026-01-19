import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  Avatar,
  TextField,
  Button,
  Divider,
  Tabs,
  Tab,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Switch,
  IconButton,
  Chip,
} from '@mui/material';
import {
  Person as PersonIcon,
  Email as EmailIcon,
  Phone as PhoneIcon,
  CalendarToday as CalendarIcon,
  Edit as EditIcon,
  Save as SaveIcon,
  Notifications as NotificationsIcon,
  Security as SecurityIcon,
} from '@mui/icons-material';
import api from '../../../api';

const AdminProfile = () => {
  const [tabValue, setTabValue] = useState(0);
  const [isEditing, setIsEditing] = useState(false);
  const [userData, setUserData] = useState({
    firstName: 'Алексей',
    lastName: 'Иванов',
    email: 'admin@example.com',
    phone: '+7 (999) 555-66-77',
    birthDate: '1985-09-12',
    notifications: true,
  });

  // Смена пароля
  const [currentPassword, setCurrentPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [passwordError, setPasswordError] = useState('');
  const [passwordSuccess, setPasswordSuccess] = useState('');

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
        {/* Левая колонка: аватар и статистика */}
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
                label="Администратор"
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
                    '&:hover': { backgroundColor: 'rgba(226, 149, 66, 0.2)' },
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
                      '&:hover': { backgroundColor: '#915F25' },
                    }}
                  >
                    <SaveIcon />
                  </IconButton>
                )}
              </Box>
            </CardContent>
          </Card>
        </Grid>

        {/* Правая колонка: табы */}
        <Grid item xs={12} md={8}>
          <Card sx={{ borderRadius: 3 }}>
            <Box sx={{ borderBottom: 1, borderColor: 'divider' }}>
              <Tabs value={tabValue} onChange={handleTabChange}>
                <Tab label="Основное" icon={<PersonIcon />} iconPosition="start" />
                <Tab label="Настройки" icon={<NotificationsIcon />} iconPosition="start" />
                <Tab label="Безопасность" icon={<SecurityIcon />} iconPosition="start" />
              </Tabs>
            </Box>

            <CardContent>
              {/* Основное */}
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
                </Grid>
              )}

              {/* Настройки */}
              {tabValue === 1 && (
                <List>
                  <ListItem>
                    <ListItemText
                      primary="Уведомления"
                      secondary="Получать уведомления о заказах"
                      primaryTypographyProps={{ fontFamily: 'Helvetica', fontWeight: 600 }}
                      secondaryTypographyProps={{ fontFamily: 'Helvetica' }}
                    />
                    <Switch
                      checked={userData.notifications}
                      onChange={(e) => handleInputChange('notifications', e.target.checked)}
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

export default AdminProfile;
