import React, { useState } from 'react';
import {
  Modal,
  Box,
  Typography,
  TextField,
  Button,
  IconButton,
  Divider,
  Alert,
  CircularProgress,
  InputAdornment,
  FormControlLabel,
  Checkbox,
} from '@mui/material';
import {
  Close as CloseIcon,
  Person as PersonIcon,
  Email as EmailIcon,
  Lock as LockIcon,
  Phone as PhoneIcon,
  Visibility as VisibilityIcon,
  VisibilityOff as VisibilityOffIcon,
} from '@mui/icons-material';
import { useForm } from 'react-hook-form';
import { yupResolver } from '@hookform/resolvers/yup';
import * as yup from 'yup';
import { useAuth } from '../../context/AuthContext';
import { motion } from 'framer-motion';

const schema = yup.object({
  firstName: yup
    .string()
    .required('Имя обязательно для заполнения')
    .min(2, 'Имя должно содержать минимум 2 символа'),
  lastName: yup
    .string()
    .required('Фамилия обязательна для заполнения')
    .min(2, 'Фамилия должна содержать минимум 2 символа'),
  email: yup
    .string()
    .email('Введите корректный email')
    .required('Email обязателен для заполнения'),
  phone: yup
    .string()
    .matches(/^\+?[0-9]{10,15}$/, 'Введите корректный номер телефона')
    .required('Телефон обязателен для заполнения'),
  password: yup
    .string()
    .min(8, 'Пароль должен содержать минимум 8 символов')
    .matches(/[A-Z]/, 'Пароль должен содержать хотя бы одну заглавную букву')
    .matches(/[0-9]/, 'Пароль должен содержать хотя бы одну цифру')
    .required('Пароль обязателен для заполнения'),
  confirmPassword: yup
    .string()
    .oneOf([yup.ref('password'), null], 'Пароли должны совпадать')
    .required('Подтверждение пароля обязательно'),
  agreeToTerms: yup
    .boolean()
    .oneOf([true], 'Вы должны принять условия использования')
    .required(),
});

