import { useTranslation } from 'react-i18next'
import { Requirement } from '../types'

interface Props {
  requirement: Requirement
  warning?: string | null
}

function SpecBadge({ label, value }: { label: string; value: string | null | undefined }) {
  if (!value) return null
  return (
    <span className="inline-flex items-center gap-1 px-2 py-1 rounded bg-blue-500/20 text-blue-300 text-xs font-mono border border-blue-500/20">
      <span className="text-blue-400 font-semibold">{label}</span>
      <span>{value}</span>
    </span>
  )
}

export default function RequirementCard({ requirement, warning }: Props) {
  const { t } = useTranslation()

  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-6 mb-6">
      {!requirement.verified && (
        <div className="mb-4 p-3 rounded bg-amber-500/10 border border-amber-500/30 text-amber-300 text-sm">
          ⚠️ {t('pendingVerification')}
        </div>
      )}
      {warning && (
        <div className="mb-4 p-3 rounded bg-amber-500/10 border border-amber-500/30 text-amber-300 text-sm">
          ⚠️ {warning}
        </div>
      )}

      <div className="flex items-baseline gap-3 mb-4">
        <span className="text-4xl font-black text-amber-400">
          {requirement.viscosity || t('notAvailable')}
        </span>
        {requirement.oem_approval && (
          <span className="px-2.5 py-1 rounded bg-emerald-500/15 text-emerald-300 text-xs font-semibold border border-emerald-500/20">
            {requirement.oem_approval}
          </span>
        )}
      </div>

      <div className="flex flex-wrap gap-2 mb-4">
        <SpecBadge label={t('apiSpec')} value={requirement.api_spec} />
        <SpecBadge label={t('aceaSpec')} value={requirement.acea_spec} />
        <SpecBadge label={t('ilsacSpec')} value={requirement.ilsac_spec} />
        <SpecBadge label={t('jasoSpec')} value={requirement.jaso_spec} />
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-3 gap-4 text-sm">
        {requirement.capacity_with_filter_l != null && (
          <div>
            <span className="text-slate-500 text-xs uppercase">{t('withFilter')}</span>
            <p className="text-white font-medium">{requirement.capacity_with_filter_l} {t('liters')}</p>
          </div>
        )}
        {requirement.capacity_without_filter_l != null && (
          <div>
            <span className="text-slate-500 text-xs uppercase">{t('withoutFilter')}</span>
            <p className="text-white font-medium">{requirement.capacity_without_filter_l} {t('liters')}</p>
          </div>
        )}
        {requirement.service_interval_km != null && (
          <div>
            <span className="text-slate-500 text-xs uppercase">{t('serviceInterval')}</span>
            <p className="text-white font-medium">{requirement.service_interval_km.toLocaleString()} {t('km')}</p>
          </div>
        )}
      </div>

      {requirement.notes && (
        <p className="mt-4 text-slate-400 text-sm">{requirement.notes}</p>
      )}
    </div>
  )
}
