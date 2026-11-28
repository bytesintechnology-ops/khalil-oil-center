-- KHALIL OIL CENTER — Seed Data
-- Run after bootstrap.py creates tables.
-- Uses gen_random_uuid() (PostgreSQL 13+).

BEGIN;

-- ─── DATA SOURCES ───────────────────────────────────────────────────────────
INSERT INTO data_sources (id, name, url, license, last_checked_at) VALUES
  ('00000000-0000-0000-0000-000000000001', 'Toyota Owner Manual / Kroon-Oil',
   'https://www.kroon-oil.com/en/application-advice/car/', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000002', 'Honda Owner Manual / Kroon-Oil',
   'https://www.kroon-oil.com/en/application-advice/car/', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000003', 'Hyundai Owner Manual',
   'https://www.hyundai.com', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000004', 'Kia Owner Manual',
   'https://www.kia.com', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000005', 'Mercedes-Benz Owner Manual',
   'https://www.mercedes-benz.com', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000006', 'BMW Owner Manual',
   'https://www.bmw.com', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000007', 'Volkswagen Owner Manual',
   'https://www.vw.com', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000008', 'Nissan Owner Manual',
   'https://www.nissan-global.com', 'Public', NOW()),
  ('00000000-0000-0000-0000-000000000009', 'Lubricant Brand TDS',
   'https://www.mobil.com', 'Public', NOW())
ON CONFLICT DO NOTHING;

-- ─── MANUFACTURERS ──────────────────────────────────────────────────────────
INSERT INTO manufacturers (id, name, country) VALUES
  ('10000000-0000-0000-0000-000000000001', 'Toyota',         'Japan'),
  ('10000000-0000-0000-0000-000000000002', 'Honda',          'Japan'),
  ('10000000-0000-0000-0000-000000000003', 'Hyundai',        'South Korea'),
  ('10000000-0000-0000-0000-000000000004', 'Kia',            'South Korea'),
  ('10000000-0000-0000-0000-000000000005', 'Mercedes-Benz',  'Germany'),
  ('10000000-0000-0000-0000-000000000006', 'BMW',            'Germany'),
  ('10000000-0000-0000-0000-000000000007', 'Volkswagen',     'Germany'),
  ('10000000-0000-0000-0000-000000000008', 'Nissan',         'Japan')
ON CONFLICT (name) DO NOTHING;

-- ─── VEHICLE MODELS ─────────────────────────────────────────────────────────
INSERT INTO vehicle_models (id, manufacturer_id, name) VALUES
  ('20000000-0000-0000-0000-000000000001', '10000000-0000-0000-0000-000000000001', 'Corolla'),
  ('20000000-0000-0000-0000-000000000002', '10000000-0000-0000-0000-000000000002', 'Civic'),
  ('20000000-0000-0000-0000-000000000003', '10000000-0000-0000-0000-000000000003', 'Elantra'),
  ('20000000-0000-0000-0000-000000000004', '10000000-0000-0000-0000-000000000004', 'Cerato'),
  ('20000000-0000-0000-0000-000000000005', '10000000-0000-0000-0000-000000000005', 'C-Class'),
  ('20000000-0000-0000-0000-000000000006', '10000000-0000-0000-0000-000000000006', '3 Series'),
  ('20000000-0000-0000-0000-000000000007', '10000000-0000-0000-0000-000000000007', 'Golf'),
  ('20000000-0000-0000-0000-000000000008', '10000000-0000-0000-0000-000000000008', 'Sunny')
ON CONFLICT DO NOTHING;

-- ─── VEHICLE GENERATIONS ────────────────────────────────────────────────────
INSERT INTO vehicle_generations (id, model_id, name, year_start, year_end, chassis_code) VALUES
  ('30000000-0000-0000-0000-000000000001', '20000000-0000-0000-0000-000000000001', 'E210',  2019, NULL,  'E210'),
  ('30000000-0000-0000-0000-000000000002', '20000000-0000-0000-0000-000000000002', 'FC/FK', 2016, 2021, 'FC/FK'),
  ('30000000-0000-0000-0000-000000000003', '20000000-0000-0000-0000-000000000003', 'MD',    2011, 2016, 'MD'),
  ('30000000-0000-0000-0000-000000000004', '20000000-0000-0000-0000-000000000004', 'YD',    2013, 2016, 'YD'),
  ('30000000-0000-0000-0000-000000000005', '20000000-0000-0000-0000-000000000005', 'W205',  2014, 2021, 'W205'),
  ('30000000-0000-0000-0000-000000000006', '20000000-0000-0000-0000-000000000006', 'G20',   2019, NULL,  'G20'),
  ('30000000-0000-0000-0000-000000000007', '20000000-0000-0000-0000-000000000007', 'Mk7',   2013, 2020, 'Mk7'),
  ('30000000-0000-0000-0000-000000000008', '20000000-0000-0000-0000-000000000008', 'N17',   2012, 2020, 'N17')
