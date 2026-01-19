import React, { createContext, useContext, useState, useMemo } from 'react';
import NotificationsIcon from '@mui/icons-material/Notifications';
import LocalCafeIcon from '@mui/icons-material/LocalCafe';
import LocalDrinkIcon from '@mui/icons-material/LocalDrink';

const NotificationContext = createContext();

export const NotificationProvider = ({ children }) => {
  const [notifications, setNotifications] = useState([
    {
      id: 1,
      title: 'Новый напиток в меню!',
      message: 'Попробуйте авторский эспрессо «Трифель»',
      date: '16.01.2026',
      icon: <LocalCafeIcon />,
      isRead: false,
    },
    {
      id: 2,
      title: 'Скидка на чай',
      message: 'Сегодня скидка 15% на все чаи',
      date: '15.01.2026',
      icon: <LocalDrinkIcon />,
      isRead: false,
    },
    {
      id: 3,
      title: 'Приветствие',
      message: 'Добро пожаловать в наш ЛК!',
      date: '14.01.2026',
      icon: <NotificationsIcon />,
      isRead: true, 
    },
  ]);

  const markAsRead = (id) => {
    setNotifications((prev) =>
      prev.map((n) =>
        n.id === id ? { ...n, isRead: true } : n
      )
    );
  };

  const unreadCount = useMemo(
    () => notifications.filter((n) => !n.isRead).length,
    [notifications]
  );

  return (
    <NotificationContext.Provider value={{ notifications, markAsRead, unreadCount }}>
      {children}
    </NotificationContext.Provider>
  );
};

export const useNotifications = () => {
  const ctx = useContext(NotificationContext);
  if (!ctx) throw new Error('useNotifications must be used within NotificationProvider');
  return ctx;
};
