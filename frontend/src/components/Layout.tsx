import { Outlet, Link } from 'react-router-dom'
import { useTranslation } from 'react-i18next'
import i18n from '../i18n'

export default function Layout() {
  const { t } = useTranslation()

  const toggleLang = () => {
    const next = i18n.language === 'en' ? 'ar' : 'en'
    i18n.changeLanguage(next)
    document.documentElement.lang = next
    document.documentElement.dir = next === 'ar' ? 'rtl' : 'ltr'
  }

  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <header className="border-b border-slate-800 bg-slate-950 sticky top-0 z-10">
        <div
          className="max-w-5xl mx-auto px-4 py-4 flex items-center justify-between"
          style={{
            background: 'radial-gradient(ellipse at 50% -20%, rgba(245,158,11,0.08) 0%, transparent 60%)',
          }}
        >
          <Link to="/" className="flex items-center gap-3">
            <span className="text-2xl text-amber-400 font-black tracking-tight">
              {t('app')}
            </span>
            <span className="text-slate-400 text-sm hidden sm:block">
              {t('subtitle')}
            </span>
          </Link>
          <div className="flex items-center gap-3">
            <Link
              to="/admin"
              className="text-slate-400 hover:text-white text-sm transition-colors"
            >
              {t('adminPanel')}
            </Link>
            <button
              onClick={toggleLang}
              className="px-3 py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-amber-400 text-sm font-medium transition-colors border border-slate-700"
            >
              {t('language')}
            </button>
          </div>
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-4 py-8">
        <Outlet />
      </main>
    </div>
  )
}