ON CONFLICT DO NOTHING;

-- ─── ENGINES ────────────────────────────────────────────────────────────────
INSERT INTO vehicle_engines (id, code, displacement_l, cylinders, fuel_type, aspiration) VALUES
  ('40000000-0000-0000-0000-000000000001', '2ZR-FAE',   1.8, 4, 'Gasoline', 'Naturally Aspirated'),
  ('40000000-0000-0000-0000-000000000002', 'L15B7',     1.5, 4, 'Gasoline', 'Turbocharged'),
  ('40000000-0000-0000-0000-000000000003', 'Nu 1.8',    1.8, 4, 'Gasoline', 'Naturally Aspirated'),
  ('40000000-0000-0000-0000-000000000004', 'G4FG',      1.6, 4, 'Gasoline', 'Naturally Aspirated'),
  ('40000000-0000-0000-0000-000000000005', 'M274.920',  2.0, 4, 'Gasoline', 'Turbocharged'),
  ('40000000-0000-0000-0000-000000000006', 'B48',       2.0, 4, 'Gasoline', 'Turbocharged'),
  ('40000000-0000-0000-0000-000000000007', 'EA888 1.8T',1.8, 4, 'Gasoline', 'Turbocharged'),
  ('40000000-0000-0000-0000-000000000008', 'HR15DE',    1.5, 4, 'Gasoline', 'Naturally Aspirated')
ON CONFLICT DO NOTHING;

-- ─── TRANSMISSIONS ──────────────────────────────────────────────────────────
INSERT INTO vehicle_transmissions (id, code, type, gears, manufacturer) VALUES
  ('50000000-0000-0000-0000-000000000001', 'K120 CVT',  'CVT',       NULL, 'Toyota'),
  ('50000000-0000-0000-0000-000000000002', 'HCF-2 CVT', 'CVT',       NULL, 'Honda'),
  ('50000000-0000-0000-0000-000000000003', 'A6GF1',     'Automatic', 6,    'Hyundai'),
  ('50000000-0000-0000-0000-000000000004', 'A6GF1-KIA', 'Automatic', 6,    'Kia'),
  ('50000000-0000-0000-0000-000000000005', '7G-Tronic+','Automatic', 7,    'Mercedes-Benz'),
  ('50000000-0000-0000-0000-000000000006', 'ZF 8HP',    'Automatic', 8,    'ZF'),
  ('50000000-0000-0000-0000-000000000007', 'DQ380 DSG', 'DCT',       7,    'Volkswagen'),
  ('50000000-0000-0000-0000-000000000008', 'RE0F11A CVT','CVT',      NULL, 'Nissan')
ON CONFLICT DO NOTHING;

-- ─── CONFIGURATIONS ─────────────────────────────────────────────────────────
INSERT INTO vehicle_configurations (id, generation_id, engine_id, transmission_id, drivetrain, market) VALUES
  ('60000000-0000-0000-0000-000000000001',
   '30000000-0000-0000-0000-000000000001','40000000-0000-0000-0000-000000000001','50000000-0000-0000-0000-000000000001','FWD','Global'),
  ('60000000-0000-0000-0000-000000000002',
   '30000000-0000-0000-0000-000000000002','40000000-0000-0000-0000-000000000002','50000000-0000-0000-0000-000000000002','FWD','Global'),
  ('60000000-0000-0000-0000-000000000003',
   '30000000-0000-0000-0000-000000000003','40000000-0000-0000-0000-000000000003','50000000-0000-0000-0000-000000000003','FWD','Global'),
  ('60000000-0000-0000-0000-000000000004',
   '30000000-0000-0000-0000-000000000004','40000000-0000-0000-0000-000000000004','50000000-0000-0000-0000-000000000004','FWD','Global'),
  ('60000000-0000-0000-0000-000000000005',
   '30000000-0000-0000-0000-000000000005','40000000-0000-0000-0000-000000000005','50000000-0000-0000-0000-000000000005','RWD','Global'),
  ('60000000-0000-0000-0000-000000000006',
   '30000000-0000-0000-0000-000000000006','40000000-0000-0000-0000-000000000006','50000000-0000-0000-0000-000000000006','RWD','Global'),
  ('60000000-0000-0000-0000-000000000007',
   '30000000-0000-0000-0000-000000000007','40000000-0000-0000-0000-000000000007','50000000-0000-0000-0000-000000000007','FWD','Global'),
  ('60000000-0000-0000-0000-000000000008',
   '30000000-0000-0000-0000-000000000008','40000000-0000-0000-0000-000000000008','50000000-0000-0000-0000-000000000008','FWD','Global')
