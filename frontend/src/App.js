import logo from './logo.svg';
import './App.css';
import React, { useEffect, useState } from 'react';
import { getProductos } from './api/api';
function App() {
  const [productos, setProductos] = useState([]);
  
  useEffect(() => {
    const fetchProductos = async () => {
      const data = await getProductos();
      setProductos(data);
      console.log(data);
    };
    fetchProductos();
  }, []);

  return (
    <div className="App">

     
    </div>
  );
}

export default App;
