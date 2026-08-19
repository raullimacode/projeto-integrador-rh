import streamlit as st
import requests

# URL Base da API do Xano
BASE_URL = "https://x8ki-letl-twmt.n7.xano.io/api:TVS5DJM-"  # Mantenha a sua URL base aqui

# Configuração da página
st.set_page_config(
    page_title="Gestão de RH - PI",
    page_icon="👥",
    layout="wide"
)

# Inicialização da sessão
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "user_email" not in st.session_state:
    st.session_state.user_email = ""

# --- FUNÇÕES DE INTEGRAÇÃO COM XANO ---

def get_departments():
    """Busca a lista de departamentos cadastrados no Xano"""
    try:
        response = requests.get(f"{BASE_URL}/departments")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Erro ao conectar com o backend: {e}")
        return []

def get_employees():
    """Busca todos os colaboradores cadastrados no Xano"""
    try:
        response = requests.get(f"{BASE_URL}/employees")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Erro ao carregar colaboradores: {e}")
        return []

def create_employee(data):
    """Cadastra um novo colaborador na tabela 'employees' do Xano"""
    try:
        response = requests.post(f"{BASE_URL}/employees", json=data)
        return response.status_code in [200, 201]
    except Exception as e:
        st.error(f"Erro ao cadastrar: {e}")
        return False

# --- MENU LATERAL ---
st.sidebar.title("🏢 Painel de RH")

if st.session_state.authenticated:
    st.sidebar.write(f"👤 Logado como: **{st.session_state.user_email}**")
    page = st.sidebar.radio(
        "Navegação",
        ["Dashboard", "Prontuário Digital", "Solicitações de Férias"]
    )
    if st.sidebar.button("Sair (Logout)"):
        st.session_state.authenticated = False
        st.session_state.user_email = ""
        st.rerun()
else:
    page = "Login"

# --- MÓDULO 1: LOGIN ---
if page == "Login":
    st.title("🔐 Acesso ao Sistema de RH")
    
    with st.form("login_form"):
        email = st.text_input("E-mail")
        password = st.text_input("Senha", type="password")
        submit = st.form_submit_button("Entrar")
        
        if submit:
            if email and password:
                st.session_state.authenticated = True
                st.session_state.user_email = email
                st.success("Login realizado com sucesso!")
                st.rerun()
            else:
                st.error("Por favor, preencha todos os campos.")

# --- MÓDULO 2: DASHBOARD ---
elif page == "Dashboard":
    st.title("📊 Dashboard de Métricas de RH")
    
    employees = get_employees()
    departments = get_departments()
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total de Colaboradores", len(employees))
    col2.metric("Departamentos Cadastrados", len(departments))
    col3.metric("Férias Pendentes", "0")
    
    st.markdown("---")
    st.subheader("Visão Geral do Sistema")
    st.info("O dashboard consome dados diretamente do banco relacional do Xano.")

# --- MÓDULO 3: PRONTUÁRIO DIGITAL ---
elif page == "Prontuário Digital":
    st.title("👥 Prontuário Digital do Colaborador")
    
    tab1, tab2 = st.tabs(["📋 Listagem de Colaboradores", "➕ Cadastrar Colaborador"])
    
    # Aba 1: Lista em tempo real do Xano
    with tab1:
        st.subheader("Colaboradores Cadastrados")
        employees = get_employees()
        if employees:
            st.dataframe(employees, use_container_width=True)
        else:
            st.info("Nenhum colaborador cadastrado até o momento.")
            
    # Aba 2: Form para enviar dados via POST
    with tab2:
        st.subheader("Novo Colaborador")
        with st.form("new_employee"):
            job_title = st.text_input("Cargo / Função")
            hire_date = st.date_input("Data de Admissão")
            salary = st.number_input("Salário (R$)", min_value=0.0, step=500.0)
            status = st.selectbox("Status", ["ACTIVE", "INACTIVE", "ON_VACATION"])
            
            salvar = st.form_submit_button("Salvar no Backend (Xano)")
            
            if salvar:
                payload = {
                    "job_title": job_title,
                    "hire_date": str(hire_date),
                    "salary": salary,
                    "status": status
                }
                if create_employee(payload):
                    st.success("Colaborador salvo com sucesso no banco de dados!")
                    st.rerun()
                else:
                    st.error("Falha ao salvar colaborador no Xano.")

# --- MÓDULO 4: GESTÃO DE FÉRIAS ---
elif page == "Solicitações de Férias":
    st.title("🏖️ Gestão de Férias e Ausências")
    st.subheader("Nova Solicitação de Férias")
    
    col1, col2 = st.columns(2)
    start_date = col1.date_input("Data de Início")
    end_date = col2.date_input("Data do Término")
    
    if st.button("Enviar Solicitação"):
        st.success("Solicitação registrada!")