ON CONFLICT DO NOTHING;

-- ─── COMPONENTS ─────────────────────────────────────────────────────────────
INSERT INTO vehicle_components (id, code, name_en, name_ar) VALUES
  ('70000000-0000-0000-0000-000000000001', 'ENGINE_OIL',    'Engine Oil',                     'زيت المحرك'),
  ('70000000-0000-0000-0000-000000000002', 'ATF',           'Automatic Transmission Fluid',   'زيت ناقل الحركة الأوتوماتيكي'),
  ('70000000-0000-0000-0000-000000000003', 'CVT',           'CVT Fluid',                      'زيت ناقل CVT'),
  ('70000000-0000-0000-0000-000000000004', 'MTF',           'Manual Transmission Fluid',      'زيت ناقل الحركة اليدوي'),
  ('70000000-0000-0000-0000-000000000005', 'DCT',           'Dual-Clutch Transmission Fluid', 'زيت ناقل DCT'),
  ('70000000-0000-0000-0000-000000000006', 'DIFFERENTIAL',  'Differential Oil',               'زيت الديفرنس'),
  ('70000000-0000-0000-0000-000000000007', 'TRANSFER_CASE', 'Transfer Case Fluid',            'زيت محور التوزيع'),
  ('70000000-0000-0000-0000-000000000008', 'COOLANT',       'Coolant',                        'سائل التبريد'),
  ('70000000-0000-0000-0000-000000000009', 'BRAKE_FLUID',   'Brake Fluid',                    'سائل الفرامل'),
  ('70000000-0000-0000-0000-000000000010', 'POWER_STEERING','Power Steering Fluid',           'زيت مضخة الدركسيون')
ON CONFLICT (code) DO NOTHING;

-- ─── LUBRICANT REQUIREMENTS ─────────────────────────────────────────────────
-- Toyota Corolla E210
INSERT INTO lubricant_requirements
  (id,configuration_id,component_id,viscosity,api_spec,acea_spec,ilsac_spec,jaso_spec,oem_approval,capacity_with_filter_l,capacity_without_filter_l,service_interval_km,notes,verified,source_id)
VALUES
  ('80000000-0000-0000-0001-000000000001',
   '60000000-0000-0000-0000-000000000001','70000000-0000-0000-0000-000000000001',
   '0W-16','SP',NULL,'GF-6B',NULL,NULL, 4.2, 3.9, 10000,'Toyota recommends 0W-16 for optimum fuel economy.',true,'00000000-0000-0000-0000-000000000001'),
  ('80000000-0000-0000-0001-000000000002',
   '60000000-0000-0000-0000-000000000001','70000000-0000-0000-0000-000000000003',
   NULL,NULL,NULL,NULL,NULL,'Toyota CVT Fluid FE', 7.6, NULL, 80000,'Use only Toyota Genuine CVT Fluid FE.',true,'00000000-0000-0000-0000-000000000001'),
  ('80000000-0000-0000-0001-000000000003',
   '60000000-0000-0000-0000-000000000001','70000000-0000-0000-0000-000000000008',
   NULL,NULL,NULL,NULL,NULL,'Toyota SLLC', 6.2, NULL, NULL,'Pink/red coolant only. Do not mix types.',true,'00000000-0000-0000-0000-000000000001'),
  ('80000000-0000-0000-0001-000000000004',
   '60000000-0000-0000-0000-000000000001','70000000-0000-0000-0000-000000000009',
   NULL,NULL,NULL,NULL,NULL,NULL, NULL, NULL, NULL,'DOT 3 or DOT 4 brake fluid.',true,'00000000-0000-0000-0000-000000000001'),

