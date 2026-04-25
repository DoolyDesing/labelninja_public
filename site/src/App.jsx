import 'modern-normalize'
import './index.scss'

import { Route, BrowserRouter as Router, Routes } from 'react-router-dom'
import Editor from './pages/Editor/Editor'


function App() {
  return (
    <Router>
      <Routes>
        <Route path="/editor" element={<Editor />}></Route>
      </Routes>
    </Router>
  )
}

export default App