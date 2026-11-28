import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/Layout'
import VinSearch from './components/VinSearch'
import VehicleProfile from './components/VehicleProfile'
import ComponentPicker from './components/ComponentPicker'
import ProductList from './components/ProductList'
import AdminPanel from './components/AdminPanel'

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<VinSearch />} />
          <Route path="vehicle/:configId" element={<VehicleProfile />} />
          <Route path="vehicle/:configId/:component" element={<ProductList />} />
          <Route path="admin" element={<AdminPanel />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}
