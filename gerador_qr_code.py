import streamlit as st
import qrcode
from io import BytesIO

# 1. Configuração da Página
st.set_page_config(page_title="Gerador de QR Code", page_icon="📱")
st.title("Gerador de QR Code 📱")
st.write("Crie QR Codes estáticos e gratuitos para os seus links.")

# 2. Entrada de Dados (Onde o usuário digita o link)
link = st.text_input("Digite a URL que deseja transformar em QR Code:", placeholder="https://www.exemplo.com")

# 3. Botão para gerar
if st.button("Gerar QR Code", type="primary"):
    if link:
        # Criação do QR Code (mesma lógica do script anterior)
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(link)
        qr.make(fit=True)
        
        imagem_qr = qr.make_image(fill_color="black", back_color="white")
        
        # 4. Salvar a imagem na memória para exibir na web
        buffer = BytesIO()
        imagem_qr.save(buffer, format="PNG")
        
        # 5. Mostrar a imagem na tela
        st.image(buffer, caption=f"QR Code para: {link}", width=300)
        
        # 6. Criar um botão de Download
        st.download_button(
            label="Baixar Imagem (PNG)",
            data=buffer.getvalue(),
            file_name="meu_qr_code.png",
            mime="image/png"
        )
    else:
        # Aviso caso o usuário clique no botão sem digitar nada
        st.warning("Por favor, digite um link antes de gerar o QR Code!")