import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardActions,
  Button,
  Chip,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  MenuItem,
  Avatar,
} from '@mui/material';
import {
  Add as AddIcon,
  Edit as EditIcon,
  Delete as DeleteIcon,
  Store as StoreIcon,
  LocationOn as LocationIcon,
  Phone as PhoneIcon,
  AccessTime as TimeIcon,
  People as PeopleIcon,
  CheckCircle as CheckCircleIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import {useApi} from '../../../api'

const ClientShops = () => {
  const [openDialog, setOpenDialog] = useState(false);
  const [selectedShop, setSelectedShop] = useState(null);

  const {data: dataShops, load: loadShops, error: errShops} = useApi('coffeeshops/shops/');
  const shops = dataShops?.results ?? [];


  if (loadShops){
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography>Загрузка кофеен...</Typography>
      </Box>
    );
  }
  if (errShops) {
    return (
      <Box sx={{ textAlign: 'center', py: 8 }}>
        <Typography color="error">
          Ошибка при загрузке кофеен
        </Typography>
      </Box>
    );
  }

  // console.log(shops);

  const shopStatus = {
    active: { label: 'Активна', color: 'success' },
    temporary_closed: {label: 'На обслуживании', color: 'warning'},
    renovation: {label: 'На обслуживании', color: 'warning'},
    closed: {label: 'Закрыта', color: 'error'}
  }

  const handleOpenDialog = (shop = null) => {
    setSelectedShop(shop);
    setOpenDialog(true);
  };

  const handleCloseDialog = () => {
    setOpenDialog(false);
    setSelectedShop(null);
  };

  const handleSaveShop = () => {
    // Логика сохранения кофейни
    handleCloseDialog();
  };

  return (
    <Box>
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 4 }}>
        <Typography variant="h4" sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}>
          Наши кофейнями
        </Typography>
      </Box>

      <Grid container spacing={3}>
        {shops.map((shop, index) => (
          <Grid item xs={12} md={6} key={shop.id}>
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.1 }}
            >
              <Card
                sx={{
                  borderRadius: 3,
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                  border: '1px solid rgba(145, 95, 37, 0.1)',
                  height: '100%',
                  display: 'flex',
                  flexDirection: 'column',
                }}
              >
                <CardContent sx={{ flexGrow: 1 }}>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start', mb: 2 }}>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                      <Avatar
                        sx={{
                          backgroundColor: 'rgba(226, 149, 66, 0.1)',
                          color: '#E29542',
                        }}
                      >
                        <StoreIcon />
                      </Avatar>
                      <Box>
                        <Typography variant="h6" sx={{ fontFamily: 'Playfair Display', fontWeight: 700 }}>
                          {shop.name}
                        </Typography>
                        <Chip
                          label={shopStatus[shop.status].label}
                          size="small"
                          color={shopStatus[shop.status].color}
                          sx={{ mt: 0.5 }}
                        />
                      </Box>
                    </Box>
                    {shop?.rating && (<Box sx={{ textAlign: 'center' }}>
                        <Typography variant="h6" sx={{ fontWeight: 'bold', color: '#ff9800' }}>
                          {shop.rating}
                        </Typography>
                        <Typography variant="caption" sx={{ fontFamily: 'Helvetica' }}>
                          Рейтинг
                        </Typography>
                    </Box>)
                    }
                  </Box>

                  <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1.5, mb: 3 }}>
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <LocationIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        {shop.address}
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <PhoneIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        {shop.phone}
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <TimeIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        08:00 - 23:00
                      </Typography>
                    </Box>
                    
                    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
                      <PeopleIcon sx={{ fontSize: 18, color: '#915F25' }} />
                      <Typography variant="body2" sx={{ fontFamily: 'Helvetica' }}>
                        Менеджер: {shop.manager?.full_name ?? '–––'}
                      </Typography>
                    </Box>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        ))}
      </Grid>
    </Box>
  );
};

export default ClientShops;
