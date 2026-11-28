import { useNavigate } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { Component } from '../types'

const COMPONENT_ICONS: Record<string, string> = {
  ENGINE_OIL: '🛢',
  ATF: '⚙️',
  CVT: '⚙️',
  MTF: '⚙️',
  DCT: '⚙️',
  DIFFERENTIAL: '🔧',
  TRANSFER_CASE: '🔧',
  COOLANT: '🌡️',
  BRAKE_FLUID: '🛑',
  POWER_STEERING: '🚗',
}

const COMPONENT_LABEL_KEYS: Record<string, string> = {
  ENGINE_OIL: 'engineOil',
  ATF: 'atf',
  CVT: 'cvtFluid',
  MTF: 'mtf',
  DCT: 'dctFluid',
  DIFFERENTIAL: 'differentialOil',
  TRANSFER_CASE: 'transferCase',
  COOLANT: 'coolant',
  BRAKE_FLUID: 'brakeFluid',
  POWER_STEERING: 'powerSteering',
}

interface Props {
  configId: string
  components: Component[]
}

export default function ComponentPicker({ configId, components }: Props) {
  const navigate = useNavigate()
  const { t, i18n } = useTranslation()

  if (components.length === 0) {
    return (
      <div className="text-center py-8 text-slate-400">
        {t('noProductsFound')}
      </div>
    )
  }

  return (
    <div>
      <h3 className="text-base font-semibold text-white mb-3">{t('selectComponent')}</h3>
      <div className="grid grid-cols-2 sm:grid-cols-3 gap-3">
        {components.map((comp) => {
          const icon = COMPONENT_ICONS[comp.code] || '🔧'
          const labelKey = COMPONENT_LABEL_KEYS[comp.code]
          const label = labelKey ? t(labelKey) : (i18n.language === 'ar' ? comp.name_ar : comp.name_en)

          return (
            <button
              key={comp.id}
              onClick={() => navigate(`/vehicle/${configId}/${comp.code}`)}
              className="bg-slate-900/60 border border-slate-800 hover:border-amber-500/50 rounded-xl p-4 text-left flex items-center gap-3 transition-all group"
            >
              <span className="text-2xl">{icon}</span>
              <span className="text-sm font-medium text-white group-hover:text-amber-300 transition-colors">
                {label}
              </span>
            </button>
          )
        })}
      </div>
    </div>
  )
}
