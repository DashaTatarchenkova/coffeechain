import React, { useState } from 'react';
import {
  Modal,
  Box,
  Typography,
  TextField,
  Button,
  IconButton,
  Alert,
  CircularProgress,
  InputAdornment,
} from '@mui/material';
import { Close as CloseIcon, Email as EmailIcon } from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useForm } from 'react-hook-form';
import { yupResolver } from '@hookform/resolvers/yup';
import * as yup from 'yup';
import { useAuth } from '../../context/AuthContext';

const schema = yup.object({
  email: yup
    .string()
    .email('Введите корректный email')
    .required('Email обязателен'),
});

const ForgotPasswordModal = () => {
  const { authModal, closeAuthModal, resetPassword } = useAuth();
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState('');
  const [error, setError] = useState('');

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
    setSuccess('');
    closeAuthModal();
  };

  const onSubmit = async ({ email }) => {
    setLoading(true);
    setError('');
    setSuccess('');

    const result = await resetPassword(email);

    if (!result.success) {
      setError(result.message || 'Ошибка отправки письма');
    } else {
      setSuccess('Мы отправили письмо для восстановления пароля');
    }

    setLoading(false);
  };

  const isOpen = authModal === 'forgot-password';

  return (
    <Modal open={isOpen} onClose={handleClose}>
      <motion.div
        initial={{ opacity: 0, scale: 0.9 }}
        animate={isOpen ? { opacity: 1, scale: 1 } : {}}
        transition={{ duration: 0.3 }}
      >
        <Box
          sx={{
            maxWidth: 420,
            mx: 'auto',
            mt: '10%',
            bgcolor: 'background.paper',
            borderRadius: 3,
            boxShadow: '0 20px 60px rgba(0,0,0,0.3)',
            overflow: 'hidden',
          }}
        >
          <Box
            sx={{
              p: 3,
              background: 'linear-gradient(135deg, #915F25, #E29542)',
              color: 'white',
              position: 'relative',
            }}
          >
            <IconButton
              onClick={handleClose}
              sx={{ position: 'absolute', right: 12, top: 12, color: 'white' }}
            >
              <CloseIcon />
            </IconButton>

            <Typography
              variant="h5"
              sx={{ fontFamily: 'Playfair Display', textAlign: 'center' }}
            >
              Восстановление пароля
            </Typography>
          </Box>

          <Box sx={{ p: 4 }}>
            {error && <Alert severity="error" sx={{ mb: 2 }}>{error}</Alert>}
            {success && <Alert severity="success" sx={{ mb: 2 }}>{success}</Alert>}

            <form onSubmit={handleSubmit(onSubmit)}>
              <TextField
                fullWidth
                label="Email"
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
              />

              <Button
                fullWidth
                type="submit"
                disabled={loading}
                sx={{
                  mt: 3,
                  py: 1.5,
                  backgroundColor: '#E29542',
                  color: 'white',
                  '&:hover': { backgroundColor: '#915F25' },
                }}
              >
                {loading ? (
                  <CircularProgress size={24} sx={{ color: 'white' }} />
                ) : (
                  'Отправить письмо'
                )}
              </Button>
            </form>
          </Box>
        </Box>
      </motion.div>
    </Modal>
  );
};

export default ForgotPasswordModal;
