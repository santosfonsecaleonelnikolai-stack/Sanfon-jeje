// Conexión con tu proyecto de Supabase. Los pasos completos están en GUIA.md.
//
// En Supabase: Project Settings → API Keys (o «Data API»):
//   supabaseUrl      «Project URL», algo como https://abcdefghijklmnop.supabase.co
//   supabaseAnonKey  la llave PÚBLICA: «anon public» (empieza con eyJ…) o «publishable» (empieza con sb_publishable_…)
//
// Esta llave es pública a propósito: lo que protege tus datos son las reglas de acceso de
// supabase/01-esquema.sql (sin cuenta aprobada no se ve nada).
// NUNCA pegues aquí la llave «service_role» ni la «secret»: dan acceso a todo.
window.SANFON_CONFIG = {
  supabaseUrl: '',
  supabaseAnonKey: '',
};