-- Honda Civic FC/FK
  ('80000000-0000-0000-0002-000000000001',
   '60000000-0000-0000-0000-000000000002','70000000-0000-0000-0000-000000000001',
   '0W-20','SP',NULL,'GF-6A',NULL,NULL, 3.5, 3.1, 7500,'Honda recommends 0W-20 full synthetic.',true,'00000000-0000-0000-0000-000000000002'),
  ('80000000-0000-0000-0002-000000000002',
   '60000000-0000-0000-0000-000000000002','70000000-0000-0000-0000-000000000003',
   NULL,NULL,NULL,NULL,NULL,'Honda HCF-2', 7.19, NULL, 90000,'Use only Honda HCF-2 CVT fluid.',true,'00000000-0000-0000-0000-000000000002'),
  ('80000000-0000-0000-0002-000000000003',
   '60000000-0000-0000-0000-000000000002','70000000-0000-0000-0000-000000000008',
   NULL,NULL,NULL,NULL,NULL,'Honda Type 2', 5.0, NULL, NULL,'Blue coolant. Use Honda Type 2 or equivalent.',true,'00000000-0000-0000-0000-000000000002'),
  ('80000000-0000-0000-0002-000000000004',
   '60000000-0000-0000-0000-000000000002','70000000-0000-0000-0000-000000000009',
   NULL,NULL,NULL,NULL,NULL,NULL, NULL, NULL, NULL,'DOT 3 brake fluid.',true,'00000000-0000-0000-0000-000000000002'),

-- Hyundai Elantra MD
  ('80000000-0000-0000-0003-000000000001',
   '60000000-0000-0000-0000-000000000003','70000000-0000-0000-0000-000000000001',
   '5W-30','SP',NULL,NULL,NULL,NULL, 4.0, 3.7, 10000,NULL,true,'00000000-0000-0000-0000-000000000003'),
  ('80000000-0000-0000-0003-000000000002',
   '60000000-0000-0000-0000-000000000003','70000000-0000-0000-0000-000000000002',
   NULL,NULL,NULL,NULL,NULL,'Hyundai ATF SP-IV', 7.3, NULL, 80000,'Use Hyundai Genuine ATF SP-IV only.',true,'00000000-0000-0000-0000-000000000003'),

-- Kia Cerato YD
  ('80000000-0000-0000-0004-000000000001',
   '60000000-0000-0000-0000-000000000004','70000000-0000-0000-0000-000000000001',
   '5W-30','SP',NULL,NULL,NULL,NULL, 3.6, 3.3, 10000,NULL,true,'00000000-0000-0000-0000-000000000004'),

-- Mercedes C-Class W205
  ('80000000-0000-0000-0005-000000000001',
   '60000000-0000-0000-0000-000000000005','70000000-0000-0000-0000-000000000001',
   '5W-30','SP','A3/B4',NULL,NULL,'MB 229.5', 7.0, 6.5, 10000,'MB 229.5 approval mandatory.',true,'00000000-0000-0000-0000-000000000005'),

-- BMW 3 Series G20
  ('80000000-0000-0000-0006-000000000001',
   '60000000-0000-0000-0000-000000000006','70000000-0000-0000-0000-000000000001',
   '0W-20','SP','C5',NULL,NULL,'BMW LL-17FE+', 5.75, 5.25, 15000,'BMW Longlife-17 FE+ mandatory for extended drain.',true,'00000000-0000-0000-0000-000000000006'),

-- VW Golf Mk7
  ('80000000-0000-0000-0007-000000000001',
   '60000000-0000-0000-0000-000000000007','70000000-0000-0000-0000-000000000001',
   '5W-40','SN','A3/B4',NULL,NULL,'VW 502 00', 5.7, 5.2, 15000,'VW 502 00 approval required.',true,'00000000-0000-0000-0000-000000000007'),

-- Nissan Sunny N17
  ('80000000-0000-0000-0008-000000000001',
   '60000000-0000-0000-0000-000000000008','70000000-0000-0000-0000-000000000001',
   '5W-30','SN',NULL,NULL,NULL,NULL, 3.7, 3.4, 10000,NULL,true,'00000000-0000-0000-0000-000000000008')

ON CONFLICT (configuration_id, component_id) DO NOTHING;

