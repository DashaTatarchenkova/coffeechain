// src/pages/client/components/Settings.jsx
import React, { useState } from 'react';
import { Box, Typography, List, ListItem, ListItemIcon, ListItemText, Switch, Divider } from '@mui/material';
import { Notifications as NotificationsIcon, Email as EmailIcon } from '@mui/icons-material';

const ClientSettings = () => {
  const [notifications, setNotifications] = useState(true);
  const [newsletter, setNewsletter] = useState(true);

  return (
    <Box>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
        Настройки
      </Typography>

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
            checked={notifications}
            onChange={(e) => setNotifications(e.target.checked)}
            color="warning"
          />
        </ListItem>

        <Divider />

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
            checked={newsletter}
            onChange={(e) => setNewsletter(e.target.checked)}
            color="warning"
          />
        </ListItem>
      </List>
    </Box>
  );
};

export default ClientSettings;
