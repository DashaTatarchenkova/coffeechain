import React, { createContext, useContext, useState } from 'react';
import { useApi } from '../api';

const ShopsContext = createContext(null);

export const useShop = () => useContext(ShopsContext);

export const ShopProvider = ({ children }) => {
    const [pickedShopId, setPickedShopId] = useState('summary');
    const { data: pickedShop } = useApi(
      pickedShopId && pickedShopId !== 'summary' 
        ? `coffeeshops/shops/${pickedShopId}` 
        : null
    );
  
    const { data: shopStats } = useApi(
        pickedShopId === 'summary'
          ? `coffeeshops/shops/summary`
          : pickedShopId
            ? `coffeeshops/shops/${pickedShopId}/stats`
            : null
    );
  
    const handleSetShop = (shopId) => {
      setPickedShopId(shopId);
    };
  
    return (
      <ShopsContext.Provider value={{ pickedShopId, handleSetShop, pickedShop, shopStats }}>
        {children}
      </ShopsContext.Provider>
    );
  };
