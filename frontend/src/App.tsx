import { Routes, Route } from 'react-router'
import Home from '@/pages/Home'
import About from '@/pages/About'
import UploadMatch from '@/pages/UploadMatch'
import Header from '@/components/Header/Header'

function App() {
  return (
    <>
      <Header />
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/upload" element={<UploadMatch />} />
          <Route path="/about" element={<About />} />
        </Routes>
      </main>
    </>
  )
}

export default App
