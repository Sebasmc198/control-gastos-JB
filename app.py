
import streamlit as st
import pandas as pd
import gspread
from datetime import datetime
from google.oauth2.service_account import Credentials

# ----------------------------------------
# CONEXIÓN GOOGLE SHEETS
# ----------------------------------------

scope = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_info(
    st.secrets["gcp_service_account"],
    scopes=scope
)

client = gspread.authorize(creds)

sheet = client.open_by_key(
    "18D_ctBRRxOSGcHIqdQJ0UmcC1w0valrq9teE6u0q-tQ"
).sheet1

# ----------------------------------------
# VERIFICAR Y ACTUALIZAR ENCABEZADOS
# ----------------------------------------

encabezados = sheet.row_values(1)

if "Proveedor" not in encabezados:
    sheet.update_cell(1, len(encabezados) + 1, "Proveedor")

# ----------------------------------------
# LISTAS
# ----------------------------------------

INSUMOS = [
    "Barras de proteina",
    "Agua",
    "Aguacate",
    "Almendras",
    "Amaranto",
    "Apio",
    "Avena",
    "Azucar",
    "Betabel",
    "Blueberries",
    "Brownies",
    "Café",
    "Caramelo",
    "Chapatas",
    "Chia",
    "Chiles",
    "Chipotle",
    "Crema de cacahuate",
    "Crema pistache",
    "Croissants",
    "Curcuma",
    "Espinaca",
    "Fresa",
    "Frutos Rojos",
    "Frutos secos",
    "Galletas colorado",
    "Galletas Costco",
    "Gomitas",
    "Granola",
    "Hielo",
    "Hierbas finas",
    "Jamon",
    "Jengibre",
    "Jitomate",
    "Leche Carnation",
    "Leche",
    "Leche de almendras",
    "Leche proteina",
    "Lechuga",
    "Limon",
    "Linaza",
    "Mango",
    "Mantequilla",
    "Manzana",
    "Matcha",
    "Mayonesa",
    "Miel",
    "Muffins",
    "Naranja",
    "Nesquick",
    "Nopal",
    "Nuez",
    "Nutella",
    "Pan Sandwich",
    "Pancho Pan",
    "Papaya",
    "Pechuga de pavo",
    "Pepino",
    "Pina",
    "Platano",
    "Queso de cabra",
    "Queso mozzarella",
    "Queso panela",
    "Queso suizo",
    "Salsita",
    "Sirope (maple)",
    "Stevia",
    "Toronja",
    "Vainilla",
    "Wafles",
    "Yogurth",
    "Zanahoria",
    "Aluminio",
    "Bolsas basura",
    "Bolsas Karf",
    "Bolsas chiles",
    "Charolas RB 160",
    "Charolas portavasos",
    "Detergente",
    "Papel cuadriculado",
    "Popotes",
    "Servilletas",
    "Vasos chicos",
    "Vasos grandes",
    "Vasos latte",
    "Vasos cafe",
    "Vasitos salsita",
    "Conchas",
    "Servilletas"
    "Otro"
]

OPERATIVOS = [
    "Gasolina",
    "Luz",
    "Internet",
    "Servicio de agua",
    "Renta",
    "Detergente",
    "Publicidad",
    "Spotify",
    "Vehiculo",
    "Recoleccion Basura",
    "Telefono",
    "Otro"
]

PERSONAL = [
    "Comida",
    "Gasto casa "
    "Gasto personal"
    "Otro"
]

# ----------------------------------------
# INTERFAZ
# ----------------------------------------

st.title("Control de Gastos Jugo Bonito")

st.subheader("Registrar nuevo gasto")

# FECHA
fecha = st.date_input(
    "Fecha",
    datetime.today()
)

# TIPO DE GASTO
tipo_gasto = st.selectbox(
    "Tipo de gasto",
    ["Insumo", "Operativo", "Personal"]
)

# CONCEPTO
if tipo_gasto == "Insumo":

    concepto = st.selectbox(
        "Producto",
        INSUMOS
    )

elif tipo_gasto == "Operativo":

    concepto = st.selectbox(
        "Concepto",
        OPERATIVOS
    )

else:

    concepto = st.selectbox(
        "Concepto",
        PERSONAL
    )

# PROVEEDOR
proveedor = st.text_input(
    "Proveedor",
    placeholder="Nombre del proveedor o persona que recibe el pago"
)

# MONTO
monto = st.number_input(
    "Monto",
    min_value=0.0,
    step=1.0
)

# MÉTODO DE PAGO
metodo_pago = st.selectbox(
    "Método de pago",
    [
        "Efectivo",
        "Tarjeta",
        "Transferencia"
    ]
)

# COMENTARIOS
comentarios = st.text_area(
    "Comentarios"
)

# ----------------------------------------
# GUARDAR GASTO
# ----------------------------------------

if st.button("Guardar gasto"):

    if monto <= 0:
        st.warning("Ingresa un monto mayor a cero.")

    else:

        sheet.append_row([
            str(fecha),
            tipo_gasto,
            concepto,
            monto,
            metodo_pago,
            comentarios,
            proveedor
        ])

        st.success("Gasto guardado correctamente")

# ----------------------------------------
# MOSTRAR HISTORIAL
# ----------------------------------------

st.subheader("Últimos gastos")

datos = sheet.get_all_records()

if datos:

    df = pd.DataFrame(datos)

    st.dataframe(
        df.tail(20),
        use_container_width=True
    )

    total = df["Monto"].sum()

    st.metric(
        "Total gastado",
        f"${total:,.2f}"
    )
