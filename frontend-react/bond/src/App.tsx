import { useState } from 'react'
import './App.css'
import Counter from './components/Counter'
import UsersPage from './components/UsersPage'

function App() {
  return (
    <div>
      Hello!

      <Counter/>
      <UsersPage/>
    </div>
  )
}

export default App
