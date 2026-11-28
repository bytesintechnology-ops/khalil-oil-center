import { useLocation, useParams, Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { VehicleProfile as VehicleProfileType } from '../types'
import ComponentPicker from './ComponentPicker'

function Badge({ label, value }: { label: string; value: string | null | undefined }) {
  if (!value) return null
  return (
    <div className="flex flex-col gap-0.5">
      <span className="text-xs text-slate-500 uppercase tracking-wide">{label}</span>
      <span className="text-sm text-white font-medium">{value}</span>
    </div>
  )
}

const confidenceColors = {
  high: 'text-emerald-300 bg-emerald-500/15',
  medium: 'text-amber-300 bg-amber-500/15',
  low: 'text-red-300 bg-red-500/15',
}

export default function VehicleProfile() {
  const { configId } = useParams()
  const location = useLocation()
  const { t } = useTranslation()
  const profile: VehicleProfileType | undefined = location.state?.profile

  if (!profile || !configId) {
    return (
      <div className="text-center py-16 text-slate-400">
        <p>{t('noConfigFound')}</p>
        <Link to="/" className="mt-4 inline-block text-amber-400 hover:underline">{t('back')}</Link>
      </div>
    )
  }

  const isVinFallback = configId.startsWith('vin-')
  const { decoded, confidence, notes } = profile
  const confClass = confidenceColors[confidence] || confidenceColors.medium

  return (
    <div className="flex flex-col gap-6">
      <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
        <div className="flex items-start justify-between mb-4 flex-wrap gap-2">
          <div>
            <h2 className="text-lg font-semibold text-white">
              {[decoded.year, decoded.make, decoded.model].filter(Boolean).join(' ') || 'Unknown Vehicle'}
            </h2>
            <p className="text-slate-400 text-sm font-mono mt-0.5">{decoded.vin}</p>
          </div>
          <span className={`px-2.5 py-1 rounded text-xs font-medium ${confClass}`}>
            {t('confidence')}: {t(confidence)}
          </span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
          <Badge label={t('year')} value={decoded.year} />
          <Badge label={t('make')} value={decoded.make} />
          <Badge label={t('model')} value={decoded.model} />
          <Badge label={t('engine')} value={
            [decoded.engine_model, decoded.engine_displacement_l && `${decoded.engine_displacement_l}L`, decoded.engine_cylinders && `${decoded.engine_cylinders}cyl`]
              .filter(Boolean).join(' ') || null
          } />
          <Badge label={t('transmission')} value={decoded.transmission_style} />
          <Badge label={t('driveType')} value={decoded.drive_type} />
          <Badge label={t('bodyClass')} value={decoded.body_class} />
        </div>

        {notes.length > 0 && (
          <div className="mt-4 flex flex-col gap-1">
            {notes.map((note, i) => (
              <p key={i} className="text-xs text-amber-300 bg-amber-500/10 rounded px-3 py-1.5">{note}</p>
            ))}
          </div>
        )}
      </div>

      {!isVinFallback && <ComponentPicker configId={configId} components={profile.components} />}
    </div>
  )
}