-- ─── LUBRICANT BRANDS ───────────────────────────────────────────────────────
INSERT INTO lubricant_brands (id, name, country) VALUES
  ('90000000-0000-0000-0000-000000000001', 'Mobil',         'USA'),
  ('90000000-0000-0000-0000-000000000002', 'Castrol',       'UK'),
  ('90000000-0000-0000-0000-000000000003', 'Liqui Moly',    'Germany'),
  ('90000000-0000-0000-0000-000000000004', 'Motul',         'France'),
  ('90000000-0000-0000-0000-000000000005', 'Toyota Genuine','Japan'),
  ('90000000-0000-0000-0000-000000000006', 'Honda Genuine', 'Japan'),
  ('90000000-0000-0000-0000-000000000007', 'Hyundai Genuine','South Korea'),
  ('90000000-0000-0000-0000-000000000008', 'Ravenol',       'Germany'),
  ('90000000-0000-0000-0000-000000000009', 'Shell',         'Netherlands'),
  ('90000000-0000-0000-0000-000000000010', 'Total',         'France'),
  ('90000000-0000-0000-0000-000000000011', 'Pennzoil',      'USA')
ON CONFLICT (name) DO NOTHING;

-- ─── LUBRICANT PRODUCTS ─────────────────────────────────────────────────────
INSERT INTO lubricant_products
  (id,brand_id,name,category,viscosity,api_spec,acea_spec,ilsac_spec,jaso_spec,oem_approvals,description,tds_url,source_id,last_verified_at)
