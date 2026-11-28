import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { decodeVin } from '../api'
import { VehicleProfile } from '../types'

const HISTORY_KEY = 'vin_history'

function getHistory(): string[] {
  try {
    return JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]')
  } catch {
    return []
  }
}

function addHistory(vin: string) {
  const h = getHistory().filter((v) => v !== vin).slice(0, 9)
  localStorage.setItem(HISTORY_KEY, JSON.stringify([vin, ...h]))
}

export default function VinSearch() {
  const { t } = useTranslation()
  const navigate = useNavigate()
  const [vin, setVin] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [profile, setProfile] = useState<VehicleProfile | null>(null)
  const history = getHistory()

  const handleSearch = async (inputVin?: string) => {
    const v = (inputVin ?? vin).trim().toUpperCase()
    if (!v) return
    setError(null)
    setLoading(true)
    setProfile(null)
    try {
      const result = await decodeVin(v)
      addHistory(v)
      setProfile(result)
      const hasVehicleData = result.decoded.make || result.decoded.model || result.decoded.year
      if (hasVehicleData) {
        const routeId = result.configuration_id ?? `vin-${v}`
        navigate(`/vehicle/${routeId}`, { state: { profile: result } })
      } else {
        setError(t('noConfigFound'))
      }
    } catch (err: unknown) {
      const msg = (err as { response?: { data?: { detail?: string } } })?.response?.data?.detail
      setError(msg || 'An error occurred while decoding the VIN.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="flex flex-col items-center gap-8 mt-4">
      <div className="w-full max-w-2xl">
        <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
          <h1 className="text-xl font-semibold text-white mb-4">{t('subtitle')}</h1>
          <div className="flex gap-2">
            <input
              type="text"
              value={vin}
              onChange={(e) => setVin(e.target.value.toUpperCase())}
              onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
              placeholder={t('vinPlaceholder')}
              maxLength={17}
              className="flex-1 bg-slate-800 border border-slate-700 rounded-lg px-4 py-3 text-white placeholder-slate-500 font-mono text-sm focus:outline-none focus:border-amber-500 tracking-widest uppercase"
              disabled={loading}
            />
            <button
              onClick={() => handleSearch()}
              disabled={loading || vin.length !== 17}
              className="px-6 py-3 rounded-lg bg-amber-500 hover:bg-amber-400 disabled:opacity-40 disabled:cursor-not-allowed text-slate-950 font-semibold transition-colors"
            >
              {loading ? t('decoding') : t('search')}
            </button>
          </div>
          {error && (
            <div className="mt-3 p-3 rounded bg-red-500/10 border border-red-500/30 text-red-300 text-sm">
              {error}
            </div>
          )}
        </div>
      </div>

      {history.length > 0 && (
        <div className="w-full max-w-2xl">
          <h2 className="text-slate-400 text-sm font-medium mb-2">{t('recentSearches')}</h2>
          <div className="flex flex-wrap gap-2">
            {history.map((v) => (
              <button
                key={v}
                onClick={() => { setVin(v); handleSearch(v) }}
                className="font-mono text-xs px-3 py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 border border-slate-700 transition-colors"
              >
                {v}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}
