# RemoveFundo Gratis

Projeto inicial funcional com interface responsiva e API de remoção de fundo usando `rembg` (modelo U2-Net).

## Executar no computador

1. Instale Python 3.10 ou superior.
2. Abra um terminal nesta pasta.
3. Crie um ambiente virtual (recomendado):
   - Windows: `python -m venv .venv` e `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` e `source .venv/bin/activate`
4. Instale as dependências: `pip install -r requirements.txt`
5. Inicie: `uvicorn app:app --host 0.0.0.0 --port 8000`
6. Acesse `http://localhost:8000`.

Na primeira execução, o rembg pode baixar o modelo de IA. Isso exige internet e espaço em disco.

## Usar no celular

O HTML pode ser editado no celular, mas a remoção real de fundo depende do backend Python. Para usar no Android, é mais simples hospedar este projeto em um serviço que aceite Python/FastAPI. Depois, abra o endereço publicado no navegador do celular.

## Observações importantes

- O projeto não armazena imagens em banco de dados; o processamento é feito na memória.
- O plano gratuito de hospedagem pode ter limites de memória, tempo e uso.
- O modelo U2-Net e `rembg` têm licenças e condições próprias; verifique-as antes de uso comercial.
- O fundo colorido ou enviado pelo usuário é uma prévia de visualização. O botão de download baixa o PNG original transparente.
- Antes de publicar, adicione HTTPS, limites de requisições e proteção contra abuso.


## Espaços para anúncios

A interface contém três espaços reservados para publicidade: acima da ferramenta, abaixo da ferramenta e perto do rodapé. Eles são apenas espaços visuais; nenhum anúncio é carregado automaticamente.

Para monetizar, será necessário:
1. Ter um site publicado em um domínio ou endereço elegível.
2. Criar/configurar uma conta numa rede de anúncios, como Google AdSense, cumprindo os requisitos e políticas atuais.
3. Inserir os códigos oficiais fornecidos pela rede nos locais reservados.
4. Aguardar a análise/aprovação da rede. A aprovação não é garantida.

A conta do Google AdSense exige que o titular seja maior de 18 anos. Se você ainda for menor, um responsável adulto deve cuidar da conta e dos pagamentos, seguindo as regras do Google.

## Publicação pública

Este ZIP ainda não é um site publicado e não gera um endereço público sozinho. Para publicar, é preciso criar uma conta de hospedagem compatível com Python/FastAPI, configurar o comando de inicialização `uvicorn app:app --host 0.0.0.0 --port $PORT` (ou o formato exigido pelo provedor), instalar as dependências e testar a API. O processamento de IA exige memória e CPU; planos gratuitos de hospedagem podem suspender o serviço, limitar recursos ou não suportar o modelo. Confira os limites e preços antes de publicar.
