import React from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardMedia,
  Button,
  Chip,
  IconButton,
} from '@mui/material';
import {
  Add as AddIcon,
  Remove as RemoveIcon,
  Favorite as FavoriteIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';

import { useFavorites } from '../../../context/FavoritesContext';
import { useCart } from '../../../context/CartContext';

const ClientFavorites = () => {
  const { favorites, toggleFavorite, isFavorite } = useFavorites();
  const { addItem, removeItem, getItemCount } = useCart();

  if (favorites.length === 0) {
    return (
      <Typography sx={{ fontFamily: 'Helvetica' }}>
        Вы ещё ничего не добавили в избранное 🤍
      </Typography>
    );
  }

  return (
    <Box>
      <Typography
        variant="h4"
        sx={{ fontFamily: 'Playfair Display', mb: 4 }}
      >
        Избранное
      </Typography>

      <Grid container spacing={3} alignItems="stretch">
        {favorites.map((item, index) => {
          const cartCount = getItemCount(item.id);
          const favorite = isFavorite(item.id);

          return (
            <Grid item xs={12} sm={6} md={4} lg={3} key={item.id}>
              <motion.div
                initial={{ opacity: 0, y: 20, height: '100%' }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.3, delay: index * 0.05 }}
                whileHover={{ y: -5 }}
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
                  <Box sx={{ position: 'relative' }}>
                    <CardMedia
                      component="img"
                      height="160"
                      image={item.image}
                      alt={item.recipe_name}
                      sx={{ objectFit: 'cover' }}
                    />

                    <IconButton
                      onClick={() => toggleFavorite(item)}
                      sx={{
                        position: 'absolute',
                        top: 10,
                        left: 10,
                        backgroundColor: 'rgba(255,255,255,0.9)',
                        '&:hover': { backgroundColor: 'white' },
                      }}
                    >
                      {favorite && (
                        <FavoriteIcon sx={{ color: '#f44336' }} />
                      )}
                    </IconButton>
                  </Box>

                  <CardContent
                    sx={{
                      flexGrow: 1,
                      display: 'flex',
                      flexDirection: 'column',
                      justifyContent: 'flex-end',
                    }}
                  >
                    <Typography
                      variant="h6"
                      sx={{
                        fontFamily: 'Playfair Display',
                        fontWeight: 700,
                        mb: 1,
                        minHeight: 48,
                      }}
                    >
                      {item.recipe_name}
                    </Typography>

                    <Typography
                      sx={{
                        fontFamily: 'Helvetica',
                        color: 'text.secondary',
                        fontSize: '0.9rem',
                        mb: 2,
                        minHeight: 56,
                      }}
                    >
                      {item.description}
                    </Typography>

                    {item.volume && (
                      <Chip
                        label={item.volume}
                        size="small"
                        sx={{
                          backgroundColor: 'rgba(145,95,37,0.1)',
                          color: '#915F25',
                          fontFamily: 'Helvetica',
                          mb: 2,
                        }}
                      />
                    )}

                    <Box
                      sx={{
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'center',
                      }}
                    >
                      <Typography
                        sx={{
                          fontFamily: 'Playfair Display',
                          fontWeight: 700,
                          color: '#E29542',
                          fontSize: '1.2rem',
                        }}
                      >
                        {item.price.toLocaleString('ru-RU')} ₽
                      </Typography>

                      {cartCount > 0 ? (
                        <Box
                          sx={{
                            display: 'flex',
                            alignItems: 'center',
                            gap: 1,
                          }}
                        >
                          <IconButton
                            size="small"
                            onClick={() => removeItem(item.id)}
                            sx={{
                              border: '1px solid #915F25',
                              color: '#915F25',
                            }}
                          >
                            <RemoveIcon fontSize="small" />
                          </IconButton>

                          <Typography
                            sx={{
                              fontFamily: 'Helvetica',
                              fontWeight: 600,
                              minWidth: 30,
                              textAlign: 'center',
                            }}
                          >
                            {cartCount}
                          </Typography>

                          <IconButton
                            size="small"
                            onClick={() => addItem(item)}
                            sx={{
                              border: '1px solid #915F25',
                              color: '#915F25',
                            }}
                          >
                            <AddIcon fontSize="small" />
                          </IconButton>
                        </Box>
                      ) : (
                        <Button
                          size="small"
                          startIcon={<AddIcon />}
                          onClick={() => addItem(item)}
                          sx={{
                            backgroundColor: 'rgba(226,149,66,0.1)',
                            color: '#E29542',
                          }}
                        >
                          В корзину
                        </Button>
                      )}
                    </Box>
                  </CardContent>
                </Card>
              </motion.div>
            </Grid>
          );
        })}
      </Grid>
    </Box>
  );
};

export default ClientFavorites;