VALUES
  ('A0000000-0000-0000-0000-000000000001',
   '90000000-0000-0000-0000-000000000001','Mobil 1 ESP X2','engine','0W-20','SP','C5',NULL,NULL,
   '["BMW LL-17FE+","MB 229.71"]','Full synthetic, low SAPS, BMW LL-17FE+ and MB 229.71 approved.',
   'https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-esp-x2-0w20',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000002',
   '90000000-0000-0000-0000-000000000001','Mobil 1 FS','engine','0W-40','SN','A3/B4',NULL,NULL,
   '["MB 229.5","VW 502 00","BMW LL-01","Porsche A40"]','Fully synthetic flagship oil.',
   'https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-fs-0w40',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000003',
   '90000000-0000-0000-0000-000000000002','Castrol Edge 0W-20','engine','0W-20','SP','C5',NULL,NULL,
   '["BMW LL-17FE+"]','Fluid titanium technology, BMW LL-17FE+ approved.',
   'https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-0w-20.html',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000004',
   '90000000-0000-0000-0000-000000000002','Castrol Edge 5W-30 C3','engine','5W-30','SP','C3',NULL,NULL,
   '["MB 229.51","dexos2"]','Low SAPS, MB 229.51 approved.',
   'https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-5w-30.html',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000005',
   '90000000-0000-0000-0000-000000000002','Castrol Edge 5W-40','engine','5W-40','SN','A3/B4',NULL,NULL,
   '["VW 502 00","MB 229.5"]','Full synthetic, VW 502 00 and MB 229.5 approved.',
   'https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-5w-40.html',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000006',
   '90000000-0000-0000-0000-000000000003','Liqui Moly Molygen New Generation 5W-40','engine','5W-40','SP','A3/B4',NULL,NULL,
   '["VW 502 00","MB 229.5","Porsche A40"]','Molybdenum-based additive package.',
   'https://www.liqui-moly.com/en/products/engine-oils/car-engine-oil/molygen-new-generation-5w-40',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000007',
   '90000000-0000-0000-0000-000000000004','Motul 8100 X-clean 5W-30','engine','5W-30','SP','C3',NULL,NULL,
   '["MB 229.51","BMW LL-04","VW 502 00"]','100% synthetic, low SAPS.',
   'https://www.motul.com/global/en/products/8100-x-clean-5w-30',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000008',
   '90000000-0000-0000-0000-000000000005','Toyota Genuine Motor Oil 0W-16','engine','0W-16','SP',NULL,'GF-6B',NULL,
   '["Toyota"]','OEM 0W-16 for E210 Corolla and other models.',
   NULL,'00000000-0000-0000-0000-000000000001', NOW()),

  ('A0000000-0000-0000-0000-000000000009',
   '90000000-0000-0000-0000-000000000005','Toyota Genuine Motor Oil 5W-30','engine','5W-30','SP',NULL,NULL,NULL,
   '["Toyota"]','Toyota OEM 5W-30.',
   NULL,'00000000-0000-0000-0000-000000000001', NOW()),

  ('A0000000-0000-0000-0000-000000000010',
   '90000000-0000-0000-0000-000000000006','Honda Genuine Motor Oil 0W-20','engine','0W-20','SP',NULL,'GF-6A',NULL,
   '["Honda"]','Honda OEM 0W-20 for Civic and Accord.',
   NULL,'00000000-0000-0000-0000-000000000002', NOW()),

  ('A0000000-0000-0000-0000-000000000011',
   '90000000-0000-0000-0000-000000000007','Hyundai Genuine 5W-30','engine','5W-30','SP',NULL,NULL,NULL,
   '["Hyundai"]','Hyundai OEM 5W-30.',
   NULL,'00000000-0000-0000-0000-000000000003', NOW()),

  ('A0000000-0000-0000-0000-000000000012',
   '90000000-0000-0000-0000-000000000005','Toyota CVT Fluid FE','cvt',NULL,NULL,NULL,NULL,NULL,
   '["Toyota CVT Fluid FE"]','Toyota OEM CVT Fluid FE for K120 and similar CVTs.',
   NULL,'00000000-0000-0000-0000-000000000001', NOW()),

  ('A0000000-0000-0000-0000-000000000013',
   '90000000-0000-0000-0000-000000000006','Honda HCF-2 CVT Fluid','cvt',NULL,NULL,NULL,NULL,NULL,
   '["Honda HCF-2"]','Honda OEM HCF-2 for Honda CVTs.',
   NULL,'00000000-0000-0000-0000-000000000002', NOW()),

  ('A0000000-0000-0000-0000-000000000014',
   '90000000-0000-0000-0000-000000000008','Ravenol CVT HCF-2 Fluid','cvt',NULL,NULL,NULL,NULL,NULL,
   '["Honda HCF-2"]','Ravenol HCF-2 compatible CVT fluid.',
   'https://www.ravenol.de/en/products/transmission-oils/cvt-oils/',
   '00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000015',
   '90000000-0000-0000-0000-000000000007','Hyundai Genuine ATF SP-IV','atf',NULL,NULL,NULL,NULL,NULL,
   '["Hyundai ATF SP-IV"]','Hyundai OEM ATF SP-IV.',
   NULL,'00000000-0000-0000-0000-000000000003', NOW()),

  ('A0000000-0000-0000-0000-000000000016',
   '90000000-0000-0000-0000-000000000005','Toyota SLLC Pink','coolant',NULL,NULL,NULL,NULL,NULL,
   '["Toyota SLLC"]','Toyota Super Long Life Coolant, pink/red.',
   NULL,'00000000-0000-0000-0000-000000000001', NOW()),

  ('A0000000-0000-0000-0000-000000000017',
   '90000000-0000-0000-0000-000000000006','Honda Type 2 Blue','coolant',NULL,NULL,NULL,NULL,NULL,
   '["Honda Type 2"]','Honda OEM Type 2 Blue coolant.',
   NULL,'00000000-0000-0000-0000-000000000002', NOW()),

  ('A0000000-0000-0000-0000-000000000018',
   '90000000-0000-0000-0000-000000000002','Castrol React DOT 4','brake',NULL,NULL,NULL,NULL,NULL,
   '["FMVSS 116 DOT 4"]','Castrol DOT 4 brake fluid.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000019',
   '90000000-0000-0000-0000-000000000002','Castrol React DOT 3','brake',NULL,NULL,NULL,NULL,NULL,
   '["FMVSS 116 DOT 3"]','Castrol DOT 3 brake fluid.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000020',
   '90000000-0000-0000-0000-000000000001','Mobil ATF D/M','atf',NULL,NULL,NULL,NULL,NULL,
   '["Dexron III"]','Mobil ATF D/M for Dexron III applications.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000021',
   '90000000-0000-0000-0000-000000000009','Shell Spirax S5 ATE 75W-90','gear','75W-90',NULL,NULL,NULL,NULL,
   '["API GL-5"]','Fully synthetic gear oil for differentials and axles.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000022',
   '90000000-0000-0000-0000-000000000010','Total Quartz 9000 Future 5W-30','engine','5W-30','SP','C3',NULL,NULL,
   '["MB 229.51","VW 505 01"]','Total Quartz, low SAPS for DPF-equipped vehicles.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000023',
   '90000000-0000-0000-0000-000000000011','Pennzoil Platinum 5W-30','engine','5W-30','SP',NULL,'GF-6A',NULL,
   '["dexos1 Gen 3"]','Pure Plus PurePlus Technology gas-to-liquid base oil.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000024',
   '90000000-0000-0000-0000-000000000003','Liqui Moly Special Tec AA 5W-20','engine','5W-20','SP',NULL,'GF-6A',NULL,
   '["Ford WSS-M2C948-B1","Chrysler MS-6395"]','Fuel economy oil for Ford/Chrysler applications.',
   NULL,'00000000-0000-0000-0000-000000000009', NOW()),

  ('A0000000-0000-0000-0000-000000000025',
   '90000000-0000-0000-0000-000000000004','Motul 8100 X-cess 5W-40','engine','5W-40','SP','A3/B4',NULL,NULL,
   '["VW 502 00","MB 229.3","Porsche A40","Renault RN0700/RN0710"]','100% synthetic for high performance engines.',
   'https://www.motul.com/global/en/products/8100-x-cess-5w-40',
   '00000000-0000-0000-0000-000000000009', NOW())

