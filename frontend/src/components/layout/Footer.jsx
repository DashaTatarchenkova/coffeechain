import React from 'react';
import {
  Box,
  Container,
  Grid,
  Typography,
  Link,
  IconButton,
  Divider,
  useTheme,
} from '@mui/material';
import {
  Facebook as FacebookIcon,
  Instagram as InstagramIcon,
  Twitter as TwitterIcon,
  Phone as PhoneIcon,
  Email as EmailIcon,
  LocationOn as LocationIcon,
  AccessTime as TimeIcon,
} from '@mui/icons-material';
import { Link as RouterLink } from 'react-router-dom';

const Footer = () => {
  const theme = useTheme();
  const currentYear = new Date().getFullYear();

  const footerLinks = [
    { title: 'О нас', links: ['Наша история', 'Наша команда', 'Вакансии', 'Партнеры'] },
    { title: 'Меню', links: ['Кофе', 'Чай', 'Десерты', 'Сезонные предложения'] },
    { title: 'Помощь', links: ['FAQ', 'Доставка', 'Оплата', 'Возврат'] },
    { title: 'Контакты', links: ['Кофейни', 'Сотрудничество', 'Реклама', 'Пресса'] },
  ];

  const socialLinks = [
    { icon: <FacebookIcon />, href: 'https://facebook.com', label: 'Facebook' },
    { icon: <InstagramIcon />, href: 'https://instagram.com', label: 'Instagram' },
    { icon: <TwitterIcon />, href: 'https://twitter.com', label: 'Twitter' },
  ];

  const contactInfo = [
    { icon: <PhoneIcon />, text: '+7 (343) 311-24-80' },
    { icon: <EmailIcon />, text: 'support@ural.com' },
    { icon: <LocationIcon />, text: 'Екатеринбург, ул. Малышева, 21' },
    { icon: <TimeIcon />, text: 'Ежедневно с 8:00 до 23:00' },
  ];

  return (
    <Box
      component="footer"
      sx={{
        backgroundColor: '#0F0F0F',
        color: '#F8F7F7',
        pt: 8,
        pb: 4,
        mt: 'auto',
      }}
    >
      <Container maxWidth="lg">
        <Grid container spacing={4}>
          {/* Логотип и описание */}
          <Grid item xs={12} md={4}>
            <Typography
              variant="h4"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                color: '#E29542',
                mb: 3,
              }}
            >
              Урал
            </Typography>
            
            <Typography
              sx={{
                mb: 3,
                lineHeight: 1.7,
                color: 'rgba(248, 247, 247, 0.8)',
                fontFamily: 'Helvetica',
              }}
            >
              Сеть кофеен премиального качества. Дайте нам свою заявку сегодня и получите качество и растущий шанс хорошей жизни.
            </Typography>
            
            {/* Социальные сети */}
            <Box sx={{ display: 'flex', gap: 2, mb: 3 }}>
              {socialLinks.map((social, index) => (
                <IconButton
                  key={index}
                  component="a"
                  href={social.href}
                  target="_blank"
                  rel="noopener noreferrer"
                  sx={{
                    color: '#F8F7F7',
                    backgroundColor: 'rgba(226, 149, 66, 0.1)',
                    '&:hover': {
                      backgroundColor: '#E29542',
                      transform: 'translateY(-2px)',
                    },
                    transition: 'all 0.3s ease',
                  }}
                >
                  {social.icon}
                </IconButton>
              ))}
            </Box>
          </Grid>

          {/* Быстрые ссылки */}
          <Grid item xs={12} md={4}>
            <Grid container spacing={3}>
              {footerLinks.map((column, index) => (
                <Grid item xs={6} key={index}>
                  <Typography
                    variant="h6"
                    sx={{
                      fontFamily: 'Playfair Display',
                      fontWeight: 700,
                      color: '#E29542',
                      mb: 2,
                      fontSize: '1.1rem',
                    }}
                  >
                    {column.title}
                  </Typography>
                  
                  <Box sx={{ display: 'flex', flexDirection: 'column', gap: 1 }}>
                    {column.links.map((link, linkIndex) => (
                      <Link
                        key={linkIndex}
                        href="#"
                        sx={{
                          color: 'rgba(248, 247, 247, 0.8)',
                          textDecoration: 'none',
                          fontFamily: 'Helvetica',
                          fontSize: '0.9rem',
                          '&:hover': {
                            color: '#E29542',
                            textDecoration: 'underline',
                          },
                        }}
                      >
                        {link}
                      </Link>
                    ))}
                  </Box>
                </Grid>
              ))}
            </Grid>
          </Grid>

          {/* Контактная информация */}
          <Grid item xs={12} md={4}>
            <Typography
              variant="h6"
              sx={{
                fontFamily: 'Playfair Display',
                fontWeight: 700,
                color: '#E29542',
                mb: 2,
              }}
            >
              Контакты
            </Typography>
            
            <Box sx={{ display: 'flex', flexDirection: 'column', gap: 2 }}>
              {contactInfo.map((info, index) => (
                <Box
                  key={index}
                  sx={{ display: 'flex', alignItems: 'center', gap: 2 }}
                >
                  <Box
                    sx={{
                      color: '#E29542',
                      display: 'flex',
                      alignItems: 'center',
                      justifyContent: 'center',
                      width: 32,
                    }}
                  >
                    {info.icon}
                  </Box>
                  <Typography
                    sx={{
                      color: 'rgba(248, 247, 247, 0.8)',
                      fontFamily: 'Helvetica',
                      fontSize: '0.9rem',
                    }}
                  >
                    {info.text}
                  </Typography>
                </Box>
              ))}
            </Box>
          </Grid>
        </Grid>

        <Divider sx={{ my: 4, borderColor: 'rgba(248, 247, 247, 0.1)' }} />

        {/* Нижняя часть */}
        <Grid container spacing={2} alignItems="center">
          <Grid item xs={12} md={6}>
            <Typography
              sx={{
                color: 'rgba(248, 247, 247, 0.6)',
                fontFamily: 'Helvetica',
                fontSize: '0.9rem',
              }}
            >
              © {currentYear} Урал. Все права защищены.
            </Typography>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <Box sx={{ display: 'flex', gap: 3, justifyContent: 'flex-end' }}>
              <Link
                component={RouterLink}
                to="/privacy"
                sx={{
                  color: 'rgba(248, 247, 247, 0.6)',
                  textDecoration: 'none',
                  fontFamily: 'Helvetica',
                  fontSize: '0.9rem',
                  '&:hover': {
                    color: '#E29542',
                    textDecoration: 'underline',
                  },
                }}
              >
                Политика конфиденциальности
              </Link>
              
              <Link
                component={RouterLink}
                to="/terms"
                sx={{
                  color: 'rgba(248, 247, 247, 0.6)',
                  textDecoration: 'none',
                  fontFamily: 'Helvetica',
                  fontSize: '0.9rem',
                  '&:hover': {
                    color: '#E29542',
                    textDecoration: 'underline',
                  },
                }}
              >
                Условия использования
              </Link>
              
              <Link
                component={RouterLink}
                to="/sitemap"
                sx={{
                  color: 'rgba(248, 247, 247, 0.6)',
                  textDecoration: 'none',
                  fontFamily: 'Helvetica',
                  fontSize: '0.9rem',
                  '&:hover': {
                    color: '#E29542',
                    textDecoration: 'underline',
                  },
                }}
              >
                Карта сайта
              </Link>
            </Box>
          </Grid>
        </Grid>
      </Container>
    </Box>
  );
};

export default Footer;
