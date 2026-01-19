import React, { useState } from 'react';
import {
  Box,
  Typography,
  Grid,
  Card,
  CardContent,
  CardMedia,
  Button,
  Chip,
  TextField,
  InputAdornment,
  Tabs,
  Tab,
  IconButton,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
} from '@mui/material';
import {
  Search as SearchIcon,
  Add as AddIcon,
  Delete as DeleteIcon,
  Edit as EditIcon,
  LocalCafe as CoffeeIcon,
  Cake as DessertIcon,
  LocalDrink as DrinkIcon,
  Restaurant as FoodIcon,
} from '@mui/icons-material';
import { motion } from 'framer-motion';
import { useApi } from '../../../api';

const AdminProducts = () => {
  const [tabValue, setTabValue] = useState(0);
  const [search, setSearch] = useState('');
  const [deleteItem, setDeleteItem] = useState(null);

  const { data, loading, err } = useApi('recipes/recipes/');
  const menuItems = data?.results ?? [];

  const categories = [
    { label: 'Все', value: 'all' },
    { label: 'Кофе', value: 'coffee', icon: <CoffeeIcon /> },
    { label: 'Чай', value: 'tea', icon: <DrinkIcon /> },
    { label: 'Десерты', value: 'desserts', icon: <DessertIcon /> },
    { label: 'Выпечка', value: 'pastries', icon: <FoodIcon /> },
  ];

  const filteredItems = menuItems.filter(item => {
    const matchesSearch =
      item.recipe_name.toLowerCase().includes(search.toLowerCase()) ||
      item.description.toLowerCase().includes(search.toLowerCase());

    const matchesCategory =
      tabValue === 0 || item.category === categories[tabValue].value;

    return matchesSearch && matchesCategory;
  });

  const handleDelete = () => {
    console.log('DELETE:', deleteItem.id);
    setDeleteItem(null);
  };

  if (loading) {
    return <Typography>Загрузка товаров...</Typography>;
  }

  if (err) {
    return <Typography color="error">Ошибка загрузки товаров</Typography>;
  }

  return (
    <Box>
      {/* Заголовок + кнопка */}
      <Box
        sx={{
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          mb: 4,
        }}
      >
        <Typography
          variant="h4"
          sx={{ fontFamily: 'Playfair Display', color: '#0F0F0F' }}
        >
          Управление товарами
        </Typography>

        <Button
          startIcon={<AddIcon />}
          href='http://localhost:8000/admin/recipes/recipe/add/'
          sx={{
            backgroundColor: 'rgba(226,149,66,0.1)',
            color: '#E29542',
            '&:hover': { backgroundColor: 'rgba(226,149,66,0.2)' },
          }}
        >
          Добавить товар
        </Button>
      </Box>

      {/* Поиск */}
      <TextField
        placeholder="Поиск по меню..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        size="small"
        sx={{ width: 300, mb: 4 }}
        InputProps={{
          startAdornment: (
            <InputAdornment position="start">
              <SearchIcon sx={{ color: '#915F25' }} />
            </InputAdornment>
          ),
        }}
      />

      {/* Категории */}
      <Card sx={{ mb: 4, borderRadius: 3 }}>
        <Tabs
          value={tabValue}
          onChange={(e, val) => setTabValue(val)}
          variant="scrollable"
        >
          {categories.map(cat => (
            <Tab
              key={cat.value}
              label={cat.label}
              icon={cat.icon}
              iconPosition="start"
              sx={{ fontFamily: 'Helvetica' }}
            />
          ))}
        </Tabs>
      </Card>

      {/* Сетка товаров */}
      <Grid container spacing={3} alignItems="stretch">
        {filteredItems.map((item, index) => (
          <Grid item xs={12} sm={6} md={4} lg={3} key={item.id}>
            <motion.div
              initial={{ opacity: 0, y: 20, height: '100%' }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.3, delay: index * 0.05 }}
              whileHover={{ y: -5 }}
              style={{ height: '100%' }}
            >
              <Card
                sx={{
                  borderRadius: 3,
                  boxShadow: '0 8px 32px rgba(0,0,0,0.08)',
                  border: '1px solid rgba(145,95,37,0.1)',
                  height: '100%',
                  display: 'flex',
                  flexDirection: 'column',
                }}
              >
                {/* Картинка */}
                <Box sx={{ position: 'relative' }}>
                  <CardMedia
                    component="img"
                    height="160"
                    image={item.image}
                    alt={item.recipe_name}
                    sx={{ objectFit: 'cover' }}
                  />

                  <IconButton
                    onClick={() => setDeleteItem(item)}
                    sx={{
                      position: 'absolute',
                      top: 10,
                      right: 10,
                      backgroundColor: 'rgba(255,255,255,0.9)',
                      '&:hover': { backgroundColor: 'white' },
                    }}
                  >
                    <DeleteIcon sx={{ color: '#f44336' }} />
                  </IconButton>
                </Box>

                {/* Контент  */}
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

                  <Box sx={{ minHeight: 32, mb: 2 }}>
                    {item.volume && (
                      <Chip
                        label={item.volume}
                        size="small"
                        sx={{
                          backgroundColor: 'rgba(145,95,37,0.1)',
                          color: '#915F25',
                          fontFamily: 'Helvetica',
                        }}
                      />
                    )}
                  </Box>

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
                      {item.price} ₽
                    </Typography>

                    <IconButton
                      sx={{
                        border: '1px solid #915F25',
                        color: '#915F25',
                        '&:hover': {
                          backgroundColor: 'rgba(145,95,37,0.1)',
                        },
                      }}
                    >
                      <EditIcon />
                    </IconButton>
                  </Box>
                </CardContent>
              </Card>
            </motion.div>
          </Grid>
        ))}
      </Grid>

      {/* Диалог удаления */}
      <Dialog open={!!deleteItem} onClose={() => setDeleteItem(null)}>
        <DialogTitle>Удалить товар?</DialogTitle>
        <DialogContent>
          Вы уверены, что хотите удалить{' '}
          <strong>{deleteItem?.recipe_name}</strong>?
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setDeleteItem(null)}>Отмена</Button>
          <Button color="error" variant="contained" onClick={handleDelete}>
            Удалить
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default AdminProducts;