const RegisterModal = () => {
  const { authModal, register: registerUser, closeAuthModal, openLoginModal } = useAuth();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm({
    resolver: yupResolver(schema),
  });

  const handleClose = () => {
    reset();
    setError('');
    closeAuthModal();
  };

  const handleSwitchToLogin = () => {
    handleClose();
    openLoginModal();
  };

  const onSubmit = async (data) => {
    setLoading(true);
    setError('');
    
    const userData = {
      username: data.email.split('@')[0],
      first_name: data.firstName,
      last_name: data.lastName,
      email: data.email,
      phone: data.phone,
      password: data.password,
      password_confirm: data.confirmPassword
    };
    
    const result = await registerUser(userData);
    
    if (!result.success) {
      setError(result.message || 'Ошибка регистрации');
    }
    
    setLoading(false);
  };

  const handleShowPassword = () => {
    setShowPassword(!showPassword);
  };

  const handleShowConfirmPassword = () => {
    setShowConfirmPassword(!showConfirmPassword);
  };

  const isOpen = authModal === 'register';

  return (
    <Modal
      open={isOpen}
      onClose={handleClose}
      closeAfterTransition
      sx={{
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        p: 2,
      }}
    >
      <motion.div
        initial={{ opacity: 0, scale: 0.9, y: 20 }}
        animate={isOpen ? { opacity: 1, scale: 1, y: 0 } : { opacity: 0, scale: 0.9, y: 20 }}
        transition={{ duration: 0.3 }}
      >
        <Box
          sx={{
            maxWidth: 600,
            width: '100%',
            maxHeight: '90vh',
            overflowY: 'auto',
            bgcolor: 'background.paper',
            borderRadius: 3,
            boxShadow: '0 20px 60px rgba(0, 0, 0, 0.3)',
            position: 'relative',
          }}
        >
          {/* Заголовок */}
          <Box
            sx={{
              p: 4,
              pb: 3,
              background: 'linear-gradient(135deg, #915F25 0%, #E29542 100%)',
              color: 'white',
              position: 'sticky',
              top: 0,
              zIndex: 1,
            }}
          >
            <IconButton
              onClick={handleClose}
              sx={{
                position: 'absolute',
                right: 16,
                top: 16,
                color: 'white',
              }}
            >
              <CloseIcon />
            </IconButton>
            
            <Typography
              variant="h4"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                textAlign: 'center',
              }}
            >
              Регистрация
            </Typography>
            
            <Typography
              sx={{
                textAlign: 'center',
                mt: 1,
                opacity: 0.9,
                fontFamily: 'Helvetica',
              }}
            >
              Создайте аккаунт клиента
            </Typography>
          </Box>

          {/* Форма */}
          <Box sx={{ p: 4 }}>
            {error && (
              <Alert
                severity="error"
                sx={{ mb: 3, borderRadius: 2 }}
                onClose={() => setError('')}
              >
                {error}
              </Alert>
            )}

            <form onSubmit={handleSubmit(onSubmit)}>
              <Grid container spacing={2}>
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Имя"
                    variant="outlined"
                    margin="normal"
                    {...register('firstName')}
                    error={!!errors.firstName}
                    helperText={errors.firstName?.message}
                    InputProps={{
                      startAdornment: (
                        <InputAdornment position="start">
                          <PersonIcon sx={{ color: '#915F25' }} />
                        </InputAdornment>
                      ),
                    }}
                    sx={{
                      '& .MuiOutlinedInput-root': {
                        borderRadius: 2,
                        '&:hover fieldset': {
                          borderColor: '#E29542',
                        },
                      },
                    }}
                  />
                </Grid>

                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Фамилия"
                    variant="outlined"
                    margin="normal"
                    {...register('lastName')}
                    error={!!errors.lastName}
                    helperText={errors.lastName?.message}
                    InputProps={{
                      startAdornment: (
                        <InputAdornment position="start">
                          <PersonIcon sx={{ color: '#915F25' }} />
                        </InputAdornment>
                      ),
                    }}
                    sx={{
                      '& .MuiOutlinedInput-root': {
                        borderRadius: 2,
                        '&:hover fieldset': {
                          borderColor: '#E29542',
                        },
                      },
                    }}
                  />
                </Grid>
              </Grid>

              <TextField
                fullWidth
                label="Email"
                variant="outlined"
                margin="normal"
                {...register('email')}
                error={!!errors.email}
                helperText={errors.email?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <EmailIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Телефон"
                variant="outlined"
                margin="normal"
                {...register('phone')}
                error={!!errors.phone}
                helperText={errors.phone?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <PhoneIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Пароль"
                type={showPassword ? 'text' : 'password'}
                variant="outlined"
                margin="normal"
                {...register('password')}
                error={!!errors.password}
                helperText={errors.password?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <LockIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton onClick={handleShowPassword} edge="end">
                        {showPassword ? (
                          <VisibilityOffIcon sx={{ color: '#915F25' }} />
                        ) : (
                          <VisibilityIcon sx={{ color: '#915F25' }} />
                        )}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <TextField
                fullWidth
                label="Подтверждение пароля"
                type={showConfirmPassword ? 'text' : 'password'}
                variant="outlined"
                margin="normal"
                {...register('confirmPassword')}
                error={!!errors.confirmPassword}
                helperText={errors.confirmPassword?.message}
                InputProps={{
                  startAdornment: (
                    <InputAdornment position="start">
                      <LockIcon sx={{ color: '#915F25' }} />
                    </InputAdornment>
                  ),
                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton onClick={handleShowConfirmPassword} edge="end">
                        {showConfirmPassword ? (
                          <VisibilityOffIcon sx={{ color: '#915F25' }} />
                        ) : (
                          <VisibilityIcon sx={{ color: '#915F25' }} />
                        )}
                      </IconButton>
                    </InputAdornment>
                  ),
                }}
                sx={{
                  '& .MuiOutlinedInput-root': {
                    borderRadius: 2,
                    '&:hover fieldset': {
                      borderColor: '#E29542',
                    },
                  },
                }}
              />

              <FormControlLabel
                control={
                  <Checkbox
                    {...register('agreeToTerms')}
                    sx={{
                      color: '#915F25',
                      '&.Mui-checked': {
                        color: '#E29542',
                      },
                    }}
                  />
                }
                label={
                  <Typography sx={{ fontFamily: 'Helvetica', fontSize: '0.9rem' }}>
                    Я соглашаюсь с{' '}
                    <a
                      href="/terms"
                      target="_blank"
                      rel="noopener noreferrer"
                      style={{
                        color: '#E29542',
                        textDecoration: 'none',
                      }}
                    >
                      условиями использования
                    </a>{' '}
                    и{' '}
                    <a
                      href="/privacy"
                      target="_blank"
                      rel="noopener noreferrer"
                      style={{
                        color: '#E29542',
                        textDecoration: 'none',
                      }}
                    >
                      политикой конфиденциальности
                    </a>
                  </Typography>
                }
                sx={{ mt: 2, mb: 3 }}
              />
              {errors.agreeToTerms && (
                <Typography color="error" sx={{ ml: 4, mt: -2, mb: 2, fontSize: '0.75rem' }}>
                  {errors.agreeToTerms.message}
                </Typography>
              )}

              <Button
                type="submit"
                fullWidth
                variant="contained"
                disabled={loading}
                sx={{
                  py: 1.5,
                  borderRadius: 2,
                  backgroundColor: '#E29542',
                  '&:hover': {
                    backgroundColor: '#915F25',
                  },
                  '&:disabled': {
                    backgroundColor: 'rgba(226, 149, 66, 0.5)',
                  },
                }}
              >
                {loading ? (
                  <CircularProgress size={24} sx={{ color: 'white' }} />
                ) : (
                  'Зарегистрироваться'
                )}
              </Button>
            </form>

            <Divider sx={{ my: 4 }}>
              <Typography
                sx={{
                  color: 'text.secondary',
                  fontFamily: 'Helvetica',
                  px: 2,
                }}
              >
                или
              </Typography>
            </Divider>

            <Box sx={{ textAlign: 'center' }}>
              <Typography
                sx={{
                  fontFamily: 'Helvetica',
                  color: 'text.secondary',
                  mb: 2,
                }}
              >
                Уже есть аккаунт?
              </Typography>
              
              <Button
                variant="outlined"
                onClick={handleSwitchToLogin}
                sx={{
                  borderColor: '#915F25',
                  color: '#915F25',
                  '&:hover': {
                    borderColor: '#E29542',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                  },
                }}
              >
                Войти в аккаунт
              </Button>
            </Box>

            <Typography
              sx={{
                mt: 4,
                textAlign: 'center',
                fontFamily: 'Helvetica',
                fontSize: '0.8rem',
                color: 'text.secondary',
              }}
            >
            </Typography>
          </Box>
        </Box>
      </motion.div>
    </Modal>
  );
};

// Добавляем импорт Grid
import { Grid } from '@mui/material';

export default RegisterModal;
