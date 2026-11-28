export interface Component {
  id: string;
  code: string;
  name_en: string;
  name_ar: string;
}

export interface DecodedVehicle {
  vin: string;
  year: string | null;
  make: string | null;
  model: string | null;
  trim: string | null;
  engine_displacement_l: string | null;
  engine_cylinders: string | null;
  engine_model: string | null;
  fuel_type: string | null;
  transmission_style: string | null;
  drive_type: string | null;
  body_class: string | null;
  error_code: string | null;
  error_text: string | null;
}

export interface VehicleProfile {
  configuration_id: string | null;
  decoded: DecodedVehicle;
  components: Component[];
  confidence: 'high' | 'medium' | 'low';
  notes: string[];
}

export interface Requirement {
  id: string;
  viscosity: string | null;
  api_spec: string | null;
  acea_spec: string | null;
  ilsac_spec: string | null;
  jaso_spec: string | null;
  oem_approval: string | null;
  capacity_with_filter_l: number | null;
  capacity_without_filter_l: number | null;
  service_interval_km: number | null;
  notes: string | null;
  verified: boolean;
}

export interface ProductApproval {
  approval_code: string;
  evidence_url: string | null;
}

export interface Product {
  id: string;
  brand_name: string;
  name: string;
  category: string;
  viscosity: string | null;
  api_spec: string | null;
  acea_spec: string | null;
  ilsac_spec: string | null;
  jaso_spec: string | null;
  tds_url: string | null;
  status: 'OFFICIALLY_APPROVED' | 'SPECIFICATION_MATCH';
  reasons: string[];
  approvals: ProductApproval[];
}

export interface RecommendationResponse {
  requirement: Requirement | null;
  products: Product[];
  warning: string | null;
}