ON CONFLICT DO NOTHING;

-- ─── PRODUCT APPROVALS ──────────────────────────────────────────────────────
INSERT INTO lubricant_product_approvals (id, product_id, approval_code, evidence_url, verified_at) VALUES
  -- Mobil 1 ESP X2
  ('B0000000-0000-0001-0000-000000000001','A0000000-0000-0000-0000-000000000001','BMW LL-17FE+','https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-esp-x2-0w20',NOW()),
  ('B0000000-0000-0001-0000-000000000002','A0000000-0000-0000-0000-000000000001','MB 229.71','https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-esp-x2-0w20',NOW()),

  -- Mobil 1 FS
  ('B0000000-0000-0002-0000-000000000001','A0000000-0000-0000-0000-000000000002','MB 229.5','https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-fs-0w40',NOW()),
  ('B0000000-0000-0002-0000-000000000002','A0000000-0000-0000-0000-000000000002','VW 502 00','https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-fs-0w40',NOW()),
  ('B0000000-0000-0002-0000-000000000003','A0000000-0000-0000-0000-000000000002','BMW LL-01','https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-fs-0w40',NOW()),
  ('B0000000-0000-0002-0000-000000000004','A0000000-0000-0000-0000-000000000002','Porsche A40','https://www.mobil.com/en/lubricants/for-vehicle/passenger-car-engine-oils/mobil-1-fs-0w40',NOW()),

  -- Castrol Edge 0W-20
  ('B0000000-0000-0003-0000-000000000001','A0000000-0000-0000-0000-000000000003','BMW LL-17FE+','https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-0w-20.html',NOW()),

  -- Castrol Edge 5W-30 C3
  ('B0000000-0000-0004-0000-000000000001','A0000000-0000-0000-0000-000000000004','MB 229.51','https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-5w-30.html',NOW()),
  ('B0000000-0000-0004-0000-000000000002','A0000000-0000-0000-0000-000000000004','dexos2','https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-5w-30.html',NOW()),

  -- Castrol Edge 5W-40
  ('B0000000-0000-0005-0000-000000000001','A0000000-0000-0000-0000-000000000005','VW 502 00','https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-5w-40.html',NOW()),
  ('B0000000-0000-0005-0000-000000000002','A0000000-0000-0000-0000-000000000005','MB 229.5','https://www.castrol.com/en_gb/united-kingdom/home/car-engine-oil/castrol-edge/castrol-edge-5w-40.html',NOW()),

  -- Liqui Moly Molygen 5W-40
  ('B0000000-0000-0006-0000-000000000001','A0000000-0000-0000-0000-000000000006','VW 502 00','https://www.liqui-moly.com/en/products/engine-oils/car-engine-oil/molygen-new-generation-5w-40',NOW()),
  ('B0000000-0000-0006-0000-000000000002','A0000000-0000-0000-0000-000000000006','MB 229.5','https://www.liqui-moly.com/en/products/engine-oils/car-engine-oil/molygen-new-generation-5w-40',NOW()),
  ('B0000000-0000-0006-0000-000000000003','A0000000-0000-0000-0000-000000000006','Porsche A40','https://www.liqui-moly.com/en/products/engine-oils/car-engine-oil/molygen-new-generation-5w-40',NOW()),

  -- Motul 8100 X-clean 5W-30
  ('B0000000-0000-0007-0000-000000000001','A0000000-0000-0000-0000-000000000007','MB 229.51','https://www.motul.com/global/en/products/8100-x-clean-5w-30',NOW()),
  ('B0000000-0000-0007-0000-000000000002','A0000000-0000-0000-0000-000000000007','BMW LL-04','https://www.motul.com/global/en/products/8100-x-clean-5w-30',NOW()),
  ('B0000000-0000-0007-0000-000000000003','A0000000-0000-0000-0000-000000000007','VW 502 00','https://www.motul.com/global/en/products/8100-x-clean-5w-30',NOW()),

  -- Toyota 0W-16
  ('B0000000-0000-0008-0000-000000000001','A0000000-0000-0000-0000-000000000008','Toyota',NULL,NOW()),

  -- Toyota 5W-30
  ('B0000000-0000-0009-0000-000000000001','A0000000-0000-0000-0000-000000000009','Toyota',NULL,NOW()),

  -- Honda 0W-20
  ('B0000000-0000-0010-0000-000000000001','A0000000-0000-0000-0000-000000000010','Honda',NULL,NOW()),

  -- Hyundai 5W-30
  ('B0000000-0000-0011-0000-000000000001','A0000000-0000-0000-0000-000000000011','Hyundai',NULL,NOW()),

  -- Toyota CVT FE
  ('B0000000-0000-0012-0000-000000000001','A0000000-0000-0000-0000-000000000012','Toyota CVT Fluid FE',NULL,NOW()),

  -- Honda HCF-2
  ('B0000000-0000-0013-0000-000000000001','A0000000-0000-0000-0000-000000000013','Honda HCF-2',NULL,NOW()),

  -- Ravenol HCF-2
  ('B0000000-0000-0014-0000-000000000001','A0000000-0000-0000-0000-000000000014','Honda HCF-2','https://www.ravenol.de/en/products/transmission-oils/cvt-oils/',NOW()),

  -- Hyundai ATF SP-IV
  ('B0000000-0000-0015-0000-000000000001','A0000000-0000-0000-0000-000000000015','Hyundai ATF SP-IV',NULL,NOW()),

  -- Toyota SLLC
  ('B0000000-0000-0016-0000-000000000001','A0000000-0000-0000-0000-000000000016','Toyota SLLC',NULL,NOW()),

  -- Honda Type 2
  ('B0000000-0000-0017-0000-000000000001','A0000000-0000-0000-0000-000000000017','Honda Type 2',NULL,NOW()),

  -- Castrol DOT 4
  ('B0000000-0000-0018-0000-000000000001','A0000000-0000-0000-0000-000000000018','FMVSS 116 DOT 4',NULL,NOW()),

  -- Castrol DOT 3
  ('B0000000-0000-0019-0000-000000000001','A0000000-0000-0000-0000-000000000019','FMVSS 116 DOT 3',NULL,NOW()),

  -- Mobil ATF D/M
  ('B0000000-0000-0020-0000-000000000001','A0000000-0000-0000-0000-000000000020','Dexron III',NULL,NOW()),

  -- Shell Spirax S5
  ('B0000000-0000-0021-0000-000000000001','A0000000-0000-0000-0000-000000000021','API GL-5',NULL,NOW()),

  -- Total Quartz 5W-30
  ('B0000000-0000-0022-0000-000000000001','A0000000-0000-0000-0000-000000000022','MB 229.51',NULL,NOW()),
  ('B0000000-0000-0022-0000-000000000002','A0000000-0000-0000-0000-000000000022','VW 505 01',NULL,NOW()),

  -- Motul 8100 X-cess 5W-40
  ('B0000000-0000-0025-0000-000000000001','A0000000-0000-0000-0000-000000000025','VW 502 00','https://www.motul.com/global/en/products/8100-x-cess-5w-40',NOW()),
  ('B0000000-0000-0025-0000-000000000002','A0000000-0000-0000-0000-000000000025','MB 229.3','https://www.motul.com/global/en/products/8100-x-cess-5w-40',NOW()),
  ('B0000000-0000-0025-0000-000000000003','A0000000-0000-0000-0000-000000000025','Porsche A40','https://www.motul.com/global/en/products/8100-x-cess-5w-40',NOW())

ON CONFLICT DO NOTHING;

-- ─── DEFAULT ADMIN USER (password: admin123) ────────────────────────────────
-- bcrypt hash of 'admin123'
INSERT INTO users (id, email, hashed_password, is_admin) VALUES
  ('C0000000-0000-0000-0000-000000000001',
   'admin@khalil-oil.local',
   '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TQLRhN.A5g3yEVqmrxGvGQEQ4J/G',
   true)
ON CONFLICT (email) DO NOTHING;

COMMIT;
