"""
Módulo de Autenticação usando streamlit-authenticator.

Este módulo encapsula a autenticação de usuários com a biblioteca streamlit-authenticator,
fornecendo uma interface simples para login, logout e gerenciamento de sessão.

Uso:
    from auth import AuthenticatorManager
    
    auth_manager = AuthenticatorManager()
    auth_manager.render_login()
    
    if auth_manager.is_authenticated():
        st.write("Bem-vindo!")
"""

import streamlit as st
import yaml
from pathlib import Path
import streamlit_authenticator as stauth
from yaml.loader import SafeLoader


class AuthenticatorManager:
    """
    Gerencia autenticação usando streamlit-authenticator.
    
    Responsabilidades:
      - Carregar configuração de usuários (YAML ou criar padrão).
      - Renderizar interface de login via streamlit-authenticator.
      - Manter estado de sessão autenticada.
    """

    def __init__(self, config_path: str = "config.yaml"):
        """
        Inicializa o gerenciador de autenticação.

        Args:
            config_path (str): Caminho do arquivo YAML com configuração de usuários.
                               Se não existir, cria com usuários padrão.
        """
        self.config_path = config_path
        self.config = self._load_or_create_config()
        self.authenticator = self._init_authenticator()

    def _load_or_create_config(self) -> dict:
        """
        Carrega configuração YAML existente ou cria padrão.

        Returns:
            dict: Configuração com credenciais de usuários.
        """
        config_file = Path(self.config_path)
        
        if config_file.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return yaml.load(f, Loader=SafeLoader)
        else:
            # Configuração padrão com usuário admin
            default_config = {
                'credentials': {
                    'usernames': {
                        'admin': {
                            'name': 'Admin User',
                            'password': 'senha123'  # DEVE ser mudada em produção
                        }
                    }
                },
                'cookie': {
                    'expiry_days': 30,
                    'key': 'some_signature_key',
                    'name': 'streamlit_auth'
                },
                'pre-authorized': {
                    'emails': []
                }
            }
            
            # Salva configuração padrão
            with open(self.config_path, 'w', encoding='utf-8') as f:
                yaml.dump(default_config, f, default_flow_style=False)
            
            return default_config

    def _init_authenticator(self):
        """
        Inicializa o objeto Authenticator da biblioteca streamlit-authenticator.

        Returns:
            streamlit_authenticator.Authenticate: Instância configurada.
        """
        return stauth.Authenticate(
            self.config['credentials'],
            self.config['cookie']['name'],
            self.config['cookie']['key'],
            self.config['cookie']['expiry_days']
        )

    def render_login(self):
        """
        Renderiza o formulário de login/logout na sidebar.

        Utiliza a interface built-in do streamlit-authenticator.
        Após autenticação bem-sucedida, st.session_state['authentication_status'] é True.
        """
        try:
            self.authenticator.login(location='sidebar')
        except Exception as e:
            st.sidebar.error(f"Erro ao renderizar login: {e}")

    def is_authenticated(self) -> bool:
        """
        Verifica se o usuário está autenticado.

        Returns:
            bool: True se autenticado, False caso contrário.
        """
        return st.session_state.get('authentication_status', False)

    def get_username(self) -> str:
        """
        Retorna o nome de usuário autenticado.

        Returns:
            str: Nome do usuário ou string vazia se não autenticado.
        """
        return st.session_state.get('username', '')

    def render_logout(self):
        """
        Renderiza botão de logout na sidebar se usuário está autenticado.
        """
        if self.is_authenticated():
            self.authenticator.logout(location='sidebar')
