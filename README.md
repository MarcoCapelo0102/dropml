# DropML PRO 🛒

Assistente de dropshipping com IA integrado ao Mercado Livre e Shopee.

---

## Como subir no Railway

### 1. Crie uma conta
Acesse https://railway.app e crie conta gratuita (pode usar GitHub).

### 2. Novo projeto
- Clique em **"New Project"**
- Escolha **"Deploy from GitHub repo"** ou **"Empty project"**

### 3. Subir os arquivos (opção mais fácil: GitHub)
1. Crie um repositório no GitHub (pode ser privado)
2. Suba os 4 arquivos desta pasta:
   - `server.py`
   - `dropml-pro.html`
   - `requirements.txt`
   - `Procfile`
   - `railway.toml`
3. No Railway, conecte o repositório

### 4. Deploy automático
O Railway detecta o Python, instala e roda `python server.py`.
Em ~2 minutos seu site estará no ar com uma URL tipo:
`https://dropml-pro-production.up.railway.app`

---

## Variáveis de ambiente (opcional)
O Railway injeta `PORT` automaticamente — não precisa configurar nada.

---

## Funcionalidades
- 🤖 **IA Chat** — análise de produtos, nichos, estratégias
- 📋 **Anúncios ML** — gerar e publicar via API
- 🛒 **Shopee** — buscar produtos via API real
- 💰 **Calculadora de Margem** — com todas as taxas do ML

---

## APIs necessárias
Configure na sidebar do app após acessar o site:

**Mercado Livre:**
- App ID (Client ID) e Client Secret → https://developers.mercadolivre.com.br
- Access Token → gerado via OAuth do ML

**Shopee:**
- Partner ID, Partner Key, Shop ID, Access Token → https://open.shopee.com

---

## Rodar localmente
```bash
python3 server.py
# Acesse: http://localhost:8765
```
