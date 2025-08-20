# 📱 Automação WhatsApp com PyAutoGUI

Este projeto é um script em **Python** que automatiza a abertura do **WhatsApp Desktop** no Windows usando a biblioteca `pyautogui` para simulação de teclado e `keyboard` para criar atalhos personalizados.

## 🚀 Funcionalidades
- Atalho `Ctrl + Alt + A` abre automaticamente o WhatsApp no computador.
- Simulação de teclas para pesquisar e abrir o aplicativo.
- Pode ser expandido para enviar mensagens, abrir conversas ou executar outras automações.

## 🛠️ Tecnologias Utilizadas
- [Python 3.x](https://www.python.org/)
- [PyAutoGUI](https://pyautogui.readthedocs.io/en/latest/) – automação de teclado e mouse.
- [Keyboard](https://pypi.org/project/keyboard/) – criação de atalhos de teclado.

## 📦 Como instalar e rodar o projeto

1. Clone este repositório:
   ```bash
   git clone https://github.com/seu-usuario/whatsapp-automation.git
   cd whatsapp-automation
Crie um ambiente virtual (opcional, mas recomendado):

bash
Copiar
Editar
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
Instale as dependências:

bash
Copiar
Editar
pip install pyautogui keyboard
Execute o script:

bash
Copiar
Editar
python main.py
Use a combinação Ctrl + Alt + A para abrir o WhatsApp.

Pressione Esc para encerrar o programa.

⚠️ Observações
Funciona apenas se o WhatsApp Desktop estiver instalado no Windows.

Pode ser adaptado para outros programas (basta trocar o nome no pyautogui.write("WhatsApp")).

Requer permissões de administrador em alguns sistemas para capturar teclas.

🤝 Contribuição
Sinta-se à vontade para sugerir melhorias!
Faça um fork, crie sua branch (git checkout -b minha-feature), commit suas alterações e abra um Pull Request.