import React from 'react';
import {
  Box,
  Typography,
  Card,
  CardContent,
  Stack,
  Chip,
} from '@mui/material';
import { motion } from 'framer-motion';
import { useNotifications } from '../../../context/NotificationContext';

const ClientNotifications = () => {
  const { notifications, markAsRead } = useNotifications();

  return (
    <Box>
      <Typography
        variant="h4"
        sx={{ mb: 4, fontFamily: 'Playfair Display' }}
      >
        Уведомления
      </Typography>

      <Stack spacing={2}>
        {notifications.map((n) => (
          <motion.div
            key={n.id}
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <Card
              onClick={() => markAsRead(n.id)}
              sx={{
                cursor: 'pointer',
                borderRadius: 3,
                border: n.isRead
                  ? '1px solid rgba(0,0,0,0.08)'
                  : '2px solid #E29542',
                backgroundColor: n.isRead
                  ? '#fff'
                  : 'rgba(226, 149, 66, 0.08)',
                transition: '0.2s',
                '&:hover': {
                  transform: 'translateY(-2px)',
                },
              }}
            >
              <CardContent sx={{ display: 'flex', gap: 2 }}>
                <Box sx={{ color: '#E29542' }}>{n.icon}</Box>

                <Box sx={{ flexGrow: 1 }}>
                  <Typography fontWeight={600}>
                    {n.title}
                  </Typography>
                  <Typography
                    variant="body2"
                    color="text.secondary"
                    sx={{ mb: 1 }}
                  >
                    {n.message}
                  </Typography>
                  <Typography variant="caption" color="text.secondary">
                    {n.date}
                  </Typography>
                </Box>

                {!n.isRead && (
                  <Chip
                    label="Новое"
                    size="small"
                    color="warning"
                  />
                )}
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </Stack>
    </Box>
  );
};

export default ClientNotifications;
