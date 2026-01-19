import React, { createContext, useContext, useState } from 'react';

const CartContext = createContext({});

export const useCart = () => useContext(CartContext);

export const CartProvider = ({ children }) => {
  const [cartItems, setCartItems] = useState([]);
  const [paymentMethod, setPaymentMethod] = useState('card');

  const addItem = (item) => {
    setCartItems(prev => {
      const exists = prev.find(ci => ci.id === item.id);
      if (exists) {
        return prev.map(ci => ci.id === item.id ? { ...ci, quantity: ci.quantity + 1 } : ci);
      } else {
        return [...prev, { ...item, quantity: 1 }];
      }
    });
  };

  const removeItem = (id) => {
    setCartItems(prev =>
      prev
        .map(ci => ci.id === id ? { ...ci, quantity: ci.quantity - 1 } : ci)
        .filter(ci => ci.quantity > 0)
    );
  };

  const handleRemoveItem = (id) => {
    setCartItems(prev => prev.filter(item => item.id !== id));
  };

  const getItemCount = (id) => {
    const item = cartItems.find(ci => ci.id === id);
    return item ? item.quantity : 0;
  };

  const totalCount = cartItems.reduce((sum, item) => sum + item.quantity, 0); 

  const value = {
    cartItems, addItem, removeItem, 
    handleRemoveItem, getItemCount, totalCount, 
    paymentMethod, setPaymentMethod
  }

  return (
    <CartContext.Provider value={value}>
      {children}
    </CartContext.Provider>
  );
};
