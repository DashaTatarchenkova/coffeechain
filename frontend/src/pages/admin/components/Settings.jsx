// src/pages/client/components/Settings.jsx
import React, { useState } from 'react';
import {
  Box,
  Typography,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Switch,
  Divider
} from '@mui/material';

import {
  Notifications as NotificationsIcon,
  Description as ApiIcon,
  Storage as DatabaseIcon,
  OpenInNew as OpenInNewIcon
} from '@mui/icons-material';

const ClientSettings = () => {
  const [notifications, setNotifications] = useState(true);

  const openLink = (url) => {
    window.open(url, '_blank', 'noopener,noreferrer');
  };

  return (
    <Box>
      <Typography
        variant="h4"
        sx={{ mb: 4, fontFamily: 'Playfair Display', color: '#0F0F0F' }}
      >
        Настройки
      </Typography>

      {/* === Пользовательские настройки === */}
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
      </List>

      <Divider sx={{ my: 3 }} />

      {/* === Системные === */}
      <Typography
        variant="h6"
        sx={{ mb: 2, fontFamily: 'Helvetica', fontWeight: 600 }}
      >
        Системные
      </Typography>

      <List>
        <ListItem button onClick={() => openLink('http://localhost:8000/swagger/')}>
          <ListItemIcon>
            <ApiIcon sx={{ color: '#915F25' }} />
          </ListItemIcon>
          <ListItemText
            primary="Документация API"
            secondary="Swagger / OpenAPI"
          />
          <OpenInNewIcon fontSize="small" />
        </ListItem>

        <Divider />

        <ListItem button onClick={() => openLink('http://localhost:5050')}>
          <ListItemIcon>
            <DatabaseIcon sx={{ color: '#915F25' }} />
          </ListItemIcon>
          <ListItemText
            primary="PgAdmin"
            secondary="Управление базой данных"
          />
          <OpenInNewIcon fontSize="small" />
        </ListItem>
      </List>
    </Box>
  );
};

export default ClientSettings;
