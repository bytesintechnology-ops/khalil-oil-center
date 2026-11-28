import { useEffect, useState } from 'react'
import { useParams, Link, useLocation } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import { getRecommendations } from '../api'
import { RecommendationResponse, Product } from '../types'
import RequirementCard from './RequirementCard'

function StatusPill({ status }: { status: Product['status'] }) {
  const { t } = useTranslation()
  if (status === 'OFFICIALLY_APPROVED') {
    return (
      <span className="px-2.5 py-1 rounded-full bg-emerald-500/15 text-emerald-300 text-xs font-semibold border border-emerald-500/20">
        ✓ {t('officiallyApproved')}
      </span>
    )
  }
  return (
    <span className="px-2.5 py-1 rounded-full bg-blue-500/20 text-blue-300 text-xs font-semibold border border-blue-500/20">
      {t('specificationMatch')}
    </span>
  )
}

function SpecTag({ value }: { value: string | null | undefined }) {
  if (!value) return null
  return (
    <span className="px-2 py-0.5 rounded bg-slate-800 text-slate-300 text-xs font-mono border border-slate-700">
      {value}
    </span>
  )
}

function ProductCard({ product }: { product: Product }) {
  const { t } = useTranslation()
  return (
    <div className="bg-slate-900/60 border border-slate-800 rounded-xl p-5">
      <div className="flex items-start justify-between gap-2 mb-2">
        <div>
          <span className="text-xs text-amber-400 font-semibold uppercase tracking-wider">
            {product.brand_name}
          </span>
          <h3 className="text-white font-bold text-base mt-0.5">{product.name}</h3>
        </div>
        <StatusPill status={product.status} />
      </div>

      <div className="flex flex-wrap gap-1.5 mb-3">
        {product.viscosity && <SpecTag value={product.viscosity} />}
        {product.api_spec && <SpecTag value={`API ${product.api_spec}`} />}
        {product.acea_spec && <SpecTag value={`ACEA ${product.acea_spec}`} />}
        {product.ilsac_spec && <SpecTag value={`ILSAC ${product.ilsac_spec}`} />}
        {product.jaso_spec && <SpecTag value={`JASO ${product.jaso_spec}`} />}
      </div>

      {product.reasons.length > 0 && (
        <div className="mb-3">
          <p className="text-slate-500 text-xs uppercase tracking-wide mb-1.5">{t('reasons')}</p>
          <ul className="flex flex-col gap-1">
            {product.reasons.map((reason, i) => (
              <li key={i} className="flex items-start gap-2 text-sm text-slate-300">
                <span className="text-emerald-400 mt-0.5">✓</span>
                <span>{reason}</span>
              </li>
            ))}
          </ul>
        </div>
      )}

      {product.tds_url && (
        <a
          href={product.tds_url}
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-1 text-xs text-amber-400 hover:text-amber-300 transition-colors"
        >
          ↗ {t('tdsLink')}
        </a>
      )}
    </div>
  )
}

export default function ProductList() {
  const { configId, component } = useParams<{ configId: string; component: string }>()
  const { t, i18n } = useTranslation()
  const [data, setData] = useState<RecommendationResponse | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    if (!configId || !component) return
    setLoading(true)
    setError(null)
    getRecommendations(configId, component)
      .then(setData)
      .catch((err) => {
        const msg = err?.response?.data?.detail || 'Failed to load recommendations.'
        setError(msg)
      })
      .finally(() => setLoading(false))
  }, [configId, component])

  const componentLabel = component ? component.replace(/_/g, ' ') : ''

  return (
    <div>
      <div className="flex items-center gap-3 mb-6">
        <Link
          to={`/vehicle/${configId}`}
          className="text-slate-400 hover:text-white transition-colors text-sm"
        >
          ← {t('back')}
        </Link>
        <span className="text-slate-600">/</span>
        <span className="text-white font-medium">{componentLabel}</span>
      </div>

      {loading && (
        <div className="text-slate-400 text-center py-16">{t('decoding')}</div>
      )}

      {error && (
        <div className="p-4 rounded bg-red-500/10 border border-red-500/30 text-red-300">{error}</div>
      )}

      {data && !loading && (
        <>
          {data.requirement && (
            <RequirementCard requirement={data.requirement} warning={data.warning} />
          )}
          {!data.requirement && data.warning && (
            <div className="p-4 rounded bg-amber-500/10 border border-amber-500/30 text-amber-300 mb-6">
              {data.warning}
            </div>
          )}

          {data.products.length === 0 && !data.warning && (
            <div className="text-slate-400 text-center py-8">{t('noProductsFound')}</div>
          )}

          {data.products.length > 0 && (
            <div className="flex flex-col gap-4">
              {data.products.map((product) => (
                <ProductCard key={product.id} product={product} />
              ))}
            </div>
          )}
        </>
      )}
    </div>
  )
}
