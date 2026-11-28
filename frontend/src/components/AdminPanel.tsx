import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { login } from '../api'
import axios from 'axios'

export default function AdminPanel() {
  const { t } = useTranslation()
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [token, setToken] = useState<string | null>(null)
  const [loginError, setLoginError] = useState<string | null>(null)
  const [entity, setEntity] = useState('lubricant_requirements')
  const [entityId, setEntityId] = useState('')
  const [fieldsJson, setFieldsJson] = useState('{\n  "verified": true\n}')
  const [result, setResult] = useState<string | null>(null)
  const [correctionError, setCorrectionError] = useState<string | null>(null)

  const handleLogin = async () => {
    setLoginError(null)
    try {
      const t = await login(email, password)
      setToken(t)
    } catch {
      setLoginError('Invalid credentials.')
    }
  }

  const handleCorrection = async () => {
    if (!token) return
    setCorrectionError(null)
    setResult(null)
    try {
      let fields: Record<string, unknown>
      try {
        fields = JSON.parse(fieldsJson)
      } catch {
        setCorrectionError('Invalid JSON in fields.')
        return
      }
      const response = await axios.post(
        '/api/admin/corrections',
        { entity, entity_id: entityId, fields },
        { headers: { Authorization: `Bearer ${token}` } }
      )
      setResult(JSON.stringify(response.data, null, 2))
    } catch (err: unknown) {
      const msg = (err as { response?: { data?: { detail?: string } } })?.response?.data?.detail
      setCorrectionError(msg || 'Error applying correction.')
    }
  }

  if (!token) {
    return (
      <div className="max-w-md mx-auto mt-8">
        <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
          <h2 className="text-lg font-semibold text-white mb-4">{t('adminPanel')}</h2>
          <p className="text-slate-400 text-sm mb-4">{t('loginRequired')}</p>
          <div className="flex flex-col gap-3">
            <input
              type="email"
              placeholder={t('email')}
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              className="bg-slate-800 border border-slate-700 rounded px-3 py-2 text-white text-sm focus:outline-none focus:border-amber-500"
            />
            <input
              type="password"
              placeholder={t('password')}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              onKeyDown={(e) => e.key === 'Enter' && handleLogin()}
              className="bg-slate-800 border border-slate-700 rounded px-3 py-2 text-white text-sm focus:outline-none focus:border-amber-500"
            />
            {loginError && (
              <p className="text-red-400 text-sm">{loginError}</p>
            )}
            <button
              onClick={handleLogin}
              className="px-4 py-2 rounded bg-amber-500 hover:bg-amber-400 text-slate-950 font-semibold text-sm transition-colors"
            >
              {t('login')}
            </button>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="max-w-2xl mx-auto mt-8">
      <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-lg font-semibold text-white">{t('adminPanel')}</h2>
          <button
            onClick={() => setToken(null)}
            className="text-slate-400 hover:text-white text-sm transition-colors"
          >
            {t('logout')}
          </button>
        </div>

        <div className="flex flex-col gap-4">
          <div>
            <label className="text-slate-400 text-xs uppercase mb-1 block">Entity</label>
            <select
              value={entity}
              onChange={(e) => setEntity(e.target.value)}
              className="bg-slate-800 border border-slate-700 rounded px-3 py-2 text-white text-sm w-full focus:outline-none focus:border-amber-500"
            >
              <option value="lubricant_requirements">lubricant_requirements</option>
            </select>
          </div>
          <div>
            <label className="text-slate-400 text-xs uppercase mb-1 block">Entity ID (UUID)</label>
            <input
              value={entityId}
              onChange={(e) => setEntityId(e.target.value)}
              placeholder="xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
              className="bg-slate-800 border border-slate-700 rounded px-3 py-2 text-white text-sm w-full font-mono focus:outline-none focus:border-amber-500"
            />
          </div>
          <div>
            <label className="text-slate-400 text-xs uppercase mb-1 block">Fields (JSON)</label>
            <textarea
              value={fieldsJson}
              onChange={(e) => setFieldsJson(e.target.value)}
              rows={5}
              className="bg-slate-800 border border-slate-700 rounded px-3 py-2 text-white text-sm w-full font-mono focus:outline-none focus:border-amber-500"
            />
          </div>

          {correctionError && (
            <div className="p-3 rounded bg-red-500/10 border border-red-500/30 text-red-300 text-sm">
              {correctionError}
            </div>
          )}
          {result && (
            <div className="p-3 rounded bg-emerald-500/10 border border-emerald-500/30 text-emerald-300 text-sm font-mono whitespace-pre">
              {result}
            </div>
          )}

          <button
            onClick={handleCorrection}
            disabled={!entityId}
            className="px-4 py-2 rounded bg-amber-500 hover:bg-amber-400 disabled:opacity-40 text-slate-950 font-semibold text-sm transition-colors"
          >
            Apply Correction
          </button>
        </div>
      </div>
    </div>
  )
}
