import { useEffect, useState } from 'react'
import api from './services/api'

function App() {
  const [message, setMessage] = useState('Carregando...')

  useEffect(() => {
    api.get('/api/')
      .then((response) => {
        setMessage(response.data.message)
      })
      .catch(() => {
        setMessage('Erro ao conectar com o backend')
      })
  }, [])

  return (
    <div className="min-h-screen bg-zinc-950 flex items-center justify-center text-white">

        <div className="bg-zinc-800 rounded-xl p-6">
          <p className="text-zinc-400 mb-2">
            Status da conexão:
          </p>

          <p className="text-green-400 text-2xl font-semibold">
            {message}
          </p>
        </div>

    </div>
  )
}

export default App