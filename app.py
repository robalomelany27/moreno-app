import streamlit as st
import pandas as pd
import time
import random
# --- CONFIGURACIÓN INICIAL ---
st.set_page_config(page_title="Moreno Sustentable - Fiscalización", layout="centered")

# Estilos CSS para que parezca una app oficial
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #007bff; color: white; }
    .success-box { padding: 15px; background-color: #d4edda; color: #155724; border-radius: 5px; border: 1px solid #c3e6cb; }
    .warning-box { padding: 15px; background-color: #fff3cd; color: #856404; border-radius: 5px; border: 1px solid #ffeeba; }
    </style>
""", unsafe_allow_html=True)

# --- CABECERA ---
st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Coat_of_arms_of_Moreno_Party.svg/1200px-Coat_of_arms_of_Moreno_Party.svg.png", width=80)
st.title("Sistema de Declaración y Fiscalización")
st.markdown("**Secretaría de Ambiente y Desarrollo Económico**")
st.divider()

# --- FORMULARIO DE CARGA DE EVIDENCIA ---
st.subheader("1. Carga de Comprobantes")
st.info("Para validar su Huella de Carbono, debe subir las facturas de servicios del último mes.")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### ⚡ Energía Eléctrica")
    factura_luz = st.file_uploader("Subir factura EDENOR (PDF/JPG)", type=["pdf", "jpg", "png"], key="luz")

with col2:
    st.markdown("#### 🔥 Gas Natural")
    factura_gas = st.file_uploader("Subir factura NATURGY (PDF/JPG)", type=["pdf", "jpg", "png"], key="gas")

# --- LÓGICA DE "SCANNING" (Simulación de OCR/IA) ---
consumo_luz = 0.0
consumo_gas = 0.0
evidencia_valida = False

if factura_luz and factura_gas:
    with st.spinner('🔍 Analizando documentos con IA Fiscalizadora...'):
        time.sleep(2) # Simula tiempo de procesamiento
        
        # AQUÍ IRÍA LA CONEXIÓN REAL CON UNA IA (Ej. Google Document AI o GPT-4 Vision)
        # Para el demo, simulamos que extrajo estos datos:
        consumo_luz = float(random.randint(1500, 5000)) # Simula extracción
        consumo_gas = float(random.randint(500, 2000))  # Simula extracción
        evidencia_valida = True
    
    st.success("✅ Documentos validados correctamente. Datos extraídos:")
    
    # Mostrar datos extraídos automáticamente (El usuario no puede mentir)
    c1, c2 = st.columns(2)
    c1.metric("Consumo Eléctrico Detectado", f"{consumo_luz} kWh")
    c2.metric("Consumo Gas Detectado", f"{consumo_gas} m3")
    
    st.caption("⚠️ Si los datos son incorrectos, solicite revisión manual al 0800-MORENO.")

# --- CÁLCULO DE IMPUESTO/TASA ---
if evidencia_valida:
    st.divider()
    st.subheader("2. Determinación de Tasa Ambiental")
    
    # Cálculo de Huella (Factores de emisión reales aprox Argentina)
    huella_luz = consumo_luz * 0.29  # kgCO2 por kWh
    huella_gas = consumo_gas * 1.98  # kgCO2 por m3
    huella_total_ton = (huella_luz + huella_gas) / 1000
    
    st.write(f"**Huella de Carbono Mensual:** {huella_total_ton:.2f} Toneladas CO2e")
    
    # Algoritmo de Cobro (Esto es lo rentable)
    precio_por_tonelada = 15000 # Pesos Argentinos (ejemplo)
    total_pagar = huella_total_ton * precio_por_tonelada
    
    # Bonificación por Zona (Ej. Parques Industriales pagan menos para fomentar industria)
    zona = st.selectbox("Seleccione ubicación del establecimiento:", ["Moreno Centro", "Parque Industrial I", "Parque Industrial II", "Trujui"])
    
    descuento = 0
    if "Parque Industrial" in zona:
        descuento = 0.20
        st.write("🟢 Bonificación 20% aplicada (Zona Industrial Promovida)")
    
    monto_final = total_pagar * (1 - descuento)
    
    # --- RESULTADO FINAL Y PAGO ---
    st.markdown(f"""
    <div class="warning-box">
        <h2 style="text-align: center; margin:0;">MONTO A PAGAR: $ {monto_final:,.2f}</h2>
        <p style="text-align: center; margin:0;">Vencimiento: 10/10/2024</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    if st.button("💳 PAGAR TASA Y EMITIR CERTIFICADO"):
        st.balloons()
        st.success("Pago procesado. Su certificado 'Moreno Verde' ha sido enviado al mail fiscal.")
        # Aquí se guardaría en la base de datos real

elif not (factura_luz and factura_gas):
    st.warning("⚠️ Pendiente: Suba las facturas para habilitar el botón de pago.")
