// frontend/src/pages/client/Help.jsx
import React from 'react';
import { Box, Typography, Accordion, AccordionSummary, AccordionDetails } from '@mui/material';
import ExpandMoreIcon from '@mui/icons-material/ExpandMore';

const faqs = [
  { question: 'Как оформить заказ?', answer: 'Выберите товары, добавьте их в корзину и оформите заказ на странице корзины.' },
  { question: 'Какие способы оплаты доступны?', answer: 'Вы можете оплатить картой онлайн, наличными или картой при получении.' },
  { question: 'Как изменить данные аккаунта?', answer: 'Перейдите на страницу "Профиль" и измените ваши данные.' },
  { question: 'Как связаться с поддержкой?', answer: 'Напишите нам на support@coffeechain.com или позвоните +7 (343) 311-24-80.' },
];

const Help = () => {
  return (
    <Box sx={{ maxWidth: 800, mx: 'auto', mt: 4, px: 2 }}>
      <Typography variant="h4" sx={{ mb: 4, fontFamily: 'Playfair Display' }}>
        Помощь
      </Typography>

      {faqs.map((faq, index) => (
        <Accordion key={index} sx={{ mb: 2 }}>
          <AccordionSummary expandIcon={<ExpandMoreIcon />}>
            <Typography sx={{ fontFamily: 'Helvetica', fontWeight: 600 }}>{faq.question}</Typography>
          </AccordionSummary>
          <AccordionDetails>
            <Typography sx={{ fontFamily: 'Helvetica', color: 'text.secondary' }}>{faq.answer}</Typography>
          </AccordionDetails>
        </Accordion>
      ))}
    </Box>
  );
};

export default Help;
