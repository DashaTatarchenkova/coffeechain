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
} from '@mui/material';
import {
  Close as CloseIcon,
  Email as EmailIcon,
  Lock as LockIcon,
  Visibility as VisibilityIcon,
  VisibilityOff as VisibilityOffIcon,
} from '@mui/icons-material';
import { useForm } from 'react-hook-form';
import { yupResolver } from '@hookform/resolvers/yup';
import * as yup from 'yup';
import { useAuth } from '../../context/AuthContext';
import { motion } from 'framer-motion';

const schema = yup.object({
  email: yup
    .string()
    .email('Введите корректный email')
    .required('Email обязателен для заполнения'),
  password: yup
    .string()
    .min(6, 'Пароль должен содержать минимум 6 символов')
    .required('Пароль обязателен для заполнения'),
});

const LoginModal = () => {
  const { authModal, login, closeAuthModal, openRegisterModal, openForgotPasswordModal } = useAuth();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [showPassword, setShowPassword] = useState(false);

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

  const handleSwitchToRegister = () => {
    handleClose();
    openRegisterModal();
  };

  const onSubmit = async (data) => {
    setLoading(true);
    setError('');
    
    const result = await login(data.email, data.password);
    
    if (!result.success) {
      setError(result.message || 'Ошибка авторизации');
    }
    
    setLoading(false);
  };

  const handleShowPassword = () => {
    setShowPassword(!showPassword);
  };

  const isOpen = authModal === 'login';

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
            maxWidth: 500,
            width: '100%',
            bgcolor: 'background.paper',
            borderRadius: 3,
            boxShadow: '0 20px 60px rgba(0, 0, 0, 0.3)',
            position: 'relative',
            overflow: 'hidden',
          }}
        >
          {/* Заголовок */}
          <Box
            sx={{
              p: 4,
              pb: 3,
              background: 'linear-gradient(135deg, #915F25 0%, #E29542 100%)',
              color: 'white',
              position: 'relative',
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
              Вход в систему
            </Typography>
            
            <Typography
              sx={{
                textAlign: 'center',
                mt: 1,
                opacity: 0.9,
                fontFamily: 'Helvetica',
              }}
            >
              Войдите в свой аккаунт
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

              <Box sx={{ textAlign: 'right', mt: 1, mb: 3 }}>
                <Button
                  type="button"
                  onClick={() => {
                    openForgotPasswordModal();
                  }}
                  sx={{
                    color: '#915F25',
                    fontFamily: 'Helvetica',
                    fontSize: '0.9rem',
                    '&:hover': {
                      backgroundColor: 'transparent',
                      color: '#E29542',
                    },
                  }}
                >
                  Забыли пароль?
                </Button>
              </Box>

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
                  'Войти'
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
                Ещё нет аккаунта?
              </Typography>
              
              <Button
                variant="outlined"
                onClick={handleSwitchToRegister}
                sx={{
                  borderColor: '#915F25',
                  color: '#915F25',
                  '&:hover': {
                    borderColor: '#E29542',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                  },
                }}
              >
                Создать аккаунт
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

export default LoginModal;